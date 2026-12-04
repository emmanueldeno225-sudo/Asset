---
name: ecoute-audio
description: « Écouter » un son, une musique, une voix ou la bande son d'une vidéo en le mesurant — tempo et temps forts, drops et montées d'énergie, sections, silences, tonalité, volume (LUFS, crête), couleur du son, transcription de la parole au mot près (faster-whisper, local), images à regarder (forme d'onde, énergie, spectrogramme), et calcul de l'endroit où couper une musique pour que son drop tombe à un instant précis d'une vidéo. Utiliser dès que Deno envoie un audio ou une vidéo et demande « écoute », « analyse la musique / le son », « quel tempo », « où est le drop », « transcris », « le son est-il bon / assez fort », « cale la musique sur la vidéo », ou avant de choisir, couper ou caler une musique pour un montage ou un motion design — même s'il ne nomme pas le skill.
---

# Écoute audio

Claude n'entend pas. Ce skill remplace l'oreille par des **mesures** et des **images du son**, puis
Claude raisonne dessus. Ce qu'il ne peut pas trancher (timbre, émotion, qualité d'un mixage) se
signale toujours à Deno avec des minutages à écouter au casque. Ne jamais écrire « ça sonne bien ».

## Installer (une fois par session)

```bash
pip install librosa soundfile matplotlib faster-whisper   # ffmpeg est déjà là
```

## Analyser

```bash
python3 .claude/skills/ecoute-audio/scripts/analyse.py <fichier audio ou vidéo> --out <dossier>
#   --transcribe [--lang fr] [--model base|small]   parole → transcript.txt + words.json (minutage de chaque mot)
#   --drop-at 3.5 [--drop 2]                         où couper la musique pour que le drop 1 (ou 2…) tombe à 3,5 s
#   --from 30 --to 60                                n'analyser qu'un passage
```

Puis, dans cet ordre :
1. Lis `report.md` (volume, tempo, drops classés, sections, silences, tonalité, parole, calage).
2. Regarde `overview.png` (forme d'onde ; énergie avec drops en rouge, sections en gris, silences en
   jaune ; spectrogramme avec les temps forts en bleu en haut). Les entrées d'instruments se voient :
   des aigus qui apparaissent = percussions/charleston, un mur plein = drop.
3. Si besoin, `drop.png` (zoom ±4 s sur le drop) et `beats.json` (tous les temps forts, en secondes).

## Comment s'en servir

- **Caler une musique sur une vidéo** : `--drop-at <instant de la transition-signature>`. Coupe la
  piste à `couper_musique_a`, puis place les autres grands moments de la vidéo sur les valeurs de
  `temps_forts_dans_la_video` (mesurées, pas un tempo arrondi : 124 BPM ≠ 125 BPM, l'écart cumulé
  dépasse 100 ms en 12 s). Le skill `sound-effects` décale sinon toute la musique pour coller.
- **Grille douteuse** : si le rapport dit « grille décalée », la grosse caisse ne tombe pas sur les
  temps de librosa ; décale les coupes de la valeur indiquée.
- **Choisir entre plusieurs drops** : le classement multiplie la hausse d'énergie par le niveau atteint
  (un vrai drop monte ET arrive fort). Une reprise après un passage calme monte beaucoup mais arrive
  moins fort : c'est souvent l'entrée des percussions, pas le drop.
- **Sous-titres / mots-clés animés** : `--transcribe` donne le début et la fin de chaque mot dans
  `words.json` ; anime chaque mot sur son minutage.
- **Volume** : repère réseaux sociaux −14 à −16 LUFS, crête vraie sous −1 dBFS (−4 dBFS avant
  compression AAC selon `sound-effects`).
- **Une voix off sur de la musique** : analyse les deux séparément ; pour séparer une voix d'une
  musique déjà mixée, le connecteur Higgsfield a `separate_stems` (crédits).

## Limites (à dire à Deno)

- Tonalité : fiable si la confiance est ≥ 0,6, sinon indicative.
- Ambiance, instruments, qualité perçue : non mesurés. Pour une description par un modèle qui entend
  vraiment, il faut une clé Gemini (à demander avec `request_credential`) — pas installé ici.
- Le modèle Whisper (≈ 140 Mo pour `base`) se télécharge au premier `--transcribe`.
