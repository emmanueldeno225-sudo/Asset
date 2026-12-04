#!/usr/bin/env python3
"""Pose les bruitages du pack de Deno (assets/sons-pack-premium) sur une vidéo, chacun calé sur l'instant
mesuré de l'image, et règle chaque son par rapport à la musique au lieu d'un gain fixe.

    python3 sons_pack.py <feuille.json> --format 16x9 --out <dossier>
    → <dossier>/mix.wav (musique + bruitages, avant mastering), bruitages.wav, musique.wav, placements.json
    puis : python3 master_audio.py <dossier>/mix.wav <vidéo muette> <vidéo finale>

Feuille (chemins relatifs au dossier de la feuille) — exemple complet : demos/formation-morph/sons-pack.json
  pack, musique, musique_db (gain du lit musical, ex. -10), duree, fondu_fin_musique
  reperes : [{nom, son (id du catalogue), cale, a, rapport, + options}]
    cale     "pic"     → le moment le plus fort du son tombe sur a (souffles, montées : pic = milieu du mouvement)
             "attaque" → le début audible du son tombe sur a (clics, pops, dings, chocs)
             nombre    → ce point du fichier (en s) tombe sur a
    a        instant dans la vidéo (s), ou {"16x9": …, "9x16": …} si les deux formats diffèrent
    rapport  niveau du son contre la musique au même instant (dB, pondération K, fenêtre selon le type) :
             clic +3, pop +1, souffle −2…+2, ding +4, succès +6, choc final +8, détail discret −4
    options  extrait [début, fin] dans le fichier · passe_haut (Hz, enlève les basses inaudibles au téléphone)
             demi_tons (transposition) · baisse_musique (dB, la musique s'efface sous ce son)
             largeur (stéréo, 0,7 par défaut) · fenetre ("large" ±75 ms, "court" −5/+80 ms,
             "transitoire" −5/+30 ms, "choc" 0/+150 ms)
  clics   : {son, appui [début, fin], relache [début, fin], instants [[appui, relâché], …], …}
            l'appui et le relâchement du même clic de souris sont posés séparément, sur ceux de la page
  frappes : {son, coups [attaques dans le fichier], instants [une par lettre tapée], …}
            une frappe de clavier par lettre affichée, avec ±variation dB pour un rythme humain
"""
import os, json, argparse
from fractions import Fraction
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, lfilter, resample_poly

ap = argparse.ArgumentParser()
ap.add_argument('feuille'); ap.add_argument('--format', default='16x9'); ap.add_argument('--out', required=True)
A = ap.parse_args()
F = json.load(open(A.feuille)); BASE = os.path.dirname(os.path.abspath(A.feuille))
chemin = lambda p: p if os.path.isabs(p) else os.path.join(BASE, p)
val = lambda v: v[A.format] if isinstance(v, dict) else v
SR = 48000; DUR = float(F.get('duree', 20)); N = int(DUR*SR)
PACK = chemin(F.get('pack', '../../assets/sons-pack-premium'))
CAT = {c['id']: c for c in json.load(open(os.path.join(PACK, 'catalogue.json')))}
os.makedirs(A.out, exist_ok=True)


def kw(x):                                       # pondération K (ITU BS.1770) à 48 kHz
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
    return lfilter([1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621], lfilter(b1, a1, x, axis=0), axis=0)


def charge(i):
    p = os.path.join(PACK, CAT[i]['fichier'])
    if not os.path.exists(p):
        raise SystemExit(f"{p} manque : régénère le pack avec assets/sons-pack-premium/outils/extraire_pack.py")
    y, sr = sf.read(p, always_2d=True); assert sr == SR, sr
    return y if y.shape[1] == 2 else np.repeat(y, 2, 1)


def attaque(y):                                  # 1re ms où l'enveloppe dépasse −14 dB de sa crête
    e = np.sqrt(np.convolve((y**2).mean(1), np.ones(48)/48, 'same')); return int(np.argmax(e >= e.max()*0.2))/SR


def repere(c, **d):
    r = dict(extrait=None, passe_haut=None, demi_tons=0, baisse_musique=0, largeur=0.7, cale='attaque')
    r.update(c); r.update(d); r['a'] = float(val(r['a'])); r['rapport'] = float(r['rapport'])
    r.setdefault('fenetre', 'large' if r['cale'] == 'pic' else 'court')
    return r


R = [repere(c) for c in F.get('reperes', [])]
K = F.get('clics')
if K:
    for a, b in K['instants']:
        R.append(repere(dict(nom=f'clic {a}', son=K['son'], a=a + K.get('avance_appui', 0.015), rapport=K.get('rapport_appui', 3),
                             extrait=K['appui'], fenetre='transitoire')))
        R.append(repere(dict(nom=f'relâché {b}', son=K['son'], a=b + K.get('avance_relache', 0.01), rapport=K.get('rapport_relache', -3),
                             extrait=K['relache'], fenetre='transitoire')))
T = F.get('frappes')
if T:
    rnd = np.random.default_rng(T.get('graine', 7)); v = T.get('variation', 1.5)
    for k, t in enumerate(T['instants']):
        h = T['coups'][k % len(T['coups'])]
        R.append(repere(dict(nom=f'frappe {k+1}', son=T['son'], a=t + T.get('decalage', 0.005),
                             rapport=T.get('rapport', -2) + rnd.uniform(-v, v),
                             extrait=[h - T.get('avant', 0.004), h + T.get('apres', 0.048)], fenetre='transitoire')))

FEN = {'large': (-0.075, 0.075), 'court': (-0.005, 0.08), 'transitoire': (-0.005, 0.03), 'choc': (0.0, 0.15)}
clips, baisse = [], np.zeros(N)
for c in R:
    y = charge(c['son'])
    if c['extrait']: y = y[int(c['extrait'][0]*SR):int(c['extrait'][1]*SR)].copy()
    if c['demi_tons']:
        q = Fraction(2**(c['demi_tons']/12)).limit_denominator(100); y = resample_poly(y, q.denominator, q.numerator, axis=0)
    if c['passe_haut']: y = sosfiltfilt(butter(2, c['passe_haut'], 'hp', fs=SR, output='sos'), y, axis=0)
    M, S_ = (y[:, 0] + y[:, 1])/2, (y[:, 0] - y[:, 1])/2
    y = np.stack([M + c['largeur']*S_, M - c['largeur']*S_], 1)
    fo = min(int(0.03*SR), len(y)//4); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    fi = int(0.002*SR); y[:fi] *= np.linspace(0, 1, fi)[:, None]
    if c['cale'] == 'pic': off = CAT[c['son']]['pic_s'] - (c['extrait'][0] if c['extrait'] else 0)
    elif c['cale'] == 'attaque': off = attaque(y)
    else: off = float(c['cale'])
    debut = c['a'] - off; i0 = int(round(debut*SR)); a = max(0, -i0); i0 = max(0, i0); n = min(len(y) - a, N - i0)
    if n <= 0: print('hors vidéo :', c['nom']); continue
    if a: y[a:a+int(0.01*SR)] *= np.linspace(0, 1, int(0.01*SR))[:, None]
    seg = y[a:a+n].copy()
    if c['baisse_musique']: baisse[i0:i0+n] = np.maximum(baisse[i0:i0+n], c['baisse_musique'])
    clips.append((c, i0, seg, debut))

# la musique s'efface sous les sons marqués baisse_musique (attaque 40 ms, retour 350 ms)
att, rel = np.exp(-1/(0.04*SR)), np.exp(-1/(0.35*SR)); env = np.zeros(N); v = 0.0
for i, d in enumerate(baisse):
    v = att*v + (1-att)*d if d > v else rel*v + (1-rel)*d; env[i] = v
y, sr = sf.read(chemin(F['musique']), always_2d=True); assert sr == SR, sr
d0 = int(F.get('musique_debut', 0)*SR); mus = y[d0:d0+N] * 10**(F.get('musique_db', -10)/20)
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
f = int(F.get('fondu_fin_musique', 0.6)*SR); mus[-f:] *= np.linspace(1, 0, f)[:, None]
mus = mus * 10**(-env/20)[:, None]
km = (kw(mus)**2).sum(1)


def fenetre(c):
    a, b = FEN[c['fenetre']]; return int(max(0, c['a'] + a)*SR), int(min(DUR, c['a'] + b)*SR)


def morceau(i0, seg, a, b):                      # le son posé, vu dans [a, b) (zéros autour)
    o = np.zeros((b - a, 2)); s, e = max(a, i0), min(b, i0 + len(seg))
    if e > s: o[s-a:e-a] = seg[s-i0:e-i0]
    return o


sfx, placements = np.zeros((N, 2)), []
for c, i0, seg, debut in clips:
    a, b = fenetre(c)
    r0 = 10*np.log10((kw(morceau(i0, seg, a, b))**2).sum(1).mean()/(km[a:b].mean() + 1e-12) + 1e-12)
    g = c['rapport'] - r0; seg *= 10**(g/20); sfx[i0:i0+len(seg)] += seg
    placements.append(dict(nom=c['nom'], son=f"{c['son']:03d} {CAT[c['son']]['nom']}", fichier=CAT[c['son']]['fichier'],
                           instant=round(c['a'], 3), debut=round(debut, 3), cale_sur=c['cale'], gain_db=round(g, 1),
                           rapport_vise_db=round(c['rapport'], 1), crete_dbfs=round(20*np.log10(np.abs(seg).max() + 1e-12), 1),
                           options={k: c[k] for k in ('extrait', 'passe_haut', 'demi_tons', 'baisse_musique') if c[k]}))
mix = mus + sfx
sf.write(f'{A.out}/mix.wav', mix, SR, subtype='FLOAT')
sf.write(f'{A.out}/bruitages.wav', sfx, SR, subtype='FLOAT'); sf.write(f'{A.out}/musique.wav', mus, SR, subtype='FLOAT')
json.dump(placements, open(f'{A.out}/placements.json', 'w'), indent=1, ensure_ascii=False)

# contrôle avec TOUS les bruitages (chevauchements compris) contre la musique
ks = (kw(sfx)**2).sum(1)
print(f'{"repère":30s} {"instant":>7s}  {"son":30s} {"gain":>6s} {"visé":>5s} {"obtenu":>7s}')
vus = set()
for (c, i0, seg, debut), p in sorted(zip(clips, placements), key=lambda z: z[1]['instant']):
    famille = c['nom'].split(' ')[0] if c['nom'].startswith(('clic ', 'relâché ', 'frappe ')) else c['nom']
    if famille in vus: continue
    vus.add(famille); a, b = fenetre(c)
    r = 10*np.log10(ks[a:b].mean()/(km[a:b].mean() + 1e-12) + 1e-12)
    print(f"{p['nom'][:30]:30s} {p['instant']:7.3f}  {p['son'][:30]:30s} {p['gain_db']:+6.1f} {c['rapport']:+5.1f} {r:+7.1f}")
print(f"{len(placements)} sons posés ; crête du mix avant mastering {20*np.log10(np.abs(mix).max()):.1f} dBFS → {A.out}/mix.wav")
