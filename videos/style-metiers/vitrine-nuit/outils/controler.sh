#!/bin/bash
# Contrôles d'un film déjà rendu et livré (mesures, transitions, planche, zones, CONTROLE.md).
#   bash /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/controler.sh <metier>
set -e
M=$1; ICI=/opt/vokio-ads/videos/style-metiers/vitrine-nuit; OUT=/root/vokio-uploads/videos/style-metiers/vitrine-nuit; F=$OUT/$M.mp4
cd $ICI
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/mesure.py $M $F
rm -f films/$M/images/transitions*.png
systemd-run --scope -q -p MemoryMax=2G -- python3 outils/transitions.py $F films/$M/images/transitions.png $M > /dev/null
T=$(python3 -c "
import json;s=open('films/$M/minutage.js').read();M=json.loads(s[s.index('/*JSON*/')+8:s.index('/*FIN*/')])
print(' '.join(str(round(x,2)) for x in [0.3,M['voisine']['devinez']+0.6,M['interieur']['vie']-0.3,M['interieur']['vie']+0.7,M['comptoir']['note']+0.8,M['tel']['toucher']-0.2,M['resultat']['sortie']-0.3,M['duree']-0.3]))")
P=/dev/shm/vn-pl-$M; rm -rf $P; mkdir -p $P; i=0
for t in $T; do ffmpeg -loglevel error -ss $t -i $F -frames:v 1 -vf scale=540:960 $P/$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -loglevel error -y -pattern_type glob -i "$P/*.png" -vf tile=4x2:padding=12:color=0x0A0B14 -frames:v 1 $OUT/$M-planche.png
systemd-run --scope -q -p MemoryMax=2G -- python3 /opt/vokio-ads/videos/reputation/outils/planche_zones.py films/$M/images/zones.png $F $(echo $T | tr ' ' ',')
FL=$(systemd-run --scope -q -p MemoryMax=2G -- python3 /opt/vokio-ads/videos/reputation/outils/flashs.py $F | sed 's/.*flashs : //')
SO=$(ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' ')
MD=$(md5sum $F | cut -c1-32)
python3 outils/controle.py $M "$FL" "$SO" "$MD"
echo CONTROLE-FINI-$M
