# Brief: film formation Jumeau IA, version 16:9

Target: refaire `demos/formation-morph` en 16:9 (1920×1080, 20 s, 60 i/s) pour qu'il tienne la comparaison
avec la référence : interface qui remplit le cadre, caméra plus proche, même fluidité. Stack : page HTML
`seekFrame(t)` + rendu Playwright/ffmpeg (skill style-apple-deno), même page que la version 9:16.
References: cook/refs/V01.mp4 (= references/morph-ui/reference-morph-ui.mp4) et R01–R09 (images extraites
aux états clés). Même qualité, contenu propre (la formation réelle de Deno), pas une copie.
Bar (UI mappée) : mise en page/cadrage 9, lumière (halo, profondeur) 9, couleur 9, typographie et
composants 9, lisibilité/densité 9, mouvement et transitions 9 — sur 10 ; la référence vaut environ 8,5.
Calibration offset: aucun pour l'instant (critiques auto-évaluées : pas de sous-agents sans demande
explicite de Deno ; l'avis de Deno fera foi).
Rules: contenu réel de la boutique Deno Service ; garder le minutage (la bande son calée sur le temps
est réutilisée telle quelle) ; ne pas modifier le rendu 9:16 ; liste anti-slop de cook (pas de dégradé
violet, pas d'onde qui sort du curseur, pas de tiret cadratin).
Time: cap 2 h. Started: 2026-12-04 07:25 UTC.
Usage: non lisible.
Hardware: conteneur cloud, 4 cœurs, pas de GPU (WebGL SwiftShader). Qualité finale hors ligne :
60 i/s, 4 sous-images de flou de mouvement.
Deliverable: images validées par Deno, puis formation-jumeau-ia-16x9.mp4 (20 s, 1920×1080, 60 i/s, son).
Permissions: téléchargement oui (licences gratuites), push sur la branche de session oui, publication non.
User's words: "Oui, refais la vidéo formation 16:9 avec cook"
