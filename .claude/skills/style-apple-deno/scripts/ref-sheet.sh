#!/usr/bin/env bash
# Planches d'images d'une vidéo de référence, pour que Claude puisse l'étudier.
#   ref-sheet.sh <video> <dossier-de-sortie> [debut_s duree_s]
#   sans debut/duree : planche 1 image/s de toute la vidéo (max 36 cases)
#   avec debut/duree : planche 5 images/s du passage (max 25 cases)
set -euo pipefail
v="$1"; out="$2"; mkdir -p "$out"
if [ $# -ge 4 ]; then
  ffmpeg -v error -y -ss "$3" -t "$4" -i "$v" -vf "fps=5,scale=320:-1,tile=5x5:padding=3" -frames:v 1 "$out/planche-${3}s-$(( ${3%.*} + ${4%.*} ))s.jpg"
else
  ffmpeg -v error -y -i "$v" -vf "fps=1,scale=400:-1,tile=4x9:padding=4" -frames:v 1 "$out/planche-1ips.jpg"
fi
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$v"
ls -1 "$out"/planche-*.jpg
