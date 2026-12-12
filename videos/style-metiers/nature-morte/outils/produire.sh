#!/bin/bash
# Produit un film de la série (rendu bridé, son, livraison, contrôles) : outils/produire.sh <metier>
set -euo pipefail
M=$1
ICI=/opt/vokio-ads/videos/style-metiers/nature-morte
OUT=/root/vokio-uploads/videos/style-metiers/nature-morte
CTL=$OUT/controle-$M
mkdir -p "$OUT" "$CTL"
cd "$ICI"
python3 outils/serie.py "$M"
free -m | sed -n 2p
cd /opt/vokio-ads
flock /tmp/hf-rendu.lock systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- \
  bin/hf render "videos/style-metiers/nature-morte/films/$M" --fps 30 -o "/dev/shm/nm-$M-muet.mp4" 2>&1 | grep -E "video ·|rror" || true
cd "$ICI"
python3 /opt/vokio-ads/videos/reputation/outils/flashs.py "/dev/shm/nm-$M-muet.mp4" | tee "$CTL/flashs.txt"
systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- python3 outils/son_serie.py "$M"
python3 outils/son_serie.py "$M" --mesurer
cp "films/$M/son/gestes.txt" "$CTL/gestes.txt"
python3 outils/son_serie.py "$M" --livrer "/dev/shm/nm-$M-muet.mp4" "$OUT/$M.mp4"
ffmpeg -hide_banner -nostats -i "$OUT/$M.mp4" -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input Integrated|Input True Peak" | tee "$CTL/sonie.txt"
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/mesure_lisible.py "$M" "/dev/shm/nm-$M-muet.mp4" | tee "$CTL/lisible.md"
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/controles_film.py "$M" "$OUT/$M.mp4" "$CTL"
