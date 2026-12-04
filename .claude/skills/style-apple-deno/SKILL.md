---
name: style-apple-deno
description: Créer une vidéo verticale en motion design « style Apple » pour Deno Digital (TikTok, Reels, Shorts, 9:16, 60 i/s) — fond blanc cassé, texte qui sort du flou mot par mot, cartes et pilules Dynamic Island qui se transforment, ressorts sans à-coups, caméra qui suit un curseur macOS et zoome sur chaque clic, interface d'app reconstruite (iPhone, TikTok, recherche, profil, bouton s'abonner), ouverture d'app iOS, sortie 3D, bruitages réels calés sur l'image. Utiliser dès que Deno demande « style Apple », « animation Apple », « comme la vidéo Apple », « motion design haut de gamme / épuré », une démo d'app ou de profil animée, une pub ou un teaser pour ses formations dans ce style, ou envoie une référence Apple — même s'il ne nomme pas le skill. Pas pour un montage de facecam (utiliser montage-style-deno) ni pour un simple téléphone 3D sur un enregistrement d'écran (telephone-3d-clics).
---

# Style Apple — Deno Digital

Le but : une vidéo qui donne l'impression d'une keynote Apple. Rien n'apparaît de nulle part,
tout se transforme ; la caméra va chercher l'information puis recule ; chaque mouvement a
l'élan d'un objet physique. Le style a été validé par Deno sur `demos/deno-tiktok-apple/`
(c'est l'exemple complet à relire quand un détail manque ici).

## 0. Avant de commencer

1. Lis `references/apple-style/NOTES.md` à la racine du dépôt et regarde `planche-1ips.jpg`.
   C'est la référence de Deno ; ce skill en est la traduction en règles.
2. Si Deno envoie une nouvelle vidéo de référence, regarde-la avec le skill `claude-real-video`
   (`crv <video> -o crv-out/<slug> --grid --adaptive --fps-floor 0.25`) et écoute sa bande son avec
   `ecoute-audio` (voix transcrite, tempo, drops) ; à défaut, analyse-la avec
   `.claude/skills/style-apple-deno/scripts/ref-sheet.sh <video> <dossier>` (ajoute `<début_s> <durée_s>` pour zoomer sur un passage) (planches d'images), regarde les planches, puis
   ajoute ce qu'il faut reprendre dans le `NOTES.md` du style (minutage → ce qui se passe →
   pourquoi ça marche). Range le clip dans `references/<style>/`.
3. Charge aussi, au besoin : `apple-design` (ressorts, matières), `choreograph` (ordre et
   chevauchements), `sound-effects` (passe son). Ce skill dit déjà quelles valeurs prendre.

## 1. Le brief (un seul message, puis on avance)

Seul le sujet est indispensable. Ce qui manque, décide-le et dis ce que tu as choisi.
- Sujet et message final (ex. « trouve mon compte et abonne-toi »).
- Vrais visuels : captures d'écran, logo, photo, miniatures. **Montre les vraies choses
  depuis leur source** ; ne dessine que ce qui n'existe pas.
- Durée (défaut 20 s), format (défaut 1080×1920, 60 i/s).
- Musique : la sienne ou une piste Mixkit proposée par `sound-effects` (`MUSIC.md`).

Faits : jamais de chiffres inventés. Les compteurs, noms et textes viennent des captures de Deno.
Les exemples d'interface (suggestions de recherche, légendes) peuvent être inventés s'ils restent
crédibles ; signale-les dans le rapport final.

Identité Deno Digital : compte TikTok **@deno_z**, nom affiché **DENO ⭐**, on tape **« DenoZ »**
dans la recherche, bio « Formation IA & Business Digital », lien `denoservice.mychariow.shop`.
Couleurs de marque : jaune `#FED32F`, bleu `#1E46A0`. Logo TikTok : l'icône 3D fournie par Deno
(`demos/deno-tiktok-apple/assets/tiktok-icon.png`), à utiliser à chaque fois que le logo TikTok
apparaît (icône tapée, écran de lancement, pilule de fin).

## 2. Le plan (écris-le avant de coder)

Un tableau, une ligne par moment : temps, action, cible caméra, son. Mets-le en commentaire en
haut du script. Structure type sur 20 s :

| Temps | Moment | Son |
|---|---|---|
| 0–1,4 | Titre de 2–3 mots qui sort du flou mot par mot | swoosh doux |
| 1,2–2,2 | L'objet principal se matérialise (icône, carte, pilule) ; le curseur arrive et clique | pop, clic |
| 2,2–3 | Transformation-signature : ouverture d'app (icône → iPhone) ou carte qui grandit | whoosh — **la musique démarre son groove ici** |
| 3–16 | 3 à 5 actions à l'écran, une à la fois, caméra sur le curseur | clic par action, pop/ding par confirmation |
| 16–17 | Recul : l'iPhone bascule en 3D et rapetisse vers le haut | whoosh + montée |
| 17–20 | Carte de fin : mot-clé lettre par lettre, pilule noire qui pousse, sous-titre ; tenir 1,5 s | impact doux, ding |

Une idée par moment. Une seule chose principale bouge à la fois ; le reste est immobile
ou suit (règle de `choreograph`).

## 3. Les règles du style (en chiffres)

**Couleurs.** Fond `linear-gradient(#F6F6F8 → #EEEFF5 → #E8EAF3)`. Texte `#1D1D1F`, secondaire
`#6E6E73`. Cartes noires `#000` ou blanches avec ombre `0 20px 50px rgba(0,0,0,.18)`.
Un seul accent par scène (jaune Deno, rouge TikTok `#FE2C55`, bleu iOS `#0A84FF` ou vert `#34C759`
pour une validation). Lueurs cyan/rose très diffuses autorisées derrière la carte de fin.

**Typo.** Titres : Inter 700–800, 110–124 px, interlettrage −0,035 à −0,04 em, interligne 1,05–1,08.
Interface TikTok : TikTok Sans. Polices dans `assets/fonts/`.

**Ressorts** (vocabulaire Apple : `response` en secondes, `damping` 1 = sans rebond).
`SP(t, t0, response, damping)` est dans `references/components.md`.

| Usage | response | damping |
|---|---|---|
| Déplacement, page qui pousse, caméra | 0,38–0,42 | 1 |
| Texte qui sort du flou | 0,5–0,55 | 1 |
| Matérialisation d'icône, pilule qui s'ouvre, bulle | 0,5 | 0,72–0,8 |
| Ouverture d'app (icône → iPhone) | 0,55 | 0,9 |
| Retour d'un bouton relâché | (w 22) | 0,55 |

Le rebond est réservé à ce qui « s'ouvre » avec élan (pilule, bulle, icône). Un texte qui apparaît
ne rebondit jamais.

**Texte qui sort du flou.** Par mot (titres) ou par lettre (mot-clé de fin) : flou 16–18 px → 0,
y +34 → 0, échelle 0,94 → 1, opacité ×1,3 bornée. Décalages **non réguliers** (mots :
0,12 / 0,40 / 0,58 s ; lettres : 0,035 s avec une pause avant la ponctuation). Sortie plus rapide
que l'entrée : 0,25 s, `easeIn`, flou 14 px, y −20.

**Caméra.** Un calque `#world` : `translate(540,960) scale(z) translate(-cx,-cy)`.
Les cibles caméra visent l'endroit où va le curseur ; elles sont lissées par un ressort critique
(response 0,38) **pré-calculé** à 240 Hz, zoom interpolé en logarithme. Zoom 1,0 (vue d'ensemble)
→ 1,5–2,1 sur l'élément cliqué. Reviens à 1,0 pendant les transitions de page pour qu'on voie le
mouvement entier, puis replonge.

**Curseur.** Flèche macOS (noire, contour blanc), 60×87 px dans le monde, ombre douce.
Appui : échelle 0,82 au moment exact du clic + onde qui s'élargit (0,5 s). On le cache pendant
la saisie au clavier et pendant l'ouverture d'app.

**Transitions autorisées** (code dans `references/components.md`) :
- Ouverture d'app : l'icône devient l'iPhone (`clip-path: inset(... round r)` + échelle), le logo
  à l'intérieur garde la taille de l'icône au départ.
- Page qui pousse (iOS) : nouvelle page x 1080 → 0, ancienne −324 et assombrie à 35 %.
- Élément partagé : l'avatar vole d'un écran à l'autre en arc.
- Dynamic Island : 330×92 → 1000×190 (rebond), contenu en fondu à partir de 55 % ; se referme sans rebond.
- Pilule qui pousse depuis un cercle (carte de fin).
- Lecture « paroles Apple Music » : ligne active nette, autres à 20 % d'opacité + flou 1,6 px.
- Survol : élévation 1,05 + ombre ; bouton : 0,955 à l'appui, couleur qui se fond à la relâche.
- Sortie 3D : `rotateX 17° rotateY −13° scale 0,57 translateY −340`, puis légère flottaison.

**Interdit** : coupe franche entre deux scènes, `linear`, décalages réguliers, néon et lueurs
partout, grain, cadres HUD, emoji dans un titre, plus d'un accent par scène, rebond sur un fondu,
texte plus petit que lisible une fois zoomé (≥ 26 px à l'écran).

## 3 bis. Variante « morph UI » (un seul objet qui se transforme)

Quand Deno veut « très fluide, transitions dynamiques » ou envoie une démo d'interface qui ne
coupe jamais : lis `references/morph-ui/NOTES.md` et pars de `demos/formation-morph/index.html`
(validé comme test sur sa formation). Un seul élément `#obj` traverse toute la vidéo ; sa
géométrie est une somme de ressorts entre des états `[t, w, h, r, cx, cy, response, damping]`,
son contenu change par couches floutées, chaque clic et chaque morph donne une impulsion 3D
amortie ; passage clair → sombre par un disque à bord doux depuis le point de clic ; lueur
bleue sous la carte en mode sombre ; main macOS au lieu de la flèche.

**Les deux formats depuis la même page** : `const WIDE = location.pathname.includes('-169')`,
`VIDEO` en 1920×1080 si `WIDE`, un lien `index-169.html → index.html`, puis rendre les deux fichiers.
En 16:9, ne pas rétrécir la version verticale (texte trop petit, cartes en colonne au milieu d'un
écran large) : écrire une mise en page dédiée sous la classe `.wide` (états `ST_W`, curseur `CUR_W`,
caméra `CAM_W`), avec texte grand et peu de mots, cartes en largeur et caméra plus proche sur les
clics. Méthode validée avec cook sur `demos/formation-morph/` (voir `cook/ROUNDS.md` de ce run).
Les éléments hors caméra (fondus, halos) se placent avec `W2S(x, y)`. La piste son mixée pour un
format se pose telle quelle sur l'autre si le minutage est identique.

**Musique calée** : coupe la piste pour que son pic tombe sur la transition-signature, puis cale
les autres grands moments sur les temps **mesurés** par librosa (pas sur un tempo arrondi) ;
sinon `sound_pass.py` décale toute la musique pour mieux coller et le pic part ailleurs.

## 4. Construire

Pars de `assets/starter.html` : copie-le en `demos/<projet>/index.html`, copie `assets/fonts/` en
`demos/<projet>/fonts/`, et mets les visuels dans `demos/<projet>/assets/`.
Il contient déjà : scène 1080×1920, fond, caméra pré-calculée, curseur + ondes, titre qui sort du
flou, iPhone avec écran 1080×2340 mis à l'échelle, carte de fin. Ajoute l'interface dans `#ui`.

Contrat de page (rendu image par image) :
- `window.seek(t)` fixe **tout** pour l'instant t : aucune transition CSS, aucun minuteur,
  aucun état gardé d'une image à l'autre. Ce qui a un historique (caméra) est pré-calculé.
- N'expose `window.seek` qu'après `document.fonts.ready` **et** `img.decode()` de toutes les images,
  et après avoir mesuré ce qu'il faut (lignes de texte via `getClientRects`).
  N'écris **pas** `function seek(t)` au niveau global : une déclaration de fonction existe dès le
  chargement, le rendu démarrerait avant l'initialisation. Nomme-la `seekFrame` et fais
  `window.seek = seekFrame` à la fin de l'init.
- Pour cacher un bloc qui contient des enfants à `visibility: visible`, utilise `display: none`
  (un enfant visible reste visible sous un parent `visibility: hidden`).
- Chemins relatifs (`assets/...`, `fonts/...`) : la page est rendue en `file://`.

Visuels tirés de captures : découpe avec PIL. Vérifie chaque découpe en image avant de l'utiliser :
une bulle ou une icône peut cacher une partie d'une photo de profil ; prends alors un autre
portrait (une miniature) et dis-le dans le rapport.

## 5. Vérifier, rendre, sonoriser

1. **Images fixes** à chaque ligne du plan :
   `node .claude/skills/style-apple-deno/scripts/render.mjs index.html check.png --stills 0.5,1.4,2.3,...`
   (lancé depuis `demos/<projet>/`, chemin du script à adapter) puis regarde la planche.
   Cherche : texte coupé au bord de l'écran, élément affiché trop tôt, curseur hors de sa cible,
   cadrage vide. Corrige et recommence.
2. **Rendu final** : `node <skill>/scripts/render.mjs index.html video.mp4 60 4 4` (60 i/s, flou de
   mouvement sur 4 sous-images, 4 processus ; ~5 min pour 20 s). Lance-le en arrière-plan.
   Il produit `video_silent.mp4`.
3. **Son : le pack de Deno d'abord** (`assets/sons-pack-premium/`, lire `catalogue.md` : meilleurs
   sons par usage, doublons, sons presque muets au téléphone). Si les `.ogg` manquent, les recréer
   avec `outils/extraire_pack.py <vidéo du pack>` (non publiés : dépôt public, licence inconnue).
   - Mesure l'image avant de poser un son : différence image par image du rendu muet
     (`ffmpeg … -vf scale=192:108,format=gray -f rawvideo`, moyenne des écarts entre images) et
     planche des passages clés. Lis aussi les horaires dans `index.html` (appuis de clic, frappes,
     apparitions en cascade). Dans la formation, le passage au noir annoncé à 3,50 s balaie l'écran
     à 3,57–3,72 s.
   - Écris une feuille comme `demos/formation-morph/sons-pack.json`. Clics, pops et dings : caler
     l'attaque. Souffles et montées : caler le pic sur le milieu du mouvement. Clic : appui et
     relâchement séparés. Clavier : une frappe par lettre affichée. Instant différent en 16:9 et
     9:16 : `{"16x9": …, "9x16": …}`.
   - `python3 <skill>/scripts/sons_pack.py feuille.json --format 16x9 --out <dossier>` règle chaque
     son par **rapport à la musique au même instant** (clic +3 dB, pop +1, souffle −2…+2, ding +4,
     succès +6, choc +8). Passe-haut 90–180 Hz sur les souffles graves. La musique baisse de 2–3 dB
     sous les dings et le choc.
   - `python3 <skill>/scripts/master_audio.py <dossier>/mix.wav video_silent.mp4 video.mp4` : −16 LUFS
     et crête vraie < −4 dBFS, mesurées sur le MP4 encodé, avec contrôle en mono.
   - À défaut de son adapté dans le pack, prends le skill `sound-effects` (`cues.json` +
     `swaps.json`). Musique : coupée pour que son groove démarre à la transition-signature.
     Musique Mixkit : jamais committée (`.gitignore`), vérifier la page de licence.
4. **Contrôle** : `ffprobe` (20 s, 1080×1920, 60 i/s, piste audio), puis une planche de 12 images
   extraites du MP4 final.

## 6. Livrer

- Envoie le MP4 avec `SendUserFile`, committe et pousse le projet (`demos/<nom>/`, sans la musique).
- Rapport court en français : déroulé seconde par seconde, ce qui est réel et ce qui est un
  exemple inventé, ce qui a été remplacé (photo, bannière), licence musique, les 5 minutages à
  écouter au casque, et 2–3 pistes de changement.
- Si Deno valide un nouveau détail (couleur, transition, mot), ajoute-le dans
  `references/apple-style/NOTES.md` (section « Ajouts validés ») pour la prochaine fois.
