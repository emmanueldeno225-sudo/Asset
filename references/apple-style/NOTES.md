# Style Apple — notes de référence

Source : `reference-apple-motion.mp4` (33 s, 16:9, 30 i/s), envoyée par Deno comme modèle du
« style animation motion Apple ». Planches : `planche-1ips.jpg` (1 image/s),
`planche-3s-8s.jpg` et `planche-16s-21s.jpg` (5 images/s).

Réalisation de Claude dans ce style : `demos/deno-tiktok-apple/` (20 s, 9:16, validée par Deno).

## Ce qu'il faut reprendre (avec minutages)

| Minutage | Ce qui se passe | Pourquoi ça marche |
|---|---|---|
| 0:00–0:01 | « Is it possible to learn » : mots qui arrivent un par un, sortis d'un flou, sur fond blanc cassé | Le flou + léger glissement donne une impression de mise au point d'objectif, très Apple |
| 0:01–0:03 | Le logo Apple apparaît, puis une pilule blanche « Motion Graphics » sort de derrière | Un objet naît d'un autre : rien n'apparaît de nulle part |
| 0:03–0:06 | Carte noire (minuteur) qui se transforme en pilule Dynamic Island « 20:00 Well / Yes » | Morphing continu de la forme (largeur, hauteur, arrondi) au lieu d'une coupe |
| 0:06–0:09 | La pilule redevient une carte (app Notes) qui grandit ; la caméra plonge dedans ; le texte se tape avec un flou par lettre | La caméra va chercher l'information, puis recule |
| 0:09–0:11 | Barre de recherche blanche sur fond noir, mots bleus lumineux « Expressions » « Timing » | Seul moment sombre : contraste fort, un seul accent de couleur |
| 0:13–0:16 | Bulles de message (vert, bleu iMessage) qui poussent les autres | Vocabulaire iOS connu de tous |
| 0:16–0:21 | Carte blanche ombrée, curseur « main » macOS qui survole, la carte bascule en 3D et tombe hors champ | Le curseur guide l'œil ; la sortie 3D termine le geste |
| 0:21–0:22 | « MORPHING » : lettres qui changent de largeur/graisse puis se stabilisent | Typo vivante, mais une seule fois |
| 0:22–0:27 | Bouton bleu rond → carte produit « iPhone 17 / Pay » → pilule « Track Order » | Un même objet traverse plusieurs états |

## Constantes observées

- Fond : blanc cassé `#F2F2F4` à lavande très pâle `#EEF0FA` ; gris `#E3E3E6` sur une section.
- Cartes : noir pur `#000` (arrondi ~22 % de la hauteur) ou blanc avec ombre très douce et large.
- Typo : grotesque type SF Pro, graisse 600–800, interlettrage serré sur les titres.
- Mouvement : ressorts sans rebond pour les déplacements, petit rebond seulement sur les pilules
  qui s'ouvrent ; rien de linéaire ; pas de coupe franche, tout se transforme.
- Caméra : zooms longs et doux vers l'élément actif, puis recul pour montrer l'ensemble.
- Aucun grain, aucun néon (sauf le passage sombre « Expressions »), aucun cadre HUD.

## Ce que dit la voix de la référence (transcrite avec ecoute-audio)

> « Is it possible to learn Apple-style motion graphics in 20 minutes? Well, yes. Most people don't
> realize how simple it is. You just need two components: expression, timing. And if you add
> 60 frames per second, you're going to get that buttery smooth Apple-style animations. […] We're
> going to use the technique known as morphing. It will allow us to go from one shape to another.
> And if you use the right timing and bounce expression, it will look premium […] »

Traduction pour nous : **morphing** (une forme devient la suivante) + **timing** juste + **rebond
dosé** (expression « bounce ») + **60 i/s**. C'est exactement ce que codent nos ressorts.

## Ajouts validés par Deno (vidéo `deno-tiktok-apple`)

- Format vertical 1080×1920 à 60 i/s, 20 s.
- Ouverture d'app iOS : l'icône tapée s'agrandit et devient l'iPhone.
- Logo TikTok : utiliser l'icône 3D fournie par Deno (`demos/deno-tiktok-apple/assets/tiktok-icon.png`).
- Recherche : on tape « DenoZ » ; le compte est @deno_z.
- Lecture de bio façon paroles Apple Music (ligne active nette, les autres pâles et floues).
- Dynamic Island pour confirmer une action (« Tu suis DENO »).
- Carte de fin : « Abonne-toi. » lettre par lettre + pilule noire @deno_z.
