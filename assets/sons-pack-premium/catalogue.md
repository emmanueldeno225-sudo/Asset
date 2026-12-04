# Pack de bruitages de Deno : « 100+ Premium SFX — Part 1 »

96 sons découpés dans la vidéo du pack envoyée par Deno (145 s, un titre à l'écran par son). Chaque son
est un fichier `NNN-nom.ogg` (48 kHz stéréo, crête à −1 dBFS). Les mesures de chaque son sont dans
`catalogue.json`.

**Licence : inconnue.** Le dépôt GitHub est public, donc les fichiers `.ogg` n'y sont **pas** publiés. Il
contient seulement ce catalogue et les outils pour les recréer à l'identique. Avant de publier une vidéo,
Deno confirme qu'il a le droit d'utiliser ce pack dans ses vidéos.

```bash
# recréer les 96 sons (quelques secondes ; vérifié : mêmes fichiers, écart 0)
python3 -I assets/sons-pack-premium/outils/extraire_pack.py "<vidéo du pack>.mp4"
# pour une « Part 2 » : repérer les titres, lire les noms, découper, vérifier les planches
python3 -I assets/sons-pack-premium/outils/decouper_pack.py titres  <vidéo> <dossier de travail>
python3 -I assets/sons-pack-premium/outils/decouper_pack.py decoupe <vidéo> <dossier de travail> --noms noms.txt
```

## Les meilleurs pour le style Apple (utilisés dans la vidéo formation)

| Pour… | Son | Comment le caler |
|---|---|---|
| un clic de souris | **074** MOUSE CLICK | appui (0–0,085 s) sur l'enfoncement, relâché (0,085–0,19 s) sur la remontée |
| un survol, un petit tic | **072** DOUBLE UI CLICK | seulement le 1er tic (0–0,25 s), très bas |
| une liste qui apparaît en cascade | **038** ASCENDING UI CHIME | 5 notes montantes à 0,05–0,07 s d'écart : une note par ligne |
| un bouton, une pilule, un badge qui apparaît | **058** CHAT MESSAGE POP, **061** CRISP BUBBLE POP | attaque sur la 1re image de l'objet |
| une saisie au clavier | **041** FAST KEYBOARD TYPING | une frappe par lettre affichée (7 frappes à 0,021 / 0,133 / 0,256 / 0,381 / 0,504 / 0,629 / 0,76 s) |
| un morph de carte | **083** SOFT AIR SWISH, **010** FAST TRANSITION SWOOSH | pic au milieu du mouvement, passe-haut 150–180 Hz |
| un écrasement, un geste sec | **001** QUICK WHIP SNAP | pic sur l'instant où la forme change |
| un morph « liquide » | **052** DIGITAL LIQUID BLOOP | pic sur le pic de mouvement |
| une ouverture, un flash plein écran | **031** FAST TRANSITION WHOOSH | souffle inversé : il monte et son pic (0,67 s) tombe sur le flash |
| un passage au noir, une grosse transition | **029** DEEP CINEMATIC WHOOSH | pic sur le balayage, passe-haut 90 Hz |
| une validation (coche) | **036** SOFT UI NOTIFICATION | 2e étape : le même son +3 demi-tons, on entend la progression |
| un grand succès | **037** SUCCESS ARPEGGIO CHIME | l'arpège monte pendant que la coche se dessine |
| un logo qui naît, un lien qui brille | **042** ASCENDING MAGIC SPARKLE, **049** MAGICAL SPARKLE CHIME | attaque sur l'apparition |
| une montée avant la fin | **020** SCI-FI RISING WHOOSH | pic (1,51 s) juste avant la révélation |
| la révélation finale | **011** DRAMATIC REVEAL STING | attaque sur le temps fort de la musique |

## À savoir (mesuré, pas écouté)

- **4 sons sont en double sous deux noms** (corrélation ≥ 0,98) : 001 = 022, 024 = 065, 029 = 032,
  030 = 031. Ne pas les utiliser deux fois dans la même vidéo en croyant varier.
- **Plusieurs souffles et impacts sont presque tout en basses** : 000, 005, 013, 015, 017, 018, 028, 029/032 et 083
  perdent 10 à 24 dB au téléphone (colonne « Téléphone »). Sur TikTok, ils disparaissent presque. Il faut un
  passe-haut (le niveau se règle ensuite sur ce qui reste) ou un autre son.
- Certains sons ont **plusieurs parties** (ex. 054 : deux bloops ; 073 : un claquement puis 6 claquements secs). Pour
  n'en garder qu'une, prendre un `extrait`.
- Dans la vidéo du pack, chaque son démarre 0,19 à 0,74 s après son titre. Il est coupé net à l'apparition du
  titre suivant (« coupé net dans le pack » : la fin est un fondu de 25 ms).
- « Style Apple » : `oui` = discret, propre ; `avec parcimonie` = gros cinéma ou bruitage réel, à garder pour un
  seul grand moment ; `non` = cartoon ou gag (klaxon, boing, buzzer, criquets).

## Règles de calage

1. **Mesurer l'image avant de poser un son.** Fais une planche image par image du passage, ou calcule la
   différence entre deux images à 60 i/s. Les instants « du script » mentent souvent : dans la formation,
   le passage au noir est annoncé à 3,50 s mais le disque noir balaie l'écran à 3,57–3,72 s (16:9) et à
   3,63–3,77 s (9:16).
2. **Attaque ou pic.** Clics, pops, dings et chocs : le début audible du son tombe sur l'image. Souffles et
   montées : c'est le moment le plus fort du son qui tombe au milieu du mouvement (ou sur la coupe).
3. **Régler chaque son contre la musique, pas avec un gain fixe.** On mesure le rapport son/musique au même
   instant, avec la pondération K, sur une fenêtre adaptée au type de son. Cibles qui marchent : clic +3 dB,
   pop +1, souffle −2 à +2, ding +4, grand succès +6, choc final +8, détail discret −4. La musique baisse
   de 2–3 dB sous les dings et le choc.
4. Outil : `.claude/skills/style-apple-deno/scripts/sons_pack.py` lit une feuille comme
   `demos/formation-morph/sons-pack.json`. Ensuite, `master_audio.py` vise −16 LUFS avec une crête vraie
   sous −4 dBFS, mesurées sur le MP4 encodé.

## Les 96 sons

### Impacts et chocs (13)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 000 | CINEMATIC SUB BOOM | 1,51 s | 0,38 s | avec parcimonie | presque muet (−15 dB) |  |
| 003 | HEAVY IMPACT SLAM | 1,38 s | 0,29 s | avec parcimonie | faible |  |
| 004 | GLASS SHATTER DEBRIS | 1,60 s | 0,20 s | avec parcimonie | faible |  |
| 005 | DEEP BASS DROP | 1,12 s | 0,03 s | avec parcimonie | presque muet (−21 dB) |  |
| 008 | HEAVY CINEMATIC BOOM | 0,73 s | 0,04 s | avec parcimonie | ok |  |
| 011 | DRAMATIC REVEAL STING | 1,05 s | 0,17 s | avec parcimonie | ok | **formation : pilule du lien (choc)** |
| 015 | SUB BASS DROP | 2,33 s | 0,97 s | avec parcimonie | presque muet (−11 dB) | 2 parties (à 0,00 / 1,45 s) |
| 016 | HEAVY PUNCH IMPACT | 1,12 s | 0,24 s | avec parcimonie | ok |  |
| 017 | DEEP BASS BOOM | 1,51 s | 0,22 s | avec parcimonie | presque muet (−24 dB) |  |
| 023 | GLASS SHATTER CRASH | 0,90 s | 0,04 s | avec parcimonie | ok |  |
| 025 | COMIC PUNCH HIT | 1,66 s | 0,23 s | non | ok | 2 parties (à 0,00 / 1,30 s) |
| 026 | PUNCHY SLAP SMACK | 0,33 s | 0,07 s | avec parcimonie | ok |  |
| 028 | CINEMATIC BASS BOOM | 0,93 s | 0,17 s | avec parcimonie | presque muet (−11 dB) |  |

### Souffles (whoosh) (11)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 001 | QUICK WHIP SNAP | 0,73 s | 0,05 s | oui | faible | même son que 022 ; **formation : carte → barre bleue** |
| 002 | WHOOSH CINEMATIC HIT | 2,08 s | 0,14 s | avec parcimonie | faible |  |
| 010 | FAST TRANSITION SWOOSH | 1,87 s | 0,23 s | oui | faible | **formation : menu → fiche produit** |
| 013 | CINEMATIC BASS WHOOSH | 1,31 s | 1,15 s | oui | presque muet (−10 dB) |  |
| 018 | HEAVY WIND WHOOSH | 1,49 s | 0,42 s | avec parcimonie | presque muet (−12 dB) |  |
| 021 | SWORD SLASH WHOOSH | 0,94 s | 0,19 s | avec parcimonie | ok |  |
| 029 | DEEP CINEMATIC WHOOSH | 1,08 s | 0,23 s | oui | presque muet (−10 dB) | même son que 032 ; **formation : passage au sombre** |
| 030 | SOFT AIR WHOOSH | 0,97 s | 0,67 s | oui | ok | même son que 031 |
| 031 | FAST TRANSITION WHOOSH | 1,00 s | 0,67 s | oui | ok | même son que 030 ; **formation : éclats → logo, retour au clair** |
| 032 | DEEP AIR WHOOSH | 0,98 s | 0,18 s | oui | presque muet (−10 dB) | même son que 029 |
| 083 | SOFT AIR SWISH | 1,10 s | 0,42 s | oui | presque muet (−11 dB) | **formation : logo → pilule, → Accès en cours** |

### Montées (2)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 020 | SCI-FI RISING WHOOSH | 1,75 s | 1,51 s | oui | ok | **formation : montée vers la pilule** |
| 057 | CAMERA FLASH CHARGE | 1,64 s | 0,41 s | avec parcimonie | ok |  |

### Dings, carillons, scintillements (16)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 009 | CASH REGISTER CHA CHING | 1,09 s | 0,67 s | avec parcimonie | ok |  |
| 014 | CRISP BELL DING | 0,39 s | 0,02 s | oui | ok |  |
| 034 | NOTIFICATION CHIME | 0,78 s | 0,01 s | oui | ok |  |
| 035 | BRIGHT BELL DING | 0,94 s | 0,05 s | oui | ok |  |
| 036 | SOFT UI NOTIFICATION | 0,31 s | 0,02 s | oui | ok | **formation : coche paiement, coche accès (+3 demi-tons)** |
| 037 | SUCCESS ARPEGGIO CHIME | 1,12 s | 0,39 s | oui | ok | **formation : Accès débloqué** |
| 038 | ASCENDING UI CHIME | 0,35 s | 0,02 s | oui | ok | **formation : lignes du menu (5 notes)** |
| 039 | SUCCESS CHIME DING | 0,62 s | 0,07 s | oui | ok |  |
| 040 | SOFT SYNTH CHIME | 1,02 s | 0,55 s | oui | ok |  |
| 042 | ASCENDING MAGIC SPARKLE | 1,86 s | 0,12 s | oui | ok | **formation : logo se matérialise** |
| 043 | SERVICE BELL PING | 1,19 s | 0,09 s | oui | ok |  |
| 044 | NOTIFICATION BELL DING | 0,85 s | 0,02 s | oui | ok |  |
| 045 | TWO-TONE MAGIC DING | 0,77 s | 0,02 s | oui | ok |  |
| 046 | FAIRY DUST SPARKLE | 1,19 s | 0,09 s | oui | ok |  |
| 048 | MAGIC SPARKLE CHIME | 0,84 s | 0,10 s | oui | ok |  |
| 049 | MAGICAL SPARKLE CHIME | 0,86 s | 0,17 s | oui | ok | **formation : lien qui scintille** |

### Pops et bulles (19)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 024 | WATER DROPLET PLOP | 0,32 s | 0,07 s | oui | ok | même son que 065 ; proche de 051 |
| 027 | WATER DROP BLOOP | 0,15 s | 0,05 s | oui | ok |  |
| 033 | WATER DROP POP | 0,16 s | 0,07 s | oui | ok |  |
| 051 | BRIGHT WATER PLOP | 0,33 s | 0,07 s | oui | ok | proche de 024, 065 |
| 052 | DIGITAL LIQUID BLOOP | 1,10 s | 0,14 s | oui | faible | **formation : barre → Finaliser** |
| 054 | DIGITAL UI BLOOP | 1,86 s | 1,64 s | oui | faible | 2 parties (à 0,00 / 1,50 s) |
| 056 | HOLLOW WATER POP | 0,12 s | 0,03 s | avec parcimonie | ok |  |
| 058 | CHAT MESSAGE POP | 0,59 s | 0,03 s | oui | ok | **formation : bouton Acheter** |
| 061 | CRISP BUBBLE POP | 0,29 s | 0,07 s | oui | ok | **formation : badge portrait** |
| 062 | BUBBLE POP | 0,39 s | 0,21 s | oui | ok | 2 parties (à 0,00 / 0,18 s) |
| 064 | BOUNCY CARTOON POP | 0,20 s | 0,02 s | non | ok |  |
| 065 | SINGLE BUBBLE POP | 0,32 s | 0,07 s | oui | ok | même son que 024 ; proche de 051 |
| 067 | BOUNCY LIQUID POP | 0,65 s | 0,40 s | avec parcimonie | ok |  |
| 069 | SOFT BUBBLE POP | 0,34 s | 0,06 s | oui | ok |  |
| 070 | QUICK CORK POP | 0,18 s | 0,05 s | avec parcimonie | ok |  |
| 076 | RAPID BUBBLE POPS | 0,74 s | 0,14 s | avec parcimonie | ok |  |
| 078 | LIQUID SPLASH GULP | 0,45 s | 0,13 s | avec parcimonie | ok | proche de 079 |
| 082 | CARTOON SPRING BOING | 0,72 s | 0,03 s | non | ok |  |
| 084 | CARTOON SQUEAK | 0,49 s | 0,08 s | non | ok |  |

### Clics et tics (12)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 053 | RAPID MECHANICAL CLICKS | 0,88 s | 0,76 s | avec parcimonie | ok |  |
| 055 | RAPID POP CLICKS | 0,64 s | 0,07 s | avec parcimonie | faible |  |
| 060 | CAMERA SHUTTER CLICK | 0,72 s | 0,23 s | oui | ok |  |
| 063 | FAST RATCHET CLICKS | 1,54 s | 0,55 s | avec parcimonie | ok |  |
| 066 | SNAPPY WOOD TAP | 0,25 s | 0,04 s | oui | ok |  |
| 071 | RAPID SCROLL CLICKS | 0,84 s | 0,32 s | oui | ok | 2 parties (à 0,00 / 0,68 s) |
| 072 | DOUBLE UI CLICK | 0,40 s | 0,02 s | oui | ok | 2 parties (à 0,00 / 0,31 s) ; **formation : survol ligne 2** |
| 073 | CRISP FINGER SNAP | 2,19 s | 0,13 s | avec parcimonie | ok | 3 parties (à 0,00 / 1,30 / 1,87 s) |
| 074 | MOUSE CLICK | 0,19 s | 0,05 s | oui | ok | **formation : clics** |
| 075 | DOUBLE MOUSE CLICK | 0,56 s | 0,28 s | oui | ok |  |
| 077 | SPINNING WHEEL CLICKS | 0,41 s | 0,25 s | avec parcimonie | ok |  |
| 091 | SCISSORS SNIP | 0,45 s | 0,04 s | avec parcimonie | ok |  |

### Clavier (4)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 041 | FAST KEYBOARD TYPING | 0,86 s | 0,65 s | oui | ok |  |
| 047 | RAPID KEYBOARD TYPING | 3,13 s | 2,06 s | avec parcimonie | ok | 2 parties (à 0,00 / 1,58 s) |
| 050 | MECHANICAL KEYBOARD TYPING | 0,76 s | 0,07 s | oui | faible |  |
| 068 | MECHANICAL TYPEWRITER BURST | 1,18 s | 0,59 s | avec parcimonie | faible |  |

### Numérique (5)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 007 | DIGITAL GLITCH BURST | 1,54 s | 0,77 s | avec parcimonie | ok | coupé net dans le pack |
| 019 | DIGITAL DATA GLITCH | 0,87 s | 0,33 s | avec parcimonie | faible |  |
| 022 | ELECTRIC ZAP CRACKLE | 0,73 s | 0,07 s | avec parcimonie | faible | même son que 001 |
| 085 | DIGITAL COUNTER BEEPS | 0,52 s | 0,48 s | avec parcimonie | ok |  |
| 089 | WRONG ANSWER BUZZER | 0,70 s | 0,23 s | non | ok |  |

### Bruitages réels (14)

| N° | Nom | Durée | Pic à | Style Apple | Téléphone | Remarques |
|---|---|---|---|---|---|---|
| 006 | SWORD METALLIC RING | 2,21 s | 0,14 s | avec parcimonie | ok | 2 parties (à 0,00 / 1,95 s) |
| 012 | BLADE UNSHEATHE | 1,08 s | 0,12 s | avec parcimonie | ok |  |
| 059 | FIZZING BUBBLE SCATTER | 0,59 s | 0,04 s | avec parcimonie | ok |  |
| 079 | WATER SPLASH POUR | 0,47 s | 0,15 s | avec parcimonie | ok | proche de 078 |
| 080 | CARTOON FOGHORN HONK | 0,66 s | 0,17 s | non | ok |  |
| 081 | PAPER TEAR RIP | 0,58 s | 0,15 s | avec parcimonie | ok |  |
| 086 | PAPER CRUMPLE | 1,78 s | 0,23 s | avec parcimonie | ok |  |
| 087 | STEAM RELEASE HISS | 1,80 s | 0,23 s | avec parcimonie | ok |  |
| 088 | AIR HISS SPRAY | 0,95 s | 0,07 s | avec parcimonie | ok |  |
| 090 | FAST ZIPPER PULL | 0,67 s | 0,22 s | avec parcimonie | ok |  |
| 092 | AWKWARD SILENCE CRICKETS | 2,23 s | 1,59 s | non | ok |  |
| 093 | PAPER RIP | 2,47 s | 2,31 s | avec parcimonie | ok | 3 parties (à 0,00 / 0,63 / 2,08 s) |
| 094 | SODA CAN OPEN | 1,00 s | 0,03 s | avec parcimonie | ok |  |
| 095 | PAPER CRUMPLE CRINKLE | 1,28 s | 0,50 s | avec parcimonie | ok |  |
