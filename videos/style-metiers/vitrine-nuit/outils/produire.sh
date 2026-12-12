#!/bin/bash
# Produit le film d'un métier, de bout en bout (rendu bridé, contrôles, son, livraison, planches, mesures).
#   bash /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/produire.sh <metier>
set -e
M=$1; ICI=/opt/vokio-ads/videos/style-metiers/vitrine-nuit; OUT=/root/vokio-uploads/videos/style-metiers/vitrine-nuit
mkdir -p $OUT $ICI/films/$M/images
cd $ICI && python3 outils/fabriquer.py $M
systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=100% -- python3 outils/son.py $M | tail -1
free -m | sed -n 2p
cd /opt/vokio-ads && flock /tmp/hf-rendu.lock systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- bin/hf render videos/style-metiers/vitrine-nuit/films/$M --fps 30 -o /dev/shm/vn-$M-muet.mp4 > /dev/shm/vn-rendu-$M.log 2>&1
cd $ICI
systemd-run --scope -q -p MemoryMax=2G -- python3 /opt/vokio-ads/videos/reputation/outils/flashs.py /dev/shm/vn-$M-muet.mp4
python3 outils/son.py $M --livrer /dev/shm/vn-$M-muet.mp4 $OUT/$M.mp4
F=$OUT/$M.mp4
ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/mesure.py $M $F
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/transitions.py $F films/$M/images/transitions.png $M > /dev/null
T=$(python3 -c "
import json;s=open('films/$M/minutage.js').read();M=json.loads(s[s.index('/*JSON*/')+8:s.index('/*FIN*/')])
print(' '.join(str(round(x,2)) for x in [0.3,M['voisine']['devinez']+0.45,M['interieur']['legende']+1.2,M['comptoir']['note']+0.5,M['sortie']['legende']+0.6,M['tel']['bulle']+1.2,M['resultat']['sortie']-0.3,M['duree']-0.3]))")
P=/dev/shm/vn-pl-$M; rm -rf $P; mkdir -p $P; i=0
for t in $T; do ffmpeg -loglevel error -ss $t -i $F -frames:v 1 -vf scale=540:960 $P/$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -loglevel error -y -pattern_type glob -i "$P/*.png" -vf tile=4x2:padding=12:color=0x0A0B14 -frames:v 1 $OUT/$M-planche.png
systemd-run --scope -q -p MemoryMax=2G -- python3 /opt/vokio-ads/videos/reputation/outils/planche_zones.py films/$M/images/zones.png $F $(echo $T | tr ' ' ',')
md5sum $F
echo FINI-$M
