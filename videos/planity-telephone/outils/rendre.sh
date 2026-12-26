#!/bin/bash
# rendu d'une ou plusieurs voix : outils/rendre.sh hugo lucien …  → /root/vokio-uploads/videos/reputation/tele/
cd "$(dirname "$0")/.." ; S=/root/vokio-uploads/videos/planity-telephone; mkdir -p "$S" /dev/shm/tel2
for v in "$@"; do
  TMPDIR=/dev/shm/tel2 flock /tmp/hf-rendu.lock systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- /opt/vokio-ads/bin/hf render projets/$v --fps 30 -o /dev/shm/tel2/$v.mp4 > /dev/shm/tel2/$v.log 2>&1 \
  && ffmpeg -v error -y -i /dev/shm/tel2/$v.mp4 -i projets/$v/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$S/et-le-telephone-$v.mp4" && echo "$v OK" || { echo "$v ECHEC"; tail -5 /dev/shm/tel2/$v.log; }
done
