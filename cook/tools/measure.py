#!/usr/bin/env python3
"""Mesures cook pour le film formation 16:9.
  python3 cook/tools/measure.py cook/refs/R01.png cook/stills/r01/S01.png [R02 S02 ...]
Par paire (référence, rendu) :
  fill    part du cadre couverte par la boîte qui contient l'interface (pixels loin de la couleur de fond)
  ink     part des pixels qui ne sont pas du fond
  L, S    luminosité et saturation moyennes (0-1), et l'écart rendu - référence sur une grille 3x3
"""
import sys
import numpy as np
from PIL import Image


def load(p):
    return np.asarray(Image.open(p).convert('RGB').resize((480, 270), Image.BILINEAR)).astype(np.float32) / 255


def stats(a):
    border = np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3), a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    dist = np.sqrt(((a - bg) ** 2).sum(-1))
    mask = dist > 0.12
    ink = float(mask.mean())
    if mask.any():
        ys, xs = np.where(mask)
        # boîte robuste : percentiles pour ignorer un halo ou un curseur isolé
        x0, x1 = np.percentile(xs, [2, 98]); y0, y1 = np.percentile(ys, [2, 98])
        fill = float((x1 - x0) * (y1 - y0) / (a.shape[0] * a.shape[1]))
    else:
        fill = 0.0
    mx, mn = a.max(-1), a.min(-1)
    L = (mx + mn) / 2
    S = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    grid = lambda m: np.array([[m[i * 90:(i + 1) * 90, j * 160:(j + 1) * 160].mean() for j in range(3)] for i in range(3)])
    return fill, ink, float(L.mean()), float(S.mean()), grid(L), grid(S)


args = sys.argv[1:]
print(f"{'paire':<34} {'fill ref':>8} {'fill rendu':>10} {'ink ref':>8} {'ink rendu':>9} {'dL':>6} {'dS':>6}  pire case dL/dS")
for r, s in zip(args[::2], args[1::2]):
    fr, ir, Lr, Sr, gLr, gSr = stats(load(r))
    fs, is_, Ls, Ss, gLs, gSs = stats(load(s))
    dL, dS = gLs - gLr, gSs - gSr
    k = np.unravel_index(np.argmax(np.abs(dL) + np.abs(dS)), dL.shape)
    name = f"{r.split('/')[-1]} vs {'/'.join(s.split('/')[-2:])}"
    print(f"{name:<34} {fr:8.2f} {fs:10.2f} {ir:8.2f} {is_:9.2f} {Ls - Lr:+6.2f} {Ss - Sr:+6.2f}  case{k}: {dL[k]:+.2f}/{dS[k]:+.2f}")
