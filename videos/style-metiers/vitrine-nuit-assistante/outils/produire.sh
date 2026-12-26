#!/bin/bash
# Produit un film « Vitrine de nuit · assistante » de bout en bout : minutage, son, rendu BRIDÉ (flock + 2 Go),
# livraison, puis contrôles (flashs, sonie, durées lisibles, vitesses mesurées sur les images, vue iPhone, zones).
#   bash /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/produire.sh [garage|institut|coiffure] [--sans-rendu]
# Le garage garde ses chemins (film/, son/, images/) ; les déclinaisons ont film-<métier>/, son-<métier>/, images-<métier>/.
set -e
M=${1:-garage}; [ "$M" = "--sans-rendu" ] && { M=garage; SANS=--sans-rendu; } || SANS=$2
export VNA_METIER=$M
ICI=/opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante; OUT=/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante
if [ "$M" = garage ]; then FILM=film; IMG=images; else FILM=film-$M; IMG=images-$M; fi
F=$OUT/$M.mp4; MUET=/dev/shm/vna-$M-muet.mp4
mkdir -p $OUT $ICI/$IMG
cd $ICI
# polices et GSAP : copies de ../vitrine-nuit/assets (non versionnées ici)
mkdir -p $FILM/assets
[ -d $FILM/assets/fonts ] || cp -r ../vitrine-nuit/assets/fonts $FILM/assets/
[ -f $FILM/assets/gsap.min.js ] || cp ../vitrine-nuit/assets/gsap.min.js $FILM/assets/
[ "$M" = garage ] || /root/.pwtest/bin/python outils/agenda_banc.py | tail -1
python3 outils/minutage.py
systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=100% -E VNA_METIER=$M -- python3 outils/son.py | tail -1
if [ "$SANS" != "--sans-rendu" ]; then
  free -m | sed -n 2p
  cd /opt/vokio-ads && flock /tmp/hf-rendu.lock systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- bin/hf render videos/style-metiers/vitrine-nuit-assistante/$FILM --fps 30 -o $MUET > /dev/shm/vna-rendu-$M.log 2>&1
  cd $ICI
fi
python3 outils/son.py --livrer $MUET $F
systemd-run --scope -q -p MemoryMax=2G -- python3 /opt/vokio-ads/videos/reputation/outils/flashs.py $F | tee $IMG/flashs.txt
ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' ' | tee $IMG/sonie.txt; echo
systemd-run --scope -q -p MemoryMax=2G -E VNA_METIER=$M -- python3 outils/mesure.py $F
systemd-run --scope -q -p MemoryMax=2G -E VNA_METIER=$M -- python3 outils/vitesse_mp4.py $F --json $IMG/vitesses-mp4.json
systemd-run --scope -q -p MemoryMax=2G -E VNA_METIER=$M -- python3 outils/planches.py $F
md5sum $F | cut -c1-32 | tee $IMG/md5.txt
echo FINI-$M
