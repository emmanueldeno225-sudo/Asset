#!/usr/bin/env python3
"""Recrée les 96 fichiers OGG du pack et catalogue.json à partir de la vidéo du pack et de decoupe.json.

    python3 -I extraire_pack.py <vidéo « 100+ Premium SFX — Part 1 »> [--decoupe decoupe.json] [--out ..]

Les sons ne sont pas dans le dépôt (dépôt public, licence du pack inconnue) : garde la vidéo du pack, ce script
les refait à l'identique en quelques secondes. Chaque son : 5 ms avant l'attaque, fondu d'entrée 5 ms, fondu de
sortie 40 ms (25 ms si le clip était coupé net), crête ramenée à −1 dBFS, OGG Vorbis q7, 48 kHz stéréo.
perte_telephone_db = écart de niveau quand on retire tout sous 300 Hz (ce qu'un haut-parleur de téléphone ne rend
pas) : vers −10 dB, le son disparaît presque au téléphone → passe-haut ou autre son.
"""
import os, json, argparse, hashlib, subprocess, tempfile
import numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
HP300 = butter(4, 300, 'hp', fs=48000, output='sos')

ICI = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('video')
ap.add_argument('--decoupe', default=os.path.join(ICI, 'decoupe.json')); ap.add_argument('--out', default=os.path.dirname(ICI))
A = ap.parse_args()
D = json.load(open(A.decoupe))
h = hashlib.sha256(open(A.video, 'rb').read()).hexdigest()
if h != D['source']['sha256']: print('attention : ce n\'est pas la même vidéo que celle qui a servi à la découpe')
tmp = tempfile.mkdtemp(); wav = f'{tmp}/pack.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', A.video, '-vn', '-ac', '2', '-ar', '48000', wav], check=True)
y, sr = sf.read(wav, always_2d=True)

NON = {25, 64, 80, 82, 84, 89, 92}                       # cartoon / gag : hors style Apple
OUI = {1, 10, 13, 14, 20, 24, 27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 48, 49, 50,
       51, 52, 54, 58, 60, 61, 62, 65, 66, 69, 71, 72, 74, 75, 83}
USAGE = {
 'impact': "coupe de scène, révélation, objet qui tombe : caler le pic sur l'image du choc",
 'whoosh': "mouvement de caméra, carte qui glisse, transition : caler le pic au milieu du mouvement ou sur la coupe",
 'riser':  "montée avant une révélation : caler le pic (fin de la montée) sur l'image révélée",
 'ding':   "validation, coche, notification, succès : caler l'attaque sur l'apparition de la coche",
 'pop':    "apparition d'une bulle, d'une pilule, d'une icône : caler l'attaque sur la première image de l'objet",
 'click':  "clic de souris, bouton, sélection : caler l'attaque sur l'image où le bouton s'enfonce",
 'typing': "saisie de texte : démarrer sur la première lettre, couper (fondu court) à la dernière",
 'glitch': "effet numérique, erreur, bascule techno",
 'foley':  "bruitage réel (papier, fermeture éclair, spray…) pour un geste concret ou de l'humour"}
cat, mono_de = [], {}
for r in D['sons']:
    i = r['id']; a = int((r['t0'] - 0.005)*sr); b = int(r['t1']*sr)
    x = y[a:b].copy(); n = len(x)
    fi = int(0.005*sr); x[:fi] *= (0.5 - 0.5*np.cos(np.linspace(0, np.pi, fi)))[:, None]
    fo = int(min(0.025 if r['coupe_nette'] else 0.04, 0.2*n/sr)*sr); x[-fo:] *= np.linspace(1, 0, fo)[:, None]**1.5
    pk = np.abs(x).max(); x *= 10**(-1/20)/pk
    w = f'{tmp}/{i}.wav'; sf.write(w, x, sr, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', w, '-c:a', 'libvorbis', '-q:a', '7', os.path.join(A.out, r['fichier'])], check=True)
    m = x.mean(1); mono_de[i] = m; hop = 240
    e = np.sqrt(np.convolve(m**2, np.ones(480)/480, 'same')[::hop]); edb = 20*np.log10(e + 1e-9)
    att = int(np.argmax(edb >= edb.max() - 6))*hop/sr
    l100 = 20*np.log10(np.sqrt(np.convolve(m**2, np.ones(4800)/4800, 'valid').max()) + 1e-9)
    hp = sosfilt(HP300, m); l100hp = 20*np.log10(np.sqrt(np.convolve(hp**2, np.ones(4800)/4800, 'valid').max()) + 1e-9)
    X = np.abs(np.fft.rfft(m*np.hanning(n)))**2; Fq = np.fft.rfftfreq(n, 1/sr)
    corr = float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]) if x[:, 0].std() > 0 and x[:, 1].std() > 0 else 1.0
    cat.append(dict(id=i, nom=r['nom'], famille=r['famille'], fichier=r['fichier'],
        debut_dans_pack_s=round(r['t0'] - 0.005, 3), duree_s=round(n/sr, 3),
        pic_s=round(r['pic_s'] + 0.005, 3), centre_s=round(r['centre_s'] + 0.005, 3),
        parties_s=[round(p + 0.005, 3) if p else 0.0 for p in r['parties_s']],
        attaque_ms=int(round(att*1000)), crete_origine_dbfs=round(20*np.log10(pk), 1),
        niveau_max_100ms_db=round(float(l100), 1), rms_dbfs=round(float(20*np.log10(np.sqrt((m**2).mean()) + 1e-9)), 1),
        brillance_hz=int((Fq*X).sum()/X.sum()), basses_pct=int(round(100*X[Fq < 200].sum()/X.sum())),
        aigus_pct=int(round(100*X[Fq > 6000].sum()/X.sum())), correlation_lr=round(corr, 2),
        perte_telephone_db=round(float(l100hp - l100), 1),
        coupe_nette=r['coupe_nette'],
        style_apple='non' if i in NON else ('oui' if i in OUI else 'avec parcimonie'),
        usage=USAGE[r['famille']]))
# doublons : même son sous deux noms (corrélation ≥ 0,95) ou variante très proche (≥ 0,75)
for c in cat:
    for d in cat:
        if d['id'] == c['id']: continue
        p, q = mono_de[c['id']], mono_de[d['id']]
        if not 0.8 <= len(p)/len(q) <= 1.25: continue
        cc = fftconvolve(p, q[::-1], 'full').max()/np.sqrt((p**2).sum()*(q**2).sum())
        if cc >= 0.95: c.setdefault('doublon_de', []).append(d['id'])
        elif cc >= 0.75: c.setdefault('proche_de', []).append(d['id'])
json.dump(cat, open(os.path.join(A.out, 'catalogue.json'), 'w'), indent=1, ensure_ascii=False)
print(f"{len(cat)} sons → {A.out} ; doublons : {sorted({tuple(sorted((c['id'], d))) for c in cat for d in c.get('doublon_de', [])})}")
