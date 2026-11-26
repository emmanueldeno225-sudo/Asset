# GTA 6 → Shorts TikTok

Transforme une longue vidéo de gameplay (lien YouTube ou fichier) en shorts verticaux 9:16 de 1 à 2 minutes.

```bash
pip install yt-dlp
python3 gta-shorts/make_shorts.py "https://www.youtube.com/watch?v=XXXX" --nb 5
python3 gta-shorts/make_shorts.py ma_video.mp4 --nb 3          # fichier déjà téléchargé
python3 gta-shorts/make_shorts.py "<lien>" --cookies cookies.txt  # si YouTube demande une connexion
```

- **Repérage** : volume sonore (explosions, tirs, crashs), pics soudains et densité de changements de plan.
- **Découpe** : passages de 60–120 s sans chevauchement, calés sur des moments calmes.
- **Format** : recadrage au centre 9:16, 1080×1920, 30 i/s, son normalisé à −14 LUFS (norme TikTok).
- Sortie dans `sortie/` + `rapport.json` (timecodes de chaque short).
