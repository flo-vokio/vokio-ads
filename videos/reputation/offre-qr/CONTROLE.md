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
