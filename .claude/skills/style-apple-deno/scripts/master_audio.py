#!/usr/bin/env python3
"""Mastering + assemblage : mix.wav + vidéo muette → MP4 final à −16 LUFS (±0,5) et crête vraie sous −4 dBFS,
mesurés sur le MP4 déjà encodé en AAC (l'encodage remonte les crêtes). Même méthode que sound_pass.

    python3 master_audio.py <mix.wav> <vidéo muette> <sortie.mp4> [--lufs -16] [--crete -4]
"""
import re, argparse, subprocess

ap = argparse.ArgumentParser()
ap.add_argument('mix'); ap.add_argument('video'); ap.add_argument('sortie')
ap.add_argument('--lufs', type=float, default=-16.0); ap.add_argument('--crete', type=float, default=-4.0)
A = ap.parse_args()
run = lambda c: subprocess.run(c, capture_output=True, text=True)


def export(g, lim):
    af = f"volume={g}dB" + (f",alimiter=limit={lim}:attack=2:release=60:level=false" if lim else "")
    r = run(['ffmpeg', '-y', '-v', 'error', '-i', A.video, '-i', A.mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', af,
             '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', A.sortie])
    assert r.returncode == 0, r.stderr


def mesure(p, mono=False):
    o = run(['ffmpeg', '-nostats', '-i', p] + (['-ac', '1'] if mono else []) + ['-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+([-\d.]+) LUFS', o)[-1]), float(re.findall(r'Peak:\s+([-\d.]+) dBFS', o)[-1])


g, lim = 0.0, 0
for it in range(12):
    export(g, lim); I, P = mesure(A.sortie)
    print(f'passe {it+1}: gain {g:+.1f} dB, limiteur {lim or "non"} → {I:.1f} LUFS, crête vraie {P:.1f} dBFS')
    if abs(I - A.lufs) <= 0.5 and P < A.crete: break
    if P >= A.crete: lim = round((lim or 0.6)*0.9, 3)
    if abs(I - A.lufs) > 0.5: g = round(g + (A.lufs - I), 1)
Im, Pm = mesure(A.sortie, mono=True)
print(f'FINAL {A.sortie}: {I:.1f} LUFS, crête vraie {P:.1f} dBFS | en mono {Im:.1f} LUFS, crête {Pm:.1f} dBFS')
