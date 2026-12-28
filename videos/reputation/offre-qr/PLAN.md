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

## v2 (28/12/2026, après l'audit indépendant `AUDIT-v1.md`)
Deux films de 16,2 s (commentaire) et 16,8 s (publicité). Les 4,5 s figées de la v1 deviennent la CRÉATION DE L'AFFICHE,
avec le vrai aspect de l'outil (panneau `.qr-form`, champ « Votre établissement et sa ville », bouton « Trouver », ligne
de résultat `.qr-choix`, styles relevés sur la page servie en local et agrandis × 2,34) et l'état vide réel de l'affiche
(`assets/affiche-vide.png`, capturé par `outils/affiche.py`).

| Instant | Plan | Texte |
|---|---|---|
| 0,00-2,05 | l'affiche, poussée lente dès l'image 0 | « Votre QR code / d'avis Google. / Gratuit. » (112 px, « Gratuit. » orange #EFA424) |
| 2,25-4,40 | l'iPhone monte, viseur flou et sombre pendant la montée, mise au point à l'arrivée ; QR reconnu 3,30 ; pastille abaissée | « Votre client scanne. » (2,55-4,45) |
| 4,40-6,55 | la page d'avis s'ouvre DEPUIS la pastille (0,5 s) ; 5 étoiles ; appui visible sur « Publier » (6,15) ; l'iPhone redescend | « Il laisse son avis. » (4,85-6,95) |
| 6,85-7,35 | changement de plan sous un flou du monde (le texte reste net) | |
| 7,35-9,40 | le panneau de l'outil ; « Institut Camélia » tapé lettre à lettre (7,75-8,63) ; « Trouver » (8,80) ; résultat « Institut Camélia, 3 rue du Puits, Marseille » touché (9,40) | « Tapez votre nom. » (7,25-9,15) |
| 9,40-11,40 | l'affiche vide se remplit au nom choisi (fondu 0,3 s), le panneau part, la caméra monte sur l'affiche | « Votre affiche est prête. » (9,50-11,85) |
| fin commentaire 11,40-16,2 | recul ; le champ de commentaire et la phrase arrivent ensemble (11,90) ; « QR » tapé (12,60 / 12,80), appui sur la flèche (13,10) | « Commentez « QR », / on vous envoie le lien. » |
| fin publicité 11,40-16,8 | recul, l'affiche reste sur le comptoir | « Votre affiche, / gratuite. » (11,90, « gratuite » orange) · bouton « Créer la mienne » (12,50) · Vokio + vokio.fr/avis/qr-code (12,70) |

Règles ajoutées en v2 :
- tout élément qui entre en fondu est mis à 0 dès l'image 0 (`tl.set(..., {opacity: 0}, 0)`), jamais visible avant son
  propre fondu (cause du clignotement P1) ; le contrôle `--clignotement` le vérifie ;
- « Établissement fictif » en trois exemplaires à places fixes (sous l'accroche y 626 ; sous les titres y 408 ; sous le
  titre de fin y 476 ou 512), relayés en fondu enchaîné de 0,12 s : jamais absente, jamais déplacée à l'écran ;
- la caméra ne bouge pas tant qu'un panneau est devant l'affiche ; l'iPhone monte après le départ de l'accroche.

Refaire (v2) : comme ci-dessus, puis
```
/root/.pwtest/bin/python outils/controles.py --clignotement film-publicite-v1 film-publicite film-commentaire
/root/.pwtest/bin/python outils/image_post.py /root/vokio-uploads/videos/reputation/offre-qr/offre-qr-affiche-1080x1350-v2.png
```
`film-commentaire-v1/` et `film-publicite-v1/` gardent les compositions v1 (preuve que le contrôle de clignotement échoue sur la v1).
