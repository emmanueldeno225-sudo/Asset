# Vidéos de référence

Ce dossier sert à Claude pour s'inspirer quand il crée une vidéo en motion design.
Claude ne « retient » pas ces vidéos d'une session à l'autre : il relit les notes
(`NOTES.md`) et les planches d'images de chaque style au début du travail.

## Organisation

Un sous-dossier par style :

```
references/
├── README.md                ← ce fichier
├── apple-style/             ← style Apple (fond clair, ressorts, flou, Dynamic Island)
│   ├── NOTES.md             ← ce qu'il faut reprendre, avec les minutages
│   ├── reference-apple-motion.mp4
│   ├── planche-1ips.jpg     ← une image par seconde (vue d'ensemble)
│   ├── planche-3s-8s.jpg    ← 5 images/s sur les morphings de cartes
│   └── planche-16s-21s.jpg  ← 5 images/s sur le curseur et la sortie 3D
└── morph-ui/                ← un seul objet qui se transforme sans coupe, clair → sombre, lueur bleue
    ├── NOTES.md
    ├── reference-morph-ui.mp4
    ├── planche-0s-8s.jpg
    └── planche-8s-16s.jpg
```

## Ajouter une référence

1. Mets un clip **court** (10 à 30 s, 720p suffit, moins de 50 Mo) dans le dossier du style,
   ou crée un nouveau dossier si c'est un nouveau style (ex. `references/dark-neon/`).
2. Dis à Claude ce que tu aimes dedans, par exemple : « les transitions entre 0:05 et 0:08 »,
   « le rythme du texte », « la couleur ». Une phrase suffit.
3. Claude analyse le clip (planches d'images, tempo) et complète le `NOTES.md` du style.
   Le skill `style-apple-deno` explique comment faire.

Garde peu de références mais bien choisies : 3 à 5 clips ciblés valent mieux que 50 vidéos longues.
Les vidéos que Claude produit dans ce style sont dans `demos/` (ex. `demos/deno-tiktok-apple/`).
