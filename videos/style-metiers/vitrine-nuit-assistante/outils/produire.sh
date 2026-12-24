#!/bin/bash
# Produit le film « Vitrine de nuit · assistante » (garage) de bout en bout : minutage, son, rendu BRIDÉ (flock + 2 Go),
# livraison, puis contrôles (flashs, sonie, durées lisibles, vitesses mesurées sur les images, vue iPhone, zones).
#   bash /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/produire.sh [--sans-rendu]
set -e
ICI=/opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante; OUT=/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante
F=$OUT/garage.mp4; MUET=/dev/shm/vna-garage-muet.mp4
mkdir -p $OUT $ICI/images
cd $ICI
# polices et GSAP : copies de ../vitrine-nuit/assets (non versionnées ici)
[ -d film/assets/fonts ] || cp -r ../vitrine-nuit/assets/fonts film/assets/
[ -f film/assets/gsap.min.js ] || cp ../vitrine-nuit/assets/gsap.min.js film/assets/
python3 outils/minutage.py
systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=100% -- python3 outils/son.py | tail -1
if [ "$1" != "--sans-rendu" ]; then
  free -m | sed -n 2p
  cd /opt/vokio-ads && flock /tmp/hf-rendu.lock systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- bin/hf render videos/style-metiers/vitrine-nuit-assistante/film --fps 30 -o $MUET > /dev/shm/vna-rendu.log 2>&1
  cd $ICI
fi
python3 outils/son.py --livrer $MUET $F
systemd-run --scope -q -p MemoryMax=2G -- python3 /opt/vokio-ads/videos/reputation/outils/flashs.py $F | tee images/flashs.txt
ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' ' | tee images/sonie.txt; echo
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/mesure.py $F
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/vitesse_mp4.py $F --json images/vitesses-mp4.json
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/planches.py $F
md5sum $F | cut -c1-32 | tee images/md5.txt
echo FINI
