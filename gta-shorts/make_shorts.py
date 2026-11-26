#!/usr/bin/env python3
"""Transforme une longue vidéo (lien YouTube ou fichier) en shorts verticaux 9:16.

Étapes :
  1. Télécharge la vidéo (yt-dlp) si on donne un lien.
  2. Analyse : volume sonore (explosions, tirs, cris) + densité de changements
     de plan (action, poursuites) seconde par seconde.
  3. Choisit les meilleurs passages de 60 à 120 s, sans chevauchement,
     en coupant sur des moments calmes pour ne pas trancher une action.
  4. Recadre au centre en 9:16 (1080x1920), 30 i/s, H.264 + AAC, prêt pour TikTok.

Usage :
  python3 make_shorts.py "https://www.youtube.com/watch?v=..." [--nb 5] [--cookies cookies.txt]
  python3 make_shorts.py ma_video.mp4 --nb 3
"""
import argparse, json, math, os, re, subprocess, sys

def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)

def download(url, outdir, cookies=None):
    cmd = ["yt-dlp", "--js-runtimes", "node", "-f",
           "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]/b",
           "--merge-output-format", "mp4", "-o", os.path.join(outdir, "source.%(ext)s"),
           "--print", "after_move:filepath", "--no-playlist", url]
    if cookies:
        cmd[1:1] = ["--cookies", cookies]
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        sys.exit("Échec du téléchargement :\n" + p.stderr[-1500:])
    return p.stdout.strip().splitlines()[-1]

def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,width,height", "-of", "json", path]).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in d["streams"])
    return float(d["format"]["duration"]), v["width"], v["height"], has_audio

def loudness_per_second(path, dur):
    """Volume moyen (dB RMS) par seconde."""
    p = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vn", "-af",
        "asetnsamples=n=48000,aresample=48000,astats=metadata=1:reset=1,"
        "ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"],
        text=True, capture_output=True)
    vals = [float(x) if x not in ("-inf", "inf") else -90.0
            for x in re.findall(r"RMS_level=(-?[\d.]+|-?inf)", p.stderr)]
    n = int(math.ceil(dur))
    vals = (vals + [-90.0] * n)[:n]
    return vals

def scene_changes(path):
    """Instants (s) des changements de plan / gros mouvements."""
    p = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-an", "-vf",
        "fps=4,scale=320:-2,select='gt(scene,0.25)',showinfo", "-f", "null", "-"],
        text=True, capture_output=True)
    return [float(t) for t in re.findall(r"pts_time:([\d.]+)", p.stderr)]

def normalize(xs):
    lo, hi = min(xs), max(xs)
    return [0.0 if hi == lo else (x - lo) / (hi - lo) for x in xs]

def score_seconds(dur, loud, cuts):
    n = len(loud)
    cut_density = [0.0] * n
    for t in cuts:
        i = int(t)
        if i < n:
            cut_density[i] += 1
    # lissage sur 5 s
    def smooth(xs, w=5):
        out, half = [], w // 2
        for i in range(len(xs)):
            seg = xs[max(0, i - half): i + half + 1]
            out.append(sum(seg) / len(seg))
        return out
    L = normalize(smooth(loud))
    C = normalize(smooth(cut_density))
    # bonus aux pics soudains de volume (explosion, crash)
    peaks = [0.0] + [max(0.0, loud[i] - loud[i - 1]) for i in range(1, n)]
    P = normalize(smooth(peaks, 3))
    return [0.5 * L[i] + 0.3 * C[i] + 0.2 * P[i] for i in range(n)]

def pick_clips(score, loud, nb, min_len, max_len, skip_start, skip_end):
    n = len(score)
    pref = [0.0]
    for s in score:
        pref.append(pref[-1] + s)
    candidates = []
    for length in range(min_len, max_len + 1, 10):
        for start in range(skip_start, max(skip_start, n - skip_end - length) + 1, 2):
            end = start + length
            if end > n - skip_end:
                break
            avg = (pref[end] - pref[start]) / length
            # légère préférence pour 75-100 s, la zone idéale sur TikTok
            bonus = 0.03 if 75 <= length <= 100 else 0.0
            candidates.append((avg + bonus, start, end))
    candidates.sort(reverse=True)
    chosen = []
    for sc, s, e in candidates:
        if all(e + 5 <= cs or s >= ce + 5 for _, cs, ce in chosen):
            chosen.append((sc, s, e))
        if len(chosen) >= nb:
            break
    # cale début/fin sur le moment le plus calme à ±3 s (évite de couper une action)
    def calm(t):
        window = range(max(0, t - 3), min(n - 1, t + 3) + 1)
        return min(window, key=lambda i: loud[i])
    out = []
    for sc, s, e in chosen:
        s2, e2 = calm(s), calm(e)
        if min_len <= e2 - s2 <= max_len:
            s, e = s2, e2
        out.append((sc, s, e))
    return sorted(out, key=lambda c: c[1])

def render(src, start, end, w, h, has_audio, out):
    vf = []
    if w / h > 9 / 16:          # vidéo horizontale -> recadrage au centre
        vf.append("crop=ih*9/16:ih:(iw-ih*9/16)/2:0")
    elif w / h < 9 / 16:
        vf.append("crop=iw:iw*16/9:0:(ih-iw*16/9)/2")
    vf += ["scale=1080:1920:flags=lanczos", "setsar=1", "fps=30",
           "fade=t=in:st=0:d=0.3", f"fade=t=out:st={end - start - 0.4}:d=0.4"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-to", str(end), "-i", src,
           "-vf", ",".join(vf), "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    if has_audio:
        cmd += ["-af", f"loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st={end - start - 0.4}:d=0.4",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    run(cmd + [out])

def fmt(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", help="lien YouTube ou fichier vidéo")
    ap.add_argument("--nb", type=int, default=5, help="nombre de shorts (défaut 5)")
    ap.add_argument("--min", type=int, default=60)
    ap.add_argument("--max", type=int, default=120)
    ap.add_argument("--out", default="sortie")
    ap.add_argument("--cookies", help="fichier cookies.txt exporté de YouTube")
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    src = a.source
    if re.match(r"https?://", src):
        print("Téléchargement…")
        src = download(src, a.out, a.cookies)
    dur, w, h, has_audio = probe(src)
    print(f"Source : {fmt(dur)} — {w}x{h}")
    if dur < a.min:
        sys.exit("Vidéo trop courte pour un short de 1 min.")

    print("Analyse du son…")
    loud = loudness_per_second(src, dur) if has_audio else [0.0] * int(math.ceil(dur))
    print("Analyse des scènes…")
    cuts = scene_changes(src)
    score = score_seconds(dur, loud, cuts)

    skip = 15 if dur > 600 else 0   # évite intro/outro des longues vidéos
    max_len = min(a.max, int(dur) - 2 * skip)
    clips = pick_clips(score, loud, a.nb, a.min, max_len, skip, skip)

    report = []
    for i, (sc, s, e) in enumerate(clips, 1):
        out = os.path.join(a.out, f"short_{i:02d}_{fmt(s).replace(':', 'm')}.mp4")
        print(f"Short {i} : {fmt(s)} → {fmt(e)} ({e - s} s, score {sc:.2f})")
        render(src, s, e, w, h, has_audio, out)
        report.append({"fichier": out, "debut": fmt(s), "fin": fmt(e),
                       "duree_s": e - s, "score": round(sc, 3)})
    with open(os.path.join(a.out, "rapport.json"), "w") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"Terminé : {len(report)} shorts dans {a.out}/")

if __name__ == "__main__":
    main()
