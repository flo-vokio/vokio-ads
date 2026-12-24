# Contrôles · Vitrine de nuit · assistante · garage

Fichier contrôlé : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/garage.mp4`, **v9 (24/12/2026)**,
md5 `b5bc10cb34031621e71096beab3bef54` (`images/md5.txt`, calculé après la livraison : les mesures portent sur ce
fichier). H.264 1080 × 1920, 30 i/s, **929 images = 30,97 s**, AAC 192 k. La v8 est archivée :
`/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/archives/garage-v8.mp4` (md5 0478c961…).

Mesures sur le MP4, relancées par `bash outils/produire.sh` : `outils/mesure.py`, `outils/vitesse_mp4.py`,
`outils/planches.py`, `reputation/outils/flashs.py`, ebur128.

## 1. v9 : les corrections demandées après l'audit de la v8 (6/10), point par point

| # | Demande | Ce qui a changé | Mesure sur le MP4 v9 |
|---|---|---|---|
| 1 | Tablette flottante (10,40-10,85 s, 16,60-16,90 s) | Un seul modèle : la tablette du comptoir et son pied restent dessinés à chaque image ; le calque DOM n'est que l'écran projeté au même rectangle (rien ne disparaît, rien ne change de forme) ; un travelling continu de la rue au comptoir, dans l'écran, puis retour à la rue | entrée (11,94-13,24 s) et sortie (15,96-17,66 s) vérifiées image par image en gros plan : pied, socle et lumière toujours présents ; même image avec et sans calque (rectangles confondus) ; travelling d'entrée 7,5 %/i au plus, sortie 8,7 %/i |
| 2 | Appel invisible sans le son | L'iPhone du client monte (5,32 s) : écran d'appel d'iOS « Garage du Rond-Point », « appel… », puis la durée qui tourne (00:00, 00:01, 00:02) dès le déclic ; « Chez vous, Vokio décroche. » au-dessus | nom lisible 6,00 → 8,53 s (2,53 s) ; durée affichée du déclic (6,37 s) à la sortie |
| 2 | Deux répliques réelles après l'accueil | Extraits de `appel-garage.mp3` (aucune voix inventée) : accueil « Bonjour, … l’assistante vocale du Garage du Rond-Point ! » (0-0,70 + 1,62-3,55 s), le client « j’ai un… bruit bizarre au freinage » (6,70-7,40 + 9,20-10,32 s), l'assistante « je peux vous proposer huit heures » (60,62-62,40 s) ; le bloc se pose ensuite | voix placée de 6,37 à 12,99 s (−15 à −19 dB, musique −10 dB dessous) ; pose du bloc à 13,44 s |
| 3 | Voiture sous la zone sûre | Scène du matin remontée de 200 px (caméra +204 px à l'échelle 0,98 : boutique à la même échelle) ; phrase du matin en 100 / 76 px pour rester au-dessus des appliques | carrosserie y 1100 → 1315 (v8 : 1305 → 1522) ; toit, vitres et haut des portières dans la zone ; le bas de caisse et les roues (≈ 55 % des pixels rouges) restent sous y 1248 |
| 4 | SMS : texte gardé, lecture immobile | Plus aucun recadrage : téléphone à l'échelle 1, immobile du dépôt de la bulle à la sortie | bulle lisible 19,80 → 23,70 s (3,90 s) ; « lecture du SMS » 20,13-23,63 s : 0,0 px/i, 0,00 %/i |
| 5 | Accroche qui bouge dès l'image 0, moins sombre | Poussée qui démarre à vitesse non nulle (outQ) ; lampadaire et appliques plus forts, rideau un peu plus clair | pixels qui changent entre les images 0 et 6 : 30,7 % ; luminance à 0,3 s : 37,9 (v8 30,4 ; référence 38,2) ; p95 69,8 |
| 5 | Double exposition vers la carte de fin | L'ivoire couvre d'un coup au sommet de l'éclat (plus de fondu) | images voisines : scène (moyenne 149) puis ivoire (241, écart-type 7,5) : aucune image mélangée |
| 5 | Carte de fin ≥ 2,9 s, son jusqu'au bout | Tenue allongée ; fondu final de la musique ramené à 0,3 s | carte lisible 28,00 → 30,97 s (2,97 s) ; RMS des 0,5 dernières secondes −28 dB |
| 5 | L'intérieur doit se lire comme un garage | Tableau des clés des voitures confiées (au mur, à gauche du comptoir) et pile de pneus au pied du comptoir, éclairés par l'écran de la tablette (seule source allumée) ; hors cadre dans le gros plan | `images/vue-iphone.png`, case « intérieur » (11,64 s) |
| 5 | « raccroche » deux fois | La phrase 4 devient « C’est confirmé. » | lisible 17,97 → 19,40 s (1,43 s) |
| 5 | Formats d'heure | Règle : l'heure au format de l'app (HH:MM) partout à l'écran (« 19:40. », « 08:00. », l'agenda, le SMS) ; seul le vinyle des horaires de la porte garde l'affichage de boutique (« 8 h – 12 h ») | |
| 5 | Le matin un peu plus clair | Une pointe de bleu d'aube en haut de l'image le matin | |

## 2. Synthèse des contrôles v9

| Contrôle | Mesure | Règle | |
|---|---|---|---|
| Flashs | aucun | 0 | OK |
| Sonie | −13,8 LUFS, crête −1,4 dBTP | −14 ± 0,5 ; ≤ −1 | OK |
| Image figée la plus longue (hors fin) | 1,30 s (21,93 s : la lecture du SMS, demandée immobile ; le fond flou dérive) | ≤ 1,5 s | OK |
| Durée | 30,97 s | jusqu'à ≈ 31 s | OK |
| Passage de la porte (± 0,4 s) | 5,5 px/i, 1,14 %/i | doux | OK |
| Traversée de la boutique en sortie | 0,97 s, 29,9 px/i, 8,7 %/i | 0,9-1,2 s | OK |
| Cadrage plein écran iPhone | textes à x ≥ 154 ; heures de l'agenda au bord, x ≈ 150 | x 150-930 | OK (`images/vue-iphone.png`) |

## 3. Durées lisibles mesurées

| Texte | De → à (s) | Lisible (s) | Grille (s) |
|---|---|---|---|
| « 19:40. / Le garage est fermé. » | 0,00 → 1,87 | 1,87 | ≥ 1,6 |
| « Le garage d’à côté : / messagerie. » (bloc) | 2,53 → 5,23 | 2,70 | |
| « Le client raccroche. » | 3,87 → 5,23 | 1,37 | 1,35 |
| écran d'appel « Garage du Rond-Point » | 6,00 → 8,53 | 2,53 | ≥ 1,2 |
| « Chez vous, / Vokio décroche. » | 6,80 → 8,43 | 1,63 | 1,60 |
| « Le rendez-vous / est dans l’agenda. » | 13,93 → 15,77 | 1,83 | 1,85 |
| bloc « Karim / 08:00 · Diagnostic freinage » (32 px) | 13,57 → 16,10 | 2,53 | ≥ 1,2 |
| « C’est confirmé. » | 17,97 → 19,40 | 1,43 | 1,20 |
| SMS (téléphone immobile) | 19,80 → 23,70 | 3,90 | ≥ 3,5 |
| « 08:00. / Il est déjà là. » | 25,00 → 26,87 | 1,87 | 1,85 |
| carte de fin | 28,00 → 30,97 | 2,97 | ≥ 2,9 |

## 4. Vitesses mesurées (px par image pleine résolution, % de grossissement par image)

| Mouvement | Début (s) | Durée (s) | v max | zoom max |
|---|---|---|---|---|
| accroche (bouge dès l'image 0) | 0,00 | 1,65 | 0,8 | 0,02 |
| panoramiques vers le voisin et retour | 1,65 / 5,12 | 0,60 | 107-108 | 0,1-0,2 |
| montée de l'iPhone (appel) | 5,32 | 0,70 | 108,0 | 0,19 |
| descente de l'iPhone (appel), début de la poussée | 8,44 | 0,80 | 270,2 * | 10,74 * |
| poussée rue → porte → comptoir | 8,74 | 3,20 | 270,2 * | 10,89 |
| dont le passage de la porte | 9,81 | 0,80 | 5,5 | 1,14 |
| travelling dans l'écran | 11,94 | 1,30 | 63,9 | 7,45 |
| pose + lente approche | 13,24 | 2,72 | 0,3 | 0,11 |
| sortie écran → rue | 15,96 | 1,70 | 108,6 | 8,66 |
| montée / descente de l'iPhone (SMS) | 19,13 / 23,63 | 0,70 / 0,80 | 108,1 / 94,1 | 0,27 / 0,05 |
| lecture du SMS | 20,13 | 3,50 | 0,0 | 0,00 |
| rideau du matin | 25,38 | 0,90 | 0,3 | 0,03 |
| poussée finale dans l'ampoule | 27,00 | 0,57 | 44,2 | 11,90 |

\* Pics isolés de la mesure (2 images) : l'iPhone sort pendant que le flou se lève, et les lames rayées du rideau
trompent la corrélation de phase (motif périodique). La planche image par image de 8,40 à 9,40 s montre une descente
et un départ de poussée réguliers. Repères (film Réputation garage) : poussée 12,3 %/i, descente de l'iPhone 126 px/i.

## 5. Ce qui reste discutable

- La voiture n'est pas entièrement dans la zone sûre : le haut (toit, vitres, portières) y est, les roues non. La
  remonter davantage pousserait l'enseigne sous la phrase du matin, ou obligerait à changer l'échelle.
- On entend la voix du client de la démo, qui est l'enregistrement public du site : c'est un vrai appel, pas un comédien.
- L'agenda est un banc de la vraie CSS de l'app avec des données fictives, pas la capture d'un vrai compte.
- La mention « Établissements fictifs » s'efface sous l'iPhone pendant l'appel et le SMS, comme dans la série.
- Le plan de l'agenda va de 11,94 à 15,96 s (4,0 s).

## 6. Historique des audits

- Audit indépendant de la v2 : 6/10. Contre-audit de la v5 : 6,5/10. Audit de la v8 par un agent neuf : 6/10, non
  publiable (`AUDIT-v8.md` et `audit-v8/` dans le dossier de livraison). Le texte du SMS est confirmé exact par le
  coordinateur (nœud « Programmer SMS » du workflow Kc3NIdWpMJToq7sh, branche rendez-vous d'un vrai commerce).
- La v9 reste à réauditer par un agent neuf (je ne l'ai pas lancé, à la demande du coordinateur).

## Planches et mesures

- `images/contact.png` (une image toutes les 0,5 s ; copie : `…/vitrine-nuit-assistante/garage-planche.png`)
- `images/vue-iphone.png` (recadrage 884 × 1920, repères x 150 / 930), `images/zones.png` (zone sûre Reels + TikTok)
- `images/mesures.json`, `images/vitesses-mp4.json`, `images/flashs.txt`, `images/sonie.txt`, `images/md5.txt`
