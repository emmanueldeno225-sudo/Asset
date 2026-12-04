# Skills ajoutés et audités

Pack installé le 2026-12-04 à la demande de Deno. Chaque dépôt a été cloné à part, lu (SKILL.md,
scripts, manifestes de plugin, script d'installation) et cherché pour : appels réseau, commandes
système, suppressions de fichiers, lecture de secrets, télémétrie, hooks automatiques, consignes du
type « contourne les permissions ». Rien de malveillant trouvé.

| Skill(s) | Source | Version auditée | Licence | Ce qui a été vérifié / à savoir |
|---|---|---|---|---|
| `claude-real-video` | HUANGCHIHHUNGLeo/claude-real-video | ef0ee16eaa0c (2026-12-04) | MIT | Réseau : téléchargement des vidéos demandées (yt-dlp) et des modèles. Suppressions limitées à son dossier de sortie. Pas de télémétrie. Index local `~/.crv` (désactivable : `CRV_NO_MEMORY=1`). CLI `crv` à installer : `pip install "claude-real-video[fast]"`. |
| `cook` | Leonxlnx/cook | b23cac6fd943 (2026-10-31) | MIT | Instructions + un script ffmpeg (côte à côte). Conçu pour des boucles très longues : fixer un budget de temps. |
| `business-motion-film` | echris6/motion-video-kit | e4b1c0004080 (2026-10-14) | MIT | Scripts ffmpeg/numpy locaux, aucun réseau. |
| `threejs-*` (28 skills) | scottstts/Threejs-Awesome-Graphics-Agent-Skills | 3bd9528cd38c (2026-11-27) | MIT | Aucun appel réseau, aucune commande système. 83 Mo d'images et textures de référence. WebGL2 et WebGPU testés ici (SwiftShader, rendu logiciel). |
| `lemo-opuscar` | lemomo-ai/lemo-opuscar (skill seul, 10 Ko) | 439b98af08b0 (2026-11-26) | MIT (code) + CC BY-NC 4.0 (docs) | Pas de hook ni de serveur MCP. `setup.sh` clone la bibliothèque dans `~/lemo-opuscar` et **se met à jour à chaque lancement**. Films produits : usage commercial autorisé. Demande ffmpeg 7+ (voir son SKILL.md). |
| `ecoute-audio` | écrit pour Deno | — | — | librosa + faster-whisper, tout en local. |

Non retenus : `digituvacom/claude-listen-audio` (1 étoile, créé le 2026-11-16, trop récent pour lui
confier le dépôt) ; packs qui doublonnent l'existant ; OpenMontage noté « CAUTION » par
awesome-claude-video-skills (il n'a été installé que dans un conteneur temporaire).
