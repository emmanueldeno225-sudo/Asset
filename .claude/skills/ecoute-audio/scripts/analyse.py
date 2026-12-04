#!/usr/bin/env python3
"""ecoute-audio — « écouter » un son en le mesurant (Claude ne peut pas entendre).

    python3 analyse.py <fichier audio ou vidéo> [--out DOSSIER] [--transcribe] [--lang fr]
                       [--model base] [--drop-at SECONDES] [--from S] [--to S]

Produit dans DOSSIER (défaut : ecoute-<nom>/) :
  report.md      le rapport à lire en premier
  overview.png   forme d'onde + énergie (drops, sections) + spectrogramme (temps forts en haut)
  drop.png       zoom ±4 s sur le drop le plus fort (s'il y en a un)
  beats.json     temps forts, drops, sections, mesures (pour caler une vidéo)
  transcript.txt + words.json   avec --transcribe (faster-whisper, minutage de chaque mot)

Dépendances : ffmpeg ; pip install librosa soundfile numpy scipy matplotlib  (+ faster-whisper pour --transcribe)
"""
import argparse, json, os, re, subprocess, sys, shutil

def need(mods):
    miss = []
    for m in mods:
        try: __import__(m)
        except ImportError: miss.append(m)
    if miss:
        pipn = {'soundfile': 'soundfile', 'faster_whisper': 'faster-whisper'}
        sys.exit('Modules manquants : ' + ', '.join(miss) + '\n→ pip install ' + ' '.join(pipn.get(m, m) for m in miss))

need(['numpy', 'scipy', 'librosa', 'soundfile', 'matplotlib'])
import numpy as np, librosa, soundfile as sf
from scipy.signal import butter, sosfiltfilt, find_peaks
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
try:
    import librosa.display; HAS_DISPLAY = True
except Exception:
    HAS_DISPLAY = False

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('src')
ap.add_argument('--out')
ap.add_argument('--transcribe', action='store_true', help='transcrire la parole (faster-whisper, local)')
ap.add_argument('--lang', default=None, help='langue de la parole (fr, en…) ; auto par défaut')
ap.add_argument('--model', default='base', help='modèle whisper : tiny, base, small, medium')
ap.add_argument('--drop-at', type=float, default=None, help='où doit tomber le drop dans la vidéo (s)')
ap.add_argument('--drop', type=int, default=1, help='quel drop caler (1 = le plus fort, voir la liste du rapport)')
ap.add_argument('--from', dest='t0', type=float, default=None, help='analyser à partir de (s)')
ap.add_argument('--to', dest='t1', type=float, default=None, help='analyser jusqu’à (s)')
A = ap.parse_args()
if not shutil.which('ffmpeg'): sys.exit('ffmpeg introuvable')
src = os.path.abspath(A.src)
if not os.path.exists(src): sys.exit(f'Fichier introuvable : {src}')
base = os.path.splitext(os.path.basename(src))[0]
out = os.path.abspath(A.out or f'ecoute-{re.sub(r"[^A-Za-z0-9_-]+", "-", base)[:40]}')
os.makedirs(out, exist_ok=True)
run = lambda c: subprocess.run(c, capture_output=True, text=True)
fmt = lambda s: f'{int(s // 60)}:{s % 60:05.2f}'

# 1. décodage (fonctionne aussi pour une vidéo) ---------------------------------------------------
wav = os.path.join(out, '_audio.wav')
cut = (['-ss', str(A.t0)] if A.t0 is not None else []) + (['-to', str(A.t1)] if A.t1 is not None else [])
r = run(['ffmpeg', '-v', 'error', '-y', *cut, '-i', src, '-vn', '-ac', '2', '-ar', '48000', wav])
if r.returncode or not os.path.exists(wav): sys.exit('Pas de piste audio lisible : ' + r.stderr.strip()[:300])
probe = run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,codec_name,sample_rate,channels', '-of', 'json', src]).stdout
meta = json.loads(probe or '{}')
astreams = [s for s in meta.get('streams', []) if s.get('codec_type') == 'audio']

# 2. volume (EBU R128) sur le son décodé ---------------------------------------------------------
def loud(mono=False):
    o = run(['ffmpeg', '-nostats', '-i', wav] + (['-ac', '1'] if mono else []) + ['-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    g = lambda k: (re.findall(k + r':\s+([-\d.]+)', o) or [None])[-1]
    return {'lufs': g('I'), 'lra': g('LRA'), 'true_peak_dbfs': g('Peak')}
L, Lm = loud(), loud(True)

# 3. analyse musicale ------------------------------------------------------------------------------
SR = 22050
y, _ = librosa.load(wav, sr=SR, mono=True)
dur = len(y) / SR
HOP = 512
tempo, bf = librosa.beat.beat_track(y=y, sr=SR, hop_length=HOP)
beats = librosa.frames_to_time(bf, sr=SR, hop_length=HOP)
tempo = float(np.atleast_1d(tempo)[0])
period = float(np.median(np.diff(beats))) if len(beats) > 2 else 0.0
bpm_mean = 60 / float(np.mean(np.diff(beats))) if len(beats) > 2 else tempo
# grosse caisse (< 120 Hz) contre la grille : librosa se cale parfois sur le contretemps
low = sosfiltfilt(butter(4, 120, 'low', fs=SR, output='sos'), y)
env = np.abs(low); h = 220; envd = env[:len(env) // h * h].reshape(-1, h).max(1); te = np.arange(len(envd)) * h / SR
kicks = te[find_peaks(envd, height=envd.max() * 0.5, distance=max(1, int(period * 0.6 * SR / h)) if period else 1)[0]] if envd.size else np.array([])
kick_off = float(np.median([kicks[np.argmin(np.abs(kicks - b))] - b for b in beats])) if kicks.size and len(beats) else 0.0
onsets = librosa.onset.onset_detect(y=y, sr=SR, hop_length=HOP, units='time')

# énergie, drops, silences
frame = int(0.05 * SR)
rms = librosa.feature.rms(y=y, frame_length=frame * 2, hop_length=frame)[0]
tr = np.arange(len(rms)) * frame / SR
rdb = 20 * np.log10(np.maximum(rms, 1e-6) / max(rms.max(), 1e-6))
def mean_between(a, b):
    m = (tr >= a) & (tr < b); return float(rms[m].mean()) if m.any() else 0.0
drops = []
for t in np.arange(1.0, max(dur - 1.0, 1.0), 0.05):
    before, after = mean_between(t - 2.0, t - 0.1), mean_between(t, t + 1.0)
    if after > 0.25 * rms.max() and before > 0 and after / before > 1.6:
        drops.append((t, after / before, after / rms.max()))
snap = lambda t: float(beats[np.argmin(np.abs(beats - t))]) if len(beats) else t
# force = hausse × niveau atteint : un vrai drop monte ET arrive fort (une reprise après un passage calme monte sans arriver fort)
cand = sorted(({'t': round(snap(t), 3), 't_brut': round(t, 2), 'hausse': round(k, 2), 'niveau_apres': round(lv, 2), 'force': round(k * lv, 3)} for t, k, lv in drops), key=lambda d: -d['force'])
drops = []
for d in cand:                                       # un seul drop par endroit (au moins 2 s d'écart)
    if all(abs(d['t'] - e['t']) >= 2.0 for e in drops): drops.append(d)
    if len(drops) == 6: break
silences, s0 = [], None
for t, d in zip(tr, rdb):
    if d < -45 and s0 is None: s0 = t
    if d >= -45 and s0 is not None:
        if t - s0 >= 0.4: silences.append((round(s0, 2), round(t, 2)))
        s0 = None
if s0 is not None and dur - s0 >= 0.4: silences.append((round(s0, 2), round(dur, 2)))

# sections (timbre + harmonie)
C = librosa.feature.chroma_cqt(y=y, sr=SR, hop_length=HOP)
M = librosa.feature.mfcc(y=y, sr=SR, hop_length=HOP, n_mfcc=13)
k = int(np.clip(round(dur / 12), 2, 12))
try:
    bnd = librosa.segment.agglomerative(np.vstack([librosa.util.normalize(C, axis=1), librosa.util.normalize(M, axis=1)]), k)
    sections = [round(float(x), 2) for x in librosa.frames_to_time(bnd, sr=SR, hop_length=HOP)]
except Exception:
    sections = []

# tonalité (Krumhansl-Schmuckler)
maj = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
mnr = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
notes = ['do', 'do#', 'ré', 'mi♭', 'mi', 'fa', 'fa#', 'sol', 'la♭', 'la', 'si♭', 'si']
cm = C.mean(axis=1)
sc = [(np.corrcoef(np.roll(p, i), cm)[0, 1], f'{notes[i]} {"majeur" if p is maj else "mineur"}') for p in (maj, mnr) for i in range(12)]
sc.sort(key=lambda x: -x[0]); key, keyconf = sc[0][1], float(sc[0][0])

# couleur du son
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP)) ** 2
f = librosa.fft_frequencies(sr=SR, n_fft=2048); tot = S.sum() + 1e-12
bands = {'basses (<150 Hz)': float(S[f < 150].sum() / tot), 'médiums (150 Hz–2 kHz)': float(S[(f >= 150) & (f < 2000)].sum() / tot), 'aigus (>2 kHz)': float(S[f >= 2000].sum() / tot)}
centroid = float(librosa.feature.spectral_centroid(S=np.sqrt(S), sr=SR).mean())

# 4. transcription -----------------------------------------------------------------------------------
words, segs, speech_note = [], [], None
if A.transcribe:
    need(['faster_whisper'])
    from faster_whisper import WhisperModel
    model = WhisperModel(A.model, device='cpu', compute_type='int8')
    it, info = model.transcribe(wav, language=A.lang, word_timestamps=True, vad_filter=True)
    for s in it:
        segs.append({'start': round(s.start, 2), 'end': round(s.end, 2), 'text': s.text.strip()})
        for w in (s.words or []): words.append({'w': w.word.strip(), 'start': round(w.start, 2), 'end': round(w.end, 2), 'p': round(w.probability, 2)})
    with open(os.path.join(out, 'transcript.txt'), 'w') as fh:
        fh.write('\n'.join(f'[{fmt(s["start"])} → {fmt(s["end"])}] {s["text"]}' for s in segs) + '\n')
    json.dump(words, open(os.path.join(out, 'words.json'), 'w'), ensure_ascii=False, indent=0, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    speech_note = f'langue détectée : {info.language} ({info.language_probability:.0%})'

# 5. calage d'un drop sur la vidéo ---------------------------------------------------------------------
align = None
if A.drop_at is not None and drops:
    d = drops[min(max(A.drop, 1), len(drops)) - 1]['t']; start = d - A.drop_at
    grid = [round(b - start, 3) for b in beats if 0 <= b - start <= A.drop_at + 25]
    align = {'drop_musique': d, 'drop_video': A.drop_at, 'couper_musique_a': round(start, 3),
             'note': 'commencer la musique à ce moment' if start >= 0 else f'la musique doit démarrer {-start:.3f} s APRÈS le début de la vidéo',
             'temps_forts_dans_la_video': grid}

# 6. images ------------------------------------------------------------------------------------------
tick = 1 if dur <= 20 else (5 if dur <= 120 else 15)
fig, ax = plt.subplots(3, 1, figsize=(16, 10), sharex=True, gridspec_kw={'height_ratios': [1, 1.2, 2]})
n = max(1, len(y) // 4000); yy = y[:len(y) // n * n].reshape(-1, n); tx = np.arange(yy.shape[0]) * n / SR
ax[0].fill_between(tx, yy.min(1), yy.max(1), color='#3b6fd8', lw=0); ax[0].set_ylabel('forme d’onde'); ax[0].set_ylim(-1, 1)
ax[1].plot(tr, rdb, color='#222', lw=.8); ax[1].set_ylabel('énergie (dB)'); ax[1].set_ylim(-60, 2)
for s in sections: ax[1].axvline(s, color='#999', ls='--', lw=.8)
for i, d in enumerate(drops): ax[1].axvline(d['t'], color='#e5484d', lw=2 if i == 0 else 1); ax[1].text(d['t'], -6, f' drop {i + 1}', color='#e5484d', fontsize=9)
for a, b in silences: ax[1].axvspan(a, b, color='#f5c84c', alpha=.3)
mel = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=SR, hop_length=HOP, n_mels=96), ref=np.max)
if HAS_DISPLAY: librosa.display.specshow(mel, sr=SR, hop_length=HOP, x_axis='time', y_axis='mel', ax=ax[2], cmap='magma')
else: ax[2].imshow(mel, aspect='auto', origin='lower', extent=[0, dur, 0, mel.shape[0]], cmap='magma')
for b in beats: ax[2].axvline(b, ymin=.97, ymax=1, color='#7cf', lw=1)
ax[2].set_ylabel('spectrogramme (mel)'); ax[2].set_xlabel('secondes')
ax[2].set_xticks(np.arange(0, dur + 0.01, tick))
fig.suptitle(f'{os.path.basename(src)} — {bpm_mean:.1f} BPM · {key} · {L["lufs"]} LUFS', fontsize=13)
plt.tight_layout(); plt.savefig(os.path.join(out, 'overview.png'), dpi=80); plt.close()
if drops:
    d = drops[0]['t']; a, b = max(0, d - 4), min(dur, d + 4); m = (tx >= a) & (tx <= b)
    fig, ax = plt.subplots(2, 1, figsize=(14, 5), sharex=True)
    ax[0].fill_between(tx[m], yy.min(1)[m], yy.max(1)[m], color='#3b6fd8', lw=0); ax[0].axvline(d, color='#e5484d', lw=2)
    mm = (tr >= a) & (tr <= b); ax[1].plot(tr[mm], rdb[mm], color='#222'); ax[1].axvline(d, color='#e5484d', lw=2)
    for bt in beats[(beats >= a) & (beats <= b)]: ax[0].axvline(bt, color='#7cf', lw=1); ax[1].axvline(bt, color='#7cf', lw=1)
    ax[1].set_xlabel('secondes'); fig.suptitle(f'drop principal à {d:.2f} s (lignes bleues = temps forts)')
    plt.tight_layout(); plt.savefig(os.path.join(out, 'drop.png'), dpi=80); plt.close()

# 7. sorties -------------------------------------------------------------------------------------------
data = {'fichier': src, 'duree_s': round(dur, 3), 'flux_audio': astreams, 'volume': L, 'volume_mono': Lm,
        'tempo_bpm': round(bpm_mean, 2), 'tempo_librosa': round(tempo, 2), 'periode_temps_s': round(period, 4),
        'decalage_grosse_caisse_ms': round(kick_off * 1000), 'temps_forts': [round(float(b), 3) for b in beats],
        'attaques_par_s': round(len(onsets) / dur, 2) if dur else 0, 'drops': drops, 'sections': sections,
        'silences': silences, 'tonalite': key, 'confiance_tonalite': round(keyconf, 2), 'bandes': bands,
        'brillance_hz': round(centroid), 'calage': align, 'parole': {'segments': len(segs), 'mots': len(words)} if A.transcribe else None}
json.dump(data, open(os.path.join(out, 'beats.json'), 'w'), ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
os.remove(wav)

R = [f'# Écoute de `{os.path.basename(src)}`', '',
     'Claude n’entend pas : tout ce qui suit est **mesuré**. Le timbre, l’émotion et la qualité d’un mixage se vérifient au casque.', '',
     f'- **Durée** : {fmt(dur)} ({dur:.2f} s)' + (f' — extrait {A.t0 or 0}–{A.t1 or "fin"} s' if cut else ''),
     f'- **Volume** : {L["lufs"]} LUFS intégré, dynamique {L["lra"]} LU, crête vraie {L["true_peak_dbfs"]} dBFS (mono : {Lm["lufs"]} LUFS). Repère réseaux sociaux : ≈ −14 à −16 LUFS, crête < −1 dBFS.',
     f'- **Tempo** : {bpm_mean:.1f} BPM (un temps toutes les {period:.3f} s ; librosa annonce {tempo:.1f}). Grosse caisse vs grille : {kick_off * 1000:+.0f} ms ' + ('→ grille fiable' if abs(kick_off) <= 0.03 else '→ **grille décalée** : corriger de ce décalage avant de caler des coupes'),
     f'- **Densité rythmique** : {data["attaques_par_s"]} attaques/s',
     f'- **Tonalité probable** : {key} (confiance {keyconf:.2f} ; < 0,6 = incertaine)',
     f'- **Couleur** : ' + ', '.join(f'{k} {v:.0%}' for k, v in bands.items()) + f' ; brillance moyenne {centroid:.0f} Hz', '']
R += ['## Moments forts (drops)', ''] + ([f'{i + 1}. **{fmt(d["t"])}** ({d["t"]:.3f} s, calé sur le temps fort) — énergie ×{d["hausse"]}, arrive à {d["niveau_apres"]:.0%} du maximum' for i, d in enumerate(drops)] or ['Aucune montée nette.']) + ['']
R += ['## Sections', '', ('Changements de partie vers : ' + ', '.join(f'{s:.1f} s' for s in sections)) if sections else 'Non déterminées.', '']
R += ['## Silences', '', ', '.join(f'{a}–{b} s' for a, b in silences) if silences else 'Aucun silence de plus de 0,4 s.', '']
if align:
    R += ['## Calage sur la vidéo', '', f'Pour que le drop ({align["drop_musique"]:.3f} s dans la musique) tombe à **{align["drop_video"]} s** dans la vidéo : '
          + (f'couper la musique à **{align["couper_musique_a"]:.3f} s**.' if align['couper_musique_a'] >= 0 else align['note'] + '.'),
          '', 'Temps forts disponibles dans la vidéo ensuite (pour placer les autres grands moments pile sur le temps) :',
          ', '.join(f'{x:.3f}' for x in align['temps_forts_dans_la_video'][:48]), '']
if A.transcribe:
    R += ['## Parole', '', f'{len(words)} mots, {speech_note}. Débit : {len(words) / (dur / 60):.0f} mots/min. Fichiers : `transcript.txt`, `words.json` (début/fin de chaque mot).', '']
    R += [f'- [{fmt(s["start"])}] {s["text"]}' for s in segs[:40]] + ([''] if segs else ['Aucune parole détectée.', ''])
R += ['## Images à regarder', '', '- `overview.png` : forme d’onde, énergie (rouge = drops, gris = sections, jaune = silences), spectrogramme (bleu en haut = temps forts)'] + (['- `drop.png` : zoom sur le drop principal'] if drops else [])
open(os.path.join(out, 'report.md'), 'w').write('\n'.join(R) + '\n')
print('\n'.join(R)); print(f'\n→ {out}')
