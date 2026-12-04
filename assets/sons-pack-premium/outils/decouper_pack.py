#!/usr/bin/env python3
"""Découpe la vidéo d'un pack de bruitages (un titre à l'écran par son, clips collés bout à bout) en sons séparés.

1) Repérer les changements de titre et fabriquer des planches pour lire les noms :
   python3 -I decouper_pack.py titres <vidéo du pack> <dossier de travail>
   → changements.json + titres_00.png… ; écrire les noms lus, un par ligne et dans l'ordre, dans noms.txt
2) Trouver le début et la fin de chaque son :
   python3 -I decouper_pack.py decoupe <vidéo du pack> <dossier de travail> --noms noms.txt [--sortie decoupe.json]
   → decoupe.json (lu par extraire_pack.py) + planches decoupe_0.png… à vérifier

Ce que la mesure a montré sur « 100+ Premium SFX — Part 1 » : chaque son démarre 0,19 à 0,74 s après son titre
et il est coupé net à l'apparition du titre suivant. Départ = premier point montant au-dessus de (crête − 35 dB)
après le titre, reculé jusqu'au pied de la montée ; fin = dernier point au-dessus de (crête − 48 dB) avant le
titre suivant. Réglages titres : bandeau 560×28 px en (350, 241) sur une vidéo 1280×720, 20 i/s, seuil 6.
"""
import sys, os, re, json, argparse, hashlib, subprocess, tempfile
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument('etape', choices=['titres', 'decoupe']); ap.add_argument('video'); ap.add_argument('travail')
ap.add_argument('--crop', default='560:28:350:241'); ap.add_argument('--fps', type=int, default=20)
ap.add_argument('--seuil', type=float, default=6); ap.add_argument('--noms'); ap.add_argument('--sortie')
A = ap.parse_args()
os.makedirs(A.travail, exist_ok=True)

if A.etape == 'titres':
    from PIL import Image, ImageDraw
    W, H = map(int, A.crop.split(':')[:2])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', A.video, '-vf', f'fps={A.fps},crop={A.crop},format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8); n = a.size//(W*H); a = a[:n*W*H].reshape(n, H, W).astype(np.int16)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    segs = []
    for c in [0] + [i + 1 for i in np.where(d > A.seuil)[0]]:
        if not segs or c - segs[-1] > A.fps//4: segs.append(c)          # un fondu entre deux titres = un seul changement
    times = [s/A.fps for s in segs]
    json.dump(dict(crop=A.crop, fps=A.fps, seuil=A.seuil, changements=times), open(f'{A.travail}/changements.json', 'w'))
    crops = [Image.fromarray(a[min(s + 6, n - 1)].astype(np.uint8)) for s in segs]   # titre stable 0,3 s après
    per = 25
    for k in range(0, len(crops), per):
        sh = Image.new('L', (W + 90, (H + 6)*min(per, len(crops) - k)), 0); dr = ImageDraw.Draw(sh)
        for j, c in enumerate(crops[k:k + per]):
            y = j*(H + 6); sh.paste(c, (90, y)); dr.text((4, y + 8), f'{k + j:03d} {times[k + j]:6.1f}', fill=255)
        sh.resize((sh.width*2, sh.height*2)).save(f'{A.travail}/titres_{k//per:02d}.png')
    print(f'{len(times)} changements de titre → {A.travail}/changements.json ; lis les planches titres_*.png et écris noms.txt')
    sys.exit()

# ── découpe ──
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
noms = [l.strip() for l in open(A.noms) if l.strip()]
T = json.load(open(f'{A.travail}/changements.json'))['changements']
assert len(T) > len(noms), f'{len(noms)} noms mais seulement {len(T)} changements de titre'
tmp = tempfile.mkdtemp(); wav = f'{tmp}/pack.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', A.video, '-vn', '-ac', '2', '-ar', '48000', wav], check=True)
y, sr = sf.read(wav, always_2d=True); mono = y.mean(1)
hop, win = 240, 480                                                         # pas 5 ms, fenêtre 10 ms
cs = np.concatenate([[0], np.cumsum(np.pad(mono**2, (win//2, win//2)))])
n = len(mono)//hop; ix = np.arange(n)*hop
db = np.maximum(20*np.log10(np.sqrt(np.maximum(cs[ix + win] - cs[ix], 0)/win) + 1e-9), -100)
dbs = np.convolve(db, np.ones(5)/5, 'same')
fr = lambda t: max(0, int(round(t*sr/hop))); tm = lambda f: f*hop/sr
K, NS = 4, len(noms)
on = []
for i in range(NS):
    a, b = T[i], T[i + 1]
    st = fr(a + 0.02)                                                       # aucun son ne part avant titre + 0,19 s
    for f in range(fr(a - 0.1), fr(a + 0.15)):                              # coupe nette du clip précédent
        if db[f] - db[f + 3] > 25 and db[f + 3] < -75: st = f + 3
    end = fr(b + 0.03)
    pk = db[st:end].max()
    f1 = next(f for f in range(st + K, end) if db[f] > pk - 35 and db[f] > db[f - K])
    g = f1
    while g > max(st, f1 - fr(0.5)) and dbs[g - 1] <= dbs[g] + 1.5 and db[g - 1] > max(-90, pk - 60): g -= 1
    on.append(g)
assert all(on[i] < on[i + 1] for i in range(NS - 1)), 'départs non croissants : vérifie les changements de titre'
FAM = [('typing', r'TYPING|TYPEWRITER'), ('riser', r'RISING|CHARGE'), ('whoosh', r'WHOOSH|SWOOSH|SWISH|WHIP|SLASH'),
       ('impact', r'BOOM|IMPACT|SLAM|HIT|PUNCH|DROP$|STING|SMACK|SHATTER'),
       ('ding', r'CHIME|DING|BELL|PING|SPARKLE|ARPEGGIO|NOTIFICATION|CHING'), ('click', r'CLICK|TAP|SNAP|SNIP'),
       ('pop', r'POP|PLOP|BLOOP|BOING|SQUEAK|GULP'), ('glitch', r'GLITCH|ZAP|BEEPS|BUZZER'), ('foley', r'.')]
sons = []
for i in range(NS):
    o = on[i]; nx = min(on[i + 1], fr(T[i + 1] + 0.03)) if i < NS - 1 else fr(T[NS])
    p = db[o:nx].max(); pf = o + int(np.argmax(db[o:nx]))
    e = nx - 1
    while e > o and db[e] < p - 48: e -= 1
    e = min(e + 2, nx - 1)
    act = db[o:e + 1] > p - 45; parts, gap = [0.0], 0                      # parties séparées par > 150 ms de quasi-silence
    for k, v in enumerate(act):
        if not v: gap += 1
        else:
            if gap >= fr(0.15) and k > 0: parts.append(round(tm(k), 3))
            gap = 0
    w = 10**(db[o:e + 1]/10)
    sons.append(dict(id=i, nom=noms[i], famille=next(f for f, r in FAM if re.search(r, noms[i])),
                     fichier=f"{i:03d}-{re.sub(r'[^a-z0-9]+', '-', noms[i].lower()).strip('-')}.ogg",
                     t0=round(tm(o), 4), t1=round(tm(e), 4), pic_s=round(tm(pf - o), 3),
                     centre_s=round(float((np.arange(e + 1 - o)*w).sum()/w.sum())*hop/sr, 3),
                     parties_s=parts, coupe_nette=bool(db[e] - p > -30), ecart_titre_s=round(tm(o) - T[i], 3)))
h = hashlib.sha256(open(A.video, 'rb').read()).hexdigest()
out = A.sortie or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'decoupe.json')
json.dump(dict(source=dict(sha256=h, duree_s=round(len(mono)/sr, 3)),
               titres=json.load(open(f'{A.travail}/changements.json')), sons=sons), open(out, 'w'), indent=1, ensure_ascii=False)
for part in range(0, NS, 48):
    fig, axs = plt.subplots(6, 8, figsize=(22, 13))
    for k, ax in enumerate(axs.flat):
        i = part + k
        if i >= NS: ax.axis('off'); continue
        a, b = T[i], T[i + 1]; r = sons[i]; f0, f1 = fr(a - 0.3), fr(b + 0.4)
        ax.plot(tm(np.arange(f0, f1)), db[f0:f1], lw=.7, c='k'); ax.axvspan(r['t0'], r['t1'], color='g', alpha=.25)
        ax.axvline(a, c='r', ls='--', lw=.8); ax.axvline(b, c='r', ls=':', lw=.8); ax.set_ylim(-80, 2)
        for ps in r['parties_s'][1:]: ax.axvline(r['t0'] + ps, c='orange', lw=1)
        ax.set_title(f"{i} {r['nom'][:20]} {r['t1'] - r['t0']:.2f}s", fontsize=8); ax.tick_params(labelsize=6)
    fig.tight_layout(); fig.savefig(f'{A.travail}/decoupe_{part//48}.png', dpi=70); plt.close(fig)
d = [s['t1'] - s['t0'] for s in sons]
print(f'{NS} sons → {out} ; durées {min(d):.2f}–{max(d):.2f} s ; vérifie {A.travail}/decoupe_*.png (vert = son gardé)')
