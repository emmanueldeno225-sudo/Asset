# Cook ledger: formation 16:9

Started: 2026-12-04 07:25 UTC
Time: cap 2 h
Bar: mise en page 9 | lumière 9 | couleur 9 | typo/composants 9 | lisibilité 9 | mouvement 9 (sur 10)
Calibration offset: aucun (critiques auto-évaluées, voir Decisions)
Usage: non lisible
Gate: stills approved [yes, Deno : « ok, lance le rendu final »] | final render [fait et vérifié]
Best so far: round 02, `cook/stills/r02/`, commit de fin de round 02

## Decisions

- 07:25 Pas de question d'intake : la demande répond à tout ; cap 2 h (petite tâche, défaut cook 1,5 h + rendu).
- 07:25 Critiques auto-évaluées et marquées comme telles : pas de sous-agents sans demande explicite de Deno. Compensation : mesures (cook/tools/measure.py) et avis de Deno décisif.
- 07:25 Minutage inchangé pour réutiliser la bande son calée sur le temps (écarts mesurés 1 ms / 0 ms / 0 ms).
- 07:25 Version 9:16 intouchée : tous les changements passent par le drapeau WIDE de la page.

## User feedback inbox

- 07:20 "refais la vidéo formation 16:9 avec cook" | round 1 | done, proof: cook/compare/r02/all.jpg
- "ok, lance le rendu final" | après round 02 | done (rendu final lancé)

---

## Round 00 (état de départ)

Stills: `cook/stills/r00/` | Side by side: `cook/compare/r00/all.jpg`
Scores, eyeballed (self-scored, 1 critique = moi) : mise en page 6,5 | lumière 6,5 | couleur 6 | typo 7 | lisibilité 6 | mouvement 8
Measured (cook/tools/measure.py, 480×270) :
- saturation moyenne rendu − référence : S04 +0,25, S05 +0,12, S06 +0,18, S07 +0,21, S08 +0,25 (scènes sombres trop bleues)
- part du cadre (fill) : proche de la référence sauf S06 0,28 contre 0,11 ; les scènes sombres de la référence se mesurent mal (carte sombre sur fond sombre)
Top gaps :
1. S02–S04, S06–S07 : texte 2 à 3 fois trop petit (référence : peu de mots, grands).
2. S05 : carte produit en colonne (pensée 9:16) au milieu d'un écran large.
3. Couleur : halo violet au début (interdit), scènes sombres trop saturées en bleu ; ondes au clic (interdit).
Next focus: mise en page 16:9 dédiée (typo ×1,5 à ×2,5, cartes en largeur), caméra plus proche sur les clics, couleur des scènes sombres.

## Round 01

Time: 07:25 to 07:30 | total elapsed 0,1 h
Usage: non lisible
Focus: mise en page et typographie en 16:9 (écart le plus grand, round 00), puis couleur des scènes sombres (mesurée)

Changes:
- Mise en page 16:9 dédiée (classe `.wide`, drapeau WIDE) : logo/nom ×1,5, pilule « Mes formations → » en 62 px, menu 40 px, fiche produit en largeur (affiche à gauche, détails à droite), saisie 48 px, progression 34 px, coche 280 px, texte de fin 140 px sur 1920 px de large.
- Caméra plus proche sur chaque clic (×1,18 à ×1,28).
- Halo clair bleu au lieu de lavande/violet ; lueur sombre ×0,5 et resserrée (1,2× la carte) ; ondes de clic retirées en 16:9.
- Corrigé dans le round : titre produit sur 3 lignes (48 px) et texte de fin coupé (largeur 1920).

Stills: `cook/stills/r01/` | Side by side: `cook/compare/r01/all.jpg` | Mouvement : planches 3,36–4,0 s et 5,45–9,3 s

Scores, eyeballed (self-scored, 1 critique = moi ; référence ≈ 8,5) :
mise en page 8,5 | lumière 8,5 | couleur 8,5 | typo 8,5 | lisibilité 9 | mouvement 8,3

Measured (cook/tools/measure.py) :
- saturation rendu − référence, scènes sombres : S04 +0,11, S05 +0,03, S06 +0,04, S07 +0,08, S08 +0,16 (round 00 : +0,25 / +0,12 / +0,18 / +0,21 / +0,25)
- rendu des images : 9 images en 1920×1080 par Playwright, sans flou de mouvement (aperçu)

Not checked this round:
- son (minutage inchangé, piste non retouchée) ; rendu final (attend l'accord de Deno)

Top gaps:
1. 3,6–3,7 s : la pilule devient une carte gris terne sur fond clair, un disque noir à bord net sort derrière ; la référence assombrit tout l'écran.
2. S08 : halo encore un peu trop bleu (+0,16 de saturation).
3. S04 : menu correct mais un peu petit dans le cadre à zoom 1,0.

Stop check: bar [no] | cap [non atteint] | stills approved [no] | final checked [no] -> round 02
Next focus: transition clair → sombre (mouvement), halo de la coche.

## Round 02

Time: 07:30 to 07:33 | total elapsed 0.13 h
Usage: non lisible
Focus: mouvement de la transition clair → sombre (pire écart du round 01), puis couleur des scènes sombres (mesurée)

Changes:
- Voile plein écran qui assombrit tout pendant le clic (3,38–3,6 s), disque sombre plus tôt (3,42–3,9 s), carte qui passe au noir en 0,16 s : plus de carte gris terne.
- Fond sombre et cartes alignés sur les couleurs mesurées de la référence : fond #0D0B0E (au lieu de #0A0B11), carte #141215 → [20,18,21] (au lieu de #16171E). Lueur sous la carte : identique à la référence (#0D162A contre #0D1629), intensité ×0,62.
- Coche 240 px (au lieu de 280), caméra ×1,18 : environ un quart de la hauteur.
- La pilule s'incline vers la main pendant le survol (−7° / +13°), comme dans la référence.

Stills: `cook/stills/r02/` | Side by side: `cook/compare/r02/all.jpg` | Aperçu brouillon : `cook/apercu-round2-16x9.mp4` (720p, 30 i/s, sans flou, son calé)

Scores, eyeballed (self-scored, 1 critique = moi ; référence ≈ 8,5) :
mise en page 9 | lumière 8,8 | couleur 9 | typo 9 | lisibilité 9,2 | mouvement 8,9

Measured (cook/tools/measure.py et échantillons de couleur) :
- saturation rendu − référence, 9 plans : +0,04 / +0,05 / −0,04 / −0,04 / −0,08 / −0,09 / −0,08 / −0,03 / −0,02 (round 00 : jusqu'à +0,25)
- fond sombre : référence #0D0B0E, rendu aligné ; sous l'objet : #0D1629 contre #0D162A
- aperçu : 600 images en 1920×1080 rendues en 32 s (4 processus), soit environ 0,05 s par image sans flou

Not checked this round:
- son à l'oreille (non revu : minutage inchangé, écarts au temps mesurés au round précédent 1 ms / 0 ms / 0 ms)
- avis de critiques indépendants (pas de sous-agents sans demande explicite)

Top gaps (auto-évalués) :
1. Le disque sombre reste visible une fraction de seconde (3,62 s) avant de couvrir l'écran.
2. Scènes sombres un peu moins saturées que la référence (−0,08) : la référence a une icône violette/bleue saturée sur sa carte.
3. Texte de fin plus gras que la référence (choix de style Apple conservé).

Progress note sent: 07:33
Stop check: bar [auto-évaluée oui, non décisive] | cap [non atteint] | stills approved [no] | final checked [no] -> Gate : attendre l'accord de Deno avant le rendu final
Next focus: retours de Deno ; sinon rendu final (60 i/s, 4 sous-images de flou) + pose de la bande son calée.

## Ship

Time: 07:46 UTC | durée totale du run : 07:25 → 07:46
Rendu final : `demos/formation-morph/formation-jumeau-ia-16x9.mp4`, 1200 images en 199 s (4 processus, 4 sous-images de flou par image, soit environ 0,17 s par image).
Contrôle du fichier (measured, ffprobe / ebur128) : h264 1920×1080, 60 i/s, 20,000 s, piste AAC ; −16,4 LUFS intégré, crête vraie −4,7 dBFS.
Son : piste du 9:16 posée telle quelle (même minutage) ; écarts au temps mesurés 1 ms / 0 ms / 0 ms ; non revu à l'oreille.
Première image : fond uni (comme la référence) ; couverture proposée `demos/formation-morph/couverture-16x9.jpg` (7,2 s) à choisir à la publication.
Stop check: bar [auto-évaluée oui] | cap [respecté] | stills approved [yes] | final checked [yes] -> run terminé. Le prochain run cook commencera par archiver ce dossier dans cook-archive/2026-12-04/.
