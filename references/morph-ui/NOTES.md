# Style « morph UI » — notes de référence

Source : `reference-morph-ui.mp4` (16,4 s, 16:9, 60 i/s), envoyée par Deno comme modèle de
« motion design très fluide, transitions dynamiques, effets de mouvement professionnels ».
Planches : `planche-0s-8s.jpg` et `planche-8s-16s.jpg` (4 images/s).

Réalisation de Claude dans ce style : `demos/formation-morph/` (20 s, 9:16, formation « Jumeau IA »).

## Le principe

**Un seul objet traverse toute la vidéo et ne coupe jamais** : logo → bouton → menu → carte →
barre → carte → progression → coche. Chaque étape change la forme (largeur, hauteur, arrondi,
couleur) de ce même objet avec un ressort, pendant que son contenu se floute et se remplace.

## Ce qu'il faut reprendre (avec minutages)

| Minutage | Ce qui se passe | Pourquoi ça marche |
|---|---|---|
| 0:00–0:01 | 3 éclats bleus convergent et forment le logo ; un halo bleu-lavande s'allume derrière | Le logo naît d'un mouvement, pas d'un fondu |
| 0:01–0:02 | Le logo glisse à gauche, le nom de marque s'écrit à droite | Révélation dans le sens de lecture |
| 0:02–0:03 | Le nom se floute et devient un bouton pilule « + Créer » avec ombre bleue douce | Le texte devient un objet cliquable |
| 0:03–0:04 | Main macOS qui clique ; le bouton s'incline en 3D vers le clic ; le fond passe du clair au sombre | Le clic a un effet physique et change le monde |
| 0:04–0:06 | Le bouton devient un menu sombre (4 lignes), survol qui glisse de ligne en ligne, clic | Un seul surlignage qui voyage, pas un par ligne |
| 0:06–0:07 | Le menu se floute, devient une carte « Ajouter des photos », bascule en 3D | Flou fort pendant le morph = transition invisible |
| 0:07–0:08 | La carte s'écrase en barre bleue inclinée, puis devient « Créer une publication » | Changement d'échelle brutal mais continu |
| 0:08–0:10 | Saisie « Nouvelle collection », clic « Publier » | Rythme humain, curseur qui reste près de l'action |
| 0:10–0:12 | « Publication en cours » : barres qui se remplissent, coches qui apparaissent | Attente transformée en spectacle |
| 0:12–0:14 | La carte se réduit en coche bleue lumineuse, réactions (pouce, cœur), « Publié !!! » | Fin émotionnelle sur un symbole simple |
| 0:14–0:16 | Retour au clair, « Partagez plus. Rapprochez-vous. » mot à mot | Slogan calme après l'énergie |

## Constantes

- Clair : lavande `#EEF0FA`, halo `rgba(150,190,255)` → `rgba(190,180,255)`.
- Sombre : `#0A0B10`, cartes `#16171E` avec liseré `rgba(255,255,255,.07)`, **lueur bleue**
  `rgba(18,105,255,.6)` sous la carte (dégradé radial, 1,5× la taille de la carte).
- Bleu d'action `#0A7FE0` / `#0A84FF`. Une seule couleur vive.
- Passage clair ↔ sombre : disque à bord doux qui grandit depuis le point de clic (0,5 s).
- Inclinaisons 3D : impulsion amortie `e^(−5,2u)·sin(10,5u)` à chaque clic et à chaque morph,
  10 à 25° max, `perspective(1800px)`.
- Contenu pendant un morph : sortie flou 18 px + échelle 1,05 en 0,2 s ; entrée flou 14 px → 0.
- Main macOS (pas la flèche) pour ce style.

## Validé par Deno

- Version 16:9 de `demos/formation-morph/` refaite avec cook (2 rounds) et validée : mise en page
  propre au 16:9 (pas un 9:16 réduit), texte grand et peu de mots (pilule « Mes formations → »),
  fiche produit en largeur, caméra ×1,2 sur chaque clic, écran qui s'assombrit pendant le clic avant
  le passage au noir, pilule qui s'incline vers la main au survol, fond sombre neutre #0D0B0E et
  cartes #141215 (mesurés sur la référence), aucune onde au clic.
