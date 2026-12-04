# Son de la vidéo formation : bruitages du pack de Deno

Remplace la passe `sound_pass` du 4 déc. (sons Kenney/Freesound). La musique ne change pas : « Pop Track 06 »
(Mixkit #732), coupée pour que son drop tombe à 3,5 s, 10 dB sous les bruitages réglés.

Recette : `demos/formation-morph/sons-pack.json`. Pour refaire le son :
```bash
S=.claude/skills/style-apple-deno/scripts
python3 $S/sons_pack.py demos/formation-morph/sons-pack.json --format 16x9 --out /tmp/son169
python3 $S/master_audio.py /tmp/son169/mix.wav demos/formation-morph/formation-169_silent.mp4 demos/formation-morph/formation-jumeau-ia-16x9.mp4
python3 $S/sons_pack.py demos/formation-morph/sons-pack.json --format 9x16 --out /tmp/son916
python3 $S/master_audio.py /tmp/son916/mix.wav demos/formation-morph/formation_silent.mp4 demos/formation-morph/formation-jumeau-ia-9x16.mp4
```

## Mesures (Claude n'entend pas : tout est mesuré)
- 16:9 et 9:16 : −16,4 LUFS intégré, crête vraie −4,9 dBFS (mesurées sur le MP4 AAC), identique en mono.
- Limiteur : gain +3,7 dB ; plus de 2 dB de réduction pendant ~2 % du temps seulement (pics brefs).
- Calage : chaque instant vient de la page (`PRESSES`, frappes `KT`, apparitions) ou du mouvement mesuré
  image par image sur les rendus muets. La seule différence entre formats : le disque noir (3,64 s en 16:9,
  3,70 s en 9:16).
- Rapport visé = niveau du son contre la musique au même instant (pondération K).

## Repères
| Instant | Ce que fait l'image | Son du pack | Calé sur | Rapport visé | Réglages |
|---|---|---|---|---|---|
| 0,6 s | logo se matérialise | 042 ASCENDING MAGIC SPARKLE | attaque | +2 dB |  |
| 0,64 s | éclats → logo | 031 FAST TRANSITION WHOOSH | pic | +0 dB |  |
| 2,1 s | logo → pilule | 083 SOFT AIR SWISH | pic | -2 dB | passe-haut 180 Hz |
| 3,365 s | clic 3.35 | 074 MOUSE CLICK | attaque | +3 dB | extrait 0–0,085 s |
| 3,64 (9:16 : 3,7) s | passage au sombre | 029 DEEP CINEMATIC WHOOSH | pic | +2 dB | passe-haut 90 Hz |
| 3,87 s | lignes du menu (5 notes) | 038 ASCENDING UI CHIME | attaque | -2 dB |  |
| 4,52 s | survol ligne 2 | 072 DOUBLE UI CLICK | attaque | -4 dB | extrait 0–0,25 s |
| 5,265 s | clic 5.25 | 074 MOUSE CLICK | attaque | +3 dB | extrait 0–0,085 s |
| 5,6 s | menu → fiche produit | 010 FAST TRANSITION SWOOSH | pic | -2 dB | passe-haut 150 Hz, extrait 0–1 s |
| 6,8 s | bouton Acheter | 058 CHAT MESSAGE POP | attaque | +1 dB |  |
| 8,565 s | clic 8.55 | 074 MOUSE CLICK | attaque | +3 dB | extrait 0–0,085 s |
| 8,9 s | carte → barre bleue | 001 QUICK WHIP SNAP | pic | +0 dB | passe-haut 150 Hz |
| 9,37 s | barre → Finaliser | 052 DIGITAL LIQUID BLOOP | pic | -1 dB | passe-haut 150 Hz |
| 9,735 s | clic 9.72 | 074 MOUSE CLICK | attaque | +3 dB | extrait 0–0,085 s |
| 11,315 s | clic 11.3 | 074 MOUSE CLICK | attaque | +3 dB | extrait 0–0,085 s |
| 11,55 s | → Accès en cours | 083 SOFT AIR SWISH | pic | -2 dB | passe-haut 180 Hz |
| 12,79 s | coche paiement | 036 SOFT UI NOTIFICATION | attaque | +4 dB | musique −2 dB |
| 13,19 s | coche accès (+3 demi-tons) | 036 SOFT UI NOTIFICATION | attaque | +4 dB | +3 demi-tons, musique −2 dB |
| 13,62 s | Accès débloqué | 037 SUCCESS ARPEGGIO CHIME | attaque | +6 dB | musique −3 dB |
| 14,02 s | badge portrait | 061 CRISP BUBBLE POP | attaque | +1 dB |  |
| 15,43 s | retour au clair | 031 FAST TRANSITION WHOOSH | pic | +1 dB |  |
| 17,5 s | montée vers la pilule | 020 SCI-FI RISING WHOOSH | pic | +2 dB |  |
| 17,536 s | pilule du lien (choc) | 011 DRAMATIC REVEAL STING | attaque | +8 dB | musique −3 dB |
| 17,62 s | lien qui scintille | 049 MAGICAL SPARKLE CHIME | attaque | -2 dB |  |
| 9,95–11,27 s | saisie de « ton.email@gmail.com » | 041 FAST KEYBOARD TYPING | une frappe par lettre (19), horaires `KT` de la page | −2 dB ±1,5 | 7 frappes différentes en boucle |
| clics | appui et relâchement des 5 clics | 074 MOUSE CLICK | appui sur `PRESSES[i][0]`, relâché sur `PRESSES[i][1]` | +3 / −3 dB | extraits 0–0,085 s et 0,085–0,19 s |

## À écouter au casque (5 moments)
- 0,6 s : scintillement + souffle sur la naissance du logo (le début est-il trop chargé ?)
- 3,35–3,9 s : clic, drop de la musique, passage au noir, 5 notes du menu (moment le plus dense)
- 9,95–11,3 s : une frappe par lettre de l'e-mail (réaliste ? assez fort ?)
- 12,8–13,9 s : deux dings qui montent puis l'arpège « Accès débloqué » (trop « magique » ?)
- 17,5 s : montée + choc + scintillement sur la pilule du lien (assez fort, pas trop ?)

Licence des bruitages : pack « 100+ Premium SFX — Part 1 » fourni par Deno, licence non vérifiée : à
confirmer avant publication.
