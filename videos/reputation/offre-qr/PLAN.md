# Offre « QR code d'avis Google » · Vokio Réputation (28/12/2026)

Une OFFRE, pas une démonstration : en 2 secondes on comprend ce qu'on reçoit (une affiche de comptoir avec un QR code
d'avis Google) et que c'est gratuit. 9:16, 1080 × 1920, 30 i/s, 15,9 s, sans voix. Univers « Vitrine de nuit » :
le comptoir de l'Institut Camélia, la suspension en laiton de la boutique comme seule source de lumière.

## L'offre (vérifiée sur /opt/vokio-site-repo/avis/qr-code/index.html)
Outil gratuit vokio.fr/avis/qr-code/ : on colle le lien d'avis de sa fiche Google, on repart avec un QR code et une
affiche de comptoir prête à imprimer. « Sans inscription, et le QR code n'expire jamais. »

## L'affiche
Le VRAI rendu de l'outil (`outils/affiche.py`) : la page du site servie en local, le nom « Institut Camélia » saisi dans
son champ, la phrase par défaut « Votre avis compte beaucoup pour nous. ». L'outil refuse tout lien qui n'est pas un
lien Google : le QR code est fabriqué par SA fonction (QRCode.toString, mêmes réglages : marge 0, correction M, #262019
sur blanc) avec https://vokio.fr/avis/qr-code/ (celui qui scanne la pub arrive sur l'outil). Aucune requête hors
127.0.0.1 (beacons bloqués).

## Le film (un seul, deux fins)
| Instant | Plan | Texte |
|---|---|---|
| 0,00-2,05 | l'affiche sur son chevalet, la suspension allumée, lente poussée dès l'image 0 | « Votre QR code / d'avis Google. / Gratuit. » |
| 2,15-2,90 | l'iPhone monte : l'appareil photo d'iOS cadre déjà l'affiche (jamais d'écran vide) | |
| 3,25 | le QR code est reconnu : cadre jaune, puis la pastille jaune du lien | |
| 4,10-4,40 | le doigt touche la pastille, la page d'avis s'ouvre (celle de iphone_avis.py, « Claire Morel ») | |
| 5,15-6,03 | les 5 étoiles se remplissent, Publier s'active ; l'iPhone redescend à 6,65 | |
| 7,20-9,35 | | « Sans inscription. » |
| 9,40-11,75 | | « Il n'expire jamais. » |
| fin commentaire 11,75-15,9 | la caméra recule (échelle uniforme) ; champ de commentaire neutre ; « QR » tapé (12,70 / 12,92), envoi 13,15 | « Commentez QR, / on vous l'envoie. » (13,35) |
| fin publicité 11,75-15,9 | plongée vers la suspension, montée au blanc sur 9 images (11,80-12,10), carte ivoire | Vokio · Réputation · « Créez le vôtre, gratuitement. » · vokio.fr/avis/qr-code (12,25-12,61) |

## Règles tenues
Vouvoiement ; aucun « — » ; aucun prix ; aucune promesse de résultat ; rien en échange d'un avis ; trois éléments au
plus à la fois ; textes dans x 154-930, y 270-1248 ; un seul calque de monde déplacé par une échelle uniforme (rien ne se
déforme) ; « Établissement fictif » en bas (effacée sous l'iPhone et pendant la plongée de la fin publicité).

## Refaire
```
python3 -m http.server 8765 --bind 127.0.0.1 --directory /opt/vokio-site-repo &
/root/.pwtest/bin/python outils/affiche.py && cp assets/affiche.png source/assets/
python3 outils/construire.py                 # film-commentaire/ et film-publicite/, minutage.json
python3 outils/son.py commentaire ; python3 outils/son.py publicite
cd /opt/vokio-ads && flock /tmp/hf-rendu.lock systemd-run --scope -q -p MemoryMax=2G -p CPUQuota=200% -- bin/hf render videos/reputation/offre-qr/film-<fin> --fps 30 -o /dev/shm/qr-<fin>-muet.mp4
python3 outils/son.py <fin> --livrer /dev/shm/qr-<fin>-muet.mp4 /root/vokio-uploads/videos/reputation/offre-qr/offre-qr-<fin>.mp4
/root/.pwtest/bin/python outils/controles.py <fin> <mp4> <python avec opencv>   # QR lu, texte/décor, mention, durées
/root/.pwtest/bin/python outils/image_post.py /root/vokio-uploads/videos/reputation/offre-qr/offre-qr-affiche-1080x1350.png
```
Lecteur de QR : OpenCV (opencv-python-headless) dans un environnement Python isolé, gratuit, local.
