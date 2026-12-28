# Offre QR code · contrôle (28/12/2026)

Films : `/root/vokio-uploads/videos/reputation/offre-qr/offre-qr-commentaire.mp4` (md5 53d9cef8885f1993a7bb12f310ff15a8)
et `offre-qr-publicite.mp4` (md5 4d2799792c9bf477a507925963278b64) · 477 images = 15,9 s chacun · 1080 × 1920 · 30 i/s.
Planches : `offre-qr-commentaire-planche.png`, `offre-qr-publicite-planche.png`. Image de post 1080 × 1350 :
`offre-qr-affiche-1080x1350.png`. Mesures brutes : `controles-commentaire.json`, `controles-publicite.json`.

## Le QR code (preuve de lecture)
Lecteur local OpenCV (QRCodeDetector), sur des images extraites du MP4 final, à pleine taille ET au recadrage iPhone
(100 px rognés de chaque côté) : il renvoie `https://vokio.fr/avis/qr-code/` sur 18 lectures sur 18 (fin commentaire :
0,0 · 1,0 · 2,0 · 3,6 · 4,0 · 8,0 · 10,0 · 12,6 · 14,5 s) et 14 sur 14 (fin publicité : 0,0 à 10,0 s), y compris dans le
viseur de l'iPhone (3,6 et 4,0 s) et sur l'image de post. Affiche brute de l'outil (`assets/affiche.png`) : lue aussi.

## Textes à l'écran (durées lisibles mesurées : pixels du texte présents ≥ 90 %)
| Texte | Lisible | Durée | Emprise x / y |
|---|---|---|---|
| « Votre QR code / d'avis Google. / Gratuit. » | 0,00-2,27 s | 2,27 s (dès l'image 0) | 152-542 / 290-527 |
| « Sans inscription. » | 7,47-9,23 s | 1,77 s | 158-660 / 296-385 |
| « Il n'expire jamais. » | 9,67-11,63 s | 1,97 s | 156-682 / 295-386 |
| fin commentaire : champ « QR » (12,30 ; Q 12,70, R 12,92, envoi 13,15) puis « Commentez QR, / on vous l'envoie. » | 13,72-15,90 s | 2,20 s | 155-599 / 297-446 |
| fin publicité : Vokio, Réputation, « Créez le vôtre, gratuitement. », vokio.fr/avis/qr-code | 12,65-15,90 s | 3,27 s | 211-827 / 332-1 060 |

## Autres mesures
- Texte contre décor (capture avec et sans le texte au même instant, contours sous le texte), image par image sur toute
  la durée de chaque phrase : 0 % (accroche, deux arguments, phrase du commentaire). Carte de fin : seuls les contours de
  la mention, en bas, ressortent (aucun décor sur l'ivoire).
- Mention « Établissement fictif » (une image sur deux où elle est visible) : contraste minimal 11,2:1 (commentaire),
  4,8:1 (publicité, brune sur l'ivoire) ; décor sous elle : 0 %. Effacée sous l'iPhone (2,20-7,10 s) et, en fin
  publicité, pendant la plongée (11,55-12,85 s).
- Montée au blanc (publicité) : luminance moyenne 106 → 114 → 132 → 157 → 166 → 177 → 194 → 210 → 225 → 235 → 240 sur
  10 images (11,80-12,13 s).
- Ouverture : dérive de 1,6 % en 1 s et 4,5 % en 2 s (bouge dès l'image 0).
- Aucun flash ; −14,2 LUFS, crête −1,5 / −1,3 dB ; aucune voix ; musique « lit-1 » de la série, bruitages du cache.
- Un seul calque de monde (mur, suspension, affiche, comptoir) déplacé par une échelle uniforme : rien ne se déplie ni
  ne flotte ; face du comptoir nue (les rainures passaient derrière la mention de l'image de post).

## Ce qui n'est pas tenu ou reste discutable
- Le QR code encode https://vokio.fr/avis/qr-code/ (demande) alors que l'histoire montre la page d'avis qui s'ouvre et que
  la pastille jaune d'iOS affiche « g.page » (le domaine d'un vrai lien d'avis) : quelqu'un qui scanne l'écran arrive sur
  l'outil, pas sur une page d'avis.
- L'outil refuse un lien qui n'est pas un lien Google : le QR code de l'affiche est fait avec SA fonction et SES réglages,
  mais pas par son formulaire.
- La zone blanche autour du QR code (celle de l'outil) fait environ 1,8 module, sous les 4 modules recommandés ; il se lit
  partout où je l'ai testé.
- La page d'avis est celle d'iphone_avis.py, reconstruite sans logo (jamais de copie d'interface Google).

# v2 · contrôle (28/12/2026, après l'audit indépendant)

Films : `offre-qr-commentaire-v2.mp4` (md5 8ea10d067918d8b2f4b5db871ac0a7e4, 486 images = 16,2 s) et
`offre-qr-publicite-v2.mp4` (md5 ec5f879c0859642b08daa53b018c2c5b, 504 images = 16,8 s), 1080 × 1920, 30 i/s.
Planches `offre-qr-<fin>-v2-planche.png`, image de post `offre-qr-affiche-1080x1350-v2.png`. Les v1 restent en place.
Mesures brutes : `controles-commentaire.json`, `controles-publicite.json`.

## Clignotement (nouveau contrôle, `controles.py --clignotement`)
Opacité effective de chaque élément de la composition, image par image ; échec si un élément a un creux d'au moins 0,5
avec, dans les 1,2 s avant ET après, une opacité supérieure de 0,5 (apparaît, baisse, remonte).
- `film-publicite-v1` : **ÉCHEC**, il retrouve P1 aux instants de l'audit : bouton (plein 12,27 s, creux 12,50, revenu
  12,93), adresse (12,27 / 12,63 / 13,10), « Réputation » (12,27 / 12,40 / 12,80) ; et la mention déplacée par fondu.
- `film-commentaire-v1`, `film-publicite` (v2), `film-commentaire` (v2) : OK. Seuls les curseurs de saisie sont exclus.

## QR code (OpenCV local, images du MP4 final)
URL lue : toujours `https://vokio.fr/avis/qr-code/`, aucune lecture fausse. Pleine taille et recadrage iPhone : lu à
tous les instants testés (0 · 1 · 2 · 3,6 · 4 · 9,7 · 10,4 · 11,2 · 12,6 · 14 · 15,5 s, et 16,6 s en publicité).
Réduit à 390 px de large : lu à 1 · 2 · 3,6 · 4 · 10,4 · 11,2 s (et 15,5 s en commentaire) ; NON lu à 0 s (affiche
encore petite), 9,7 s (caméra en mouvement) et sur la fin (affiche réduite pour laisser place au titre et au bouton :
QR d'environ 150 px de côté, 1,8 px par module une fois réduit). Image de post : lue en plein et à 390 px.

## Textes (lisible = ≥ 90 % des pixels ; nécessaire = 0,35 s par mot, 1 s au moins)
| Texte | Lisible | Durée / nécessaire | x / y | Contraste |
|---|---|---|---|---|
| « Votre QR code / d'avis Google. / Gratuit. » | 0,00-2,27 | 2,27 / 2,10 | 152-647 / 291-594 | 13,6:1 |
| « Votre client scanne. » | 2,82-4,68 | 1,87 / 1,05 | 152-660 / 296-357 | 13,6:1 |
| « Il laisse son avis. » | 5,12-7,18 | 2,07 / 1,40 | 151-607 / 296-357 | 13,6:1 |
| « Tapez votre nom. » | 7,52-9,38 | 1,87 / 1,05 | 155-677 / 295-385 | 13,6:1 |
| « Votre affiche est prête. » | 9,77-11,73 | 1,97 / 1,40 | 152-818 / 294-385 | 12,6:1 |
| « Commentez « QR », / on vous envoie le lien. » | 12,30-16,2 | 3,93 / 2,45 | 155-741 / 296-441 | 13,6:1 |
| « Votre affiche, / gratuite. » | 12,27-16,8 | 4,57 / 1,05 | 154-590 / 291-495 | 13,6:1 |
| bouton « Créer la mienne » | 12,60-16,8 | 4,23 | 358-721 / 1085-1173 | 6,6:1 |
| Vokio + vokio.fr/avis/qr-code | 12,87-16,8 | 3,97 | 269-805 / 1190-1237 | 12,8:1 |

Texte contre décor : 0 % partout, sauf « Votre affiche est prête. » à 9,97-10,0 s (0,4 % : le fil de la suspension passe
derrière la fin du mot « prête. » pendant que la caméra monte) et le bouton (0,8 % à 12,8 s : bord du comptoir).

## Mention « Établissement fictif »
Image par image sur toute la durée : jamais absente (relais en fondu enchaîné de 0,12 s), jamais sous y 1248, jamais
sur un autre texte, un panneau ou l'iPhone (boîtes réelles à l'écran, marge 4 px) ; contraste minimal 10,3:1 ; décor
sous elle 0 %.

## Le reste
- Aucun flash d'une image (`flashs.py`). Son : −14,3 LUFS (commentaire), −14,2 LUFS (publicité), crêtes −1,5 / −1,4 dBFS,
  musique « lit-1 » et bruitages du cache recalés sur le minutage v2 (frappe, « Trouver », choix, envoi).
- Regardé image par image autour de chaque transition (2,2-2,9 · 4,3-5,0 · 6,5-7,8 · 8,75-10,1 · 11,3-12,6 ·
  12,9-13,6 s) : corrigé en route le chevauchement « prête » / titre de fin, la mention sur l'accroche puis sur l'iPhone,
  l'affiche qui montait sous le panneau, le « Q » coupé (« Commentez OR »), la mention trop près des titres de fin.

## v3 (28/12/2026, 14 h 42)
- 6,85-7,35 s : le changement de plan sous le flou faisait sauter l'affiche de taille en une image ; la caméra recule
  maintenant en continu, l'affiche vide arrive en fondu pendant le recul.
- 4,37-4,82 s : la page d'avis part de la pastille (origine calculée sur sa position réelle), sans vignette figée.
- Mêmes contrôles rejoués sur les deux MP4 : clignotement 0, flash 0, QR jamais faux, mention jamais absente.

## v4 (version livrée)
Après le second audit (AUDIT-v3.md, aucun bloquant) : le « g » de « gratuite » n'est plus coupé par le masque des titres,
l'affiche passe du modèle au nom choisi en deux images (plus de noms superposés). Contrôles rejoués, tous bons.
