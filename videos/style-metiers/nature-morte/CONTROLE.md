# Style A · Nature morte · onglerie : auto-audit (12/12/2026)

## Après audit (version en vigueur : 29,0 s, 870 images)
Audit indépendant : `/root/vokio-uploads/videos/style-metiers/audit-nature-morte/RAPPORT.md` (exécution notée 5/10).
Les sections plus bas décrivent la 1re version (22 s, lampe LED) et restent pour l'historique.
Preuves de cette version : `/root/vokio-uploads/videos/style-metiers/controle-nature-morte/`, avec
`zones-1..3.png`, `image-0.png`, `prix.png`, `mention.png`, `sms.png`, `synchro.txt`, `gestes.txt`, `sonie.txt` et
`images-vides.txt`. Chaque transition a été regardée image par image (bandes de 30 images) : sortie de la fiche voisine,
panoramiques 1 et 2, capsule et flacon, fermeture du nuancier, sortie de la carte et entrée de l'iPhone, étoiles, sortie
de l'iPhone et retour de la fiche, passage à la fin.

| Point de l'audit | État | Ce qui a été fait |
|---|---|---|
| B1 « Elles oublient de le dire. » 0,55 s | corrigé | durée portée à 29 s ; la 2e ligne entre à 8,70 et reste jusqu'au panoramique de 11,07 (≈ 2,1 s pleine) ; chaque phrase est calée sur ≈ 0,35 s par mot + 0,5 s |
| B2 lampe LED (vue de face, visage, sans lumière, glyphe) | corrigé | lampe et repose-main retirés ; à la place, le **nuancier de capsules vu de dessus** (objet plat, aucune forme de visage) : la capsule solaire sort de l'éventail (la couleur choisie), le flacon de cette couleur est posé à côté, puis l'éventail se referme |
| C1 bruitages inaudibles | corrigé | musique baissée de 5 dB sous chaque geste (40 ms avant, 0,25 s, retour en 0,12 s), bruitages remontés ; `son.py --mesurer` : **72 gestes, 0 sous le seuil** (crête ≥ +3 dB au-dessus de la musique ; tics et touches ≥ -3 dB ; souffles de caméra ≥ -6 dB) ; mesure : `gestes.txt` |
| C2 fiche voisine qui disparaît en une image | corrigé | soulevée puis emportée vers la DROITE en 0,53 s, 8 positions à pas, sans passer sur la fiche Garance, son de papier audible |
| C3 fin trop courte, « Vol », « Vokıo » sans point | corrigé | wordmark entier d'un coup, point compris (fondu + petite montée), le point fait un battement ; prix à 25,95 et adresse à 26,2 jusqu'à 29,0 (3 s) ; l'accord final de la musique tombe sur le wordmark et tient jusqu'au bout (fondu de 0,5 s seulement) |
| C4 SMS 2,2 s | corrigé | SMS lisible de 16,65 à 21,15 (4,5 s) |
| C5 « Devinez » 1,3 s | corrigé | lisible ~4,2 → 6,0 ; la fiche voisine part à 5,0, sur le côté |
| C6 images vides (19,53 et 11,33 s) | corrigé | la fiche part pendant que le wordmark arrive, la carte de l'app pendant que l'iPhone arrive, l'iPhone pendant que la fiche revient. Détecteur (`images-vides.txt`) : il signale encore 3 images (11,50-11,57 s) au milieu du panoramique 2, mais elles montrent le ticket et un coton qui défilent (vérifié image par image). Ce sont des objets blancs sur ivoire, sous le seuil du détecteur |
| C7 flacon sans rôle | corrigé | retiré de l'accroche ; au poste, il est la couleur choisie (même solaire que la capsule) |
| C8 « 3 étoiles » sous un doigt qui balaie | corrigé | un seul appui sur la 5e étoile, les cinq se remplissent en cascade en 0,25 s ; page d'avis = gabarit des films Réputation, inchangé |
| D1 accent de « À » seul pendant la révélation | corrigé | les mots montent en fondu (opacité 0 → 1) sous leur cache |
| D2 bord des fiches à x 952, total du ticket à y 1290 | corrigé | fiches de 800 px (x 130-930) ; ticket à 2 lignes, tout au-dessus de y 1248. Débordent encore, comme dans les films 4-6 : le bas de l'iPhone et la mention |
| D3 « Inès Morel » | laissé | décision du coordinateur : la page d'avis reste le gabarit validé (« Claire Morel » dans les films 1-6) |
| D4 codes Google de la page d'avis | laissé | même décision (gabarit validé par Florian) |
| D6 moitié basse vide | corrigé | décor fixe posé sur le comptoir sous y 1248 (lime 178 × 19 mm, disques de coton), jamais animé, sous la mention ; il ne s'ajoute pas aux trois éléments à lire |
| D8 GSAP depuis le réseau | corrigé | copie locale `assets/gsap.min.js` (3.14.2) |
| Mention | corrigé | « Établissements fictifs » (pluriel : Ongles Garance et Nail Studio Lys) |

Retouche du coordinateur (12/12, fin) :
- Le texte d'exemple « Julie » ne se lit plus jamais. Pendant la frappe du numéro, le champ prénom est vide et sans exemple (rendu par le banc, étalonné à 62 dB sur saisie-00). Ensuite on tape « Inès ». L'état envoyé garde le numéro et « Inès » avec « C’est noté… », par montage des bandes du banc sur la vraie capture.
- Le ticket est posé par la droite à 11,53 s, quand le panoramique s'achève, et il repart vers la droite. Il ne croise plus la mention du bas.
- La légende de la caisse entre à 11,55 s : aucune image n'a la zone du message vide.
- Vérifié image par image de 11,2 à 16,2 s.

Contrôles finaux :
- `flashs.py` : aucun.
- Sonie du livrable : -14,1 LUFS, crête -1,3 dBTP.
- Micro-coupures : aucune. Un seul saut de musique (temps 36 → 24 à 15,0 s), sur la même position dans la mesure.
- Synchro (`synchro.txt`) :

| Geste | Écart |
|---|---|
| flacon | -5 ms |
| clic | -7 ms |
| SMS | +13 ms |

- Sur les cartes posées, la mesure trouve 67 à 100 ms. L'instrument lit la fin du petit écrasement après le contact, et la frappe qui suit fausse la lecture de la carte de l'app. Pour le 41e avis, il trouve -100 ms : il prend le passage 40 → 41 de l'image précédente.
- Zones de sécurité : `zones-1..3.png`.

Note honnête de cette version : **7/10**. La lampe et le flacon ne trahissent plus le film. Les temps de lecture sont
tenus et chaque geste s'entend. Points encore faibles :
1. la fermeture de l'éventail dit « fin de la pose » de façon abstraite ;
2. le décor du bas (lime, cotons) est le même dans les deux plans de fiches ;
3. la cadence à pas a été jugée sur des bandes d'images, pas en lecture continue sur un téléphone.

## Première version (22 s), pour l'historique

Livrables : `/root/vokio-uploads/videos/style-metiers/nature-morte-onglerie.mp4` (22,0 s, 660 images, 1080 × 1920,
30 i/s, H.264 + AAC 256 k) et `/root/vokio-uploads/videos/style-metiers/nature-morte-planche.png` (8 images clés).
Preuves : `/root/vokio-uploads/videos/style-metiers/controle-nature-morte/` (planches de zones `zones-1..3.png`,
`image-0..2.png`, `typographie.png`, `prix.png`, `synchro.txt`). Bandes image par image regardées en cours de travail
(pose du flacon, de la fiche B, reprise de B, panoramiques, bip, carte de l'app, ticket, iPhone entrée et sortie,
compteur, passage à la fin) : refaites par `ffmpeg … select='between(n,A,B)',tile=10x2`, voir « Refaire ».

## Ce qui a été vu et corrigé en route (avant le rendu final)
1. Le comptoir avait des nappes larges qui se lisaient comme des nuages, et des fibres de papier comme des rayures :
   nappes retirées du comptoir, fibres raréfiées et raccourcies (`outils/textures.py`).
2. Lumière de la lampe : un dégradé radial puis des calques « papier calque » sur le repose-main noir donnaient des
   plaques grises, pas de la lumière. Retirés. L'état allumé n'est plus dit que par l'intérieur éclairé entre les pieds
   de la lampe et le minuteur ; le bip l'éteint.
3. La fiche B arrivait pendant que le flacon partait (elle se posait sur lui) : départ du flacon avancé à 1,20 s.
4. La mention du bas passait par-dessus la fiche qui entrait : fond du comptoir séparé des objets (mention entre les
   deux), comme dans les films 3 à 6.
5. Panoramiques à pas : sauts de 300 px d'une image à l'autre, illisibles : caméra repassée à 30 i/s.
6. « Elles oublient de le dire. » apparaissait avant le bip : la seconde ligne attend le bip et le repose-main.
7. Compteur : deux avis tombaient parfois sur la même image (20 → 22) ; instants recalculés (un par image au plus) et
   posés 5 ms avant l'image ; « 13  avis » avait une double espace (bande de nombres seuls) : bande de lignes entières.
8. Étoile 4,8 : la découpe CSS ne prenait pas sur le tracé SVG, la 5e étoile sortait pleine : `clipPath` sur 80 %.
9. La carte de l'app sortait pendant que l'iPhone entrait (4 éléments), puis l'iPhone sortait pendant que la fiche
   revenait, et les deux légendes se croisaient (« Fernis sec ») ; enfin la fiche emportée passait sur « Vok » :
   enchaînements remis bout à bout (11,33 → 11,40 ; 16,99 → 17,00 ; 19,53 → mot à 19,55).
10. Après « C’est noté » la carte s'allonge et coupait la 1re ligne du ticket (une lamelle de texte) : le ticket part
    juste après le prénom, avant l'allongement.
11. Prénom : les vraies captures tapent « Claire » ; l'histoire dit Inès. `outils/saisie_ines.py` : CSS compilé de
    l'app copié du conteneur (lecture seule), étalonné sur saisie-20 / saisie-15 (PSNR 75,3 dB) et saisie-pleine
    (59,1 dB), seule la bande du champ prénom est remplacée sur les vraies captures.
12. `hf check` : sélecteur en gabarit (risque de plantage du bundler) remplacé ; état de repos de l'iPhone posé à 0.

## Grille « ça fait IA ? »

**1. Formes fausses ?**
- Flacon (couché, vu de côté) : proportions d'un vrai flacon (corps 30 × 35 mm, long bouchon 20 × 40 mm), verre épais,
  vernis, reflet, col : crédible (`zones-1.png`, 0,60 s). OK.
- Fiches : cartes de papier dans notre DA, aucune interface Google imitée. OK.
- Carte de l'app : vraie capture (+ bande prénom du banc étalonné). OK.
- iPhone : celui des films 1 à 6 (`iphone_avis.py`), posé à plat avec une ombre de contact. OK.
- **Lampe LED : point faible.** La silhouette en arche avec pieds et minuteur se lit comme une lampe d'ongles, mais
  c'est une vue de FACE posée dans un monde vu de DESSUS ; l'état « allumé » se lit mal (bande blanche fine). Gardée
  parce que le minuteur + bip racontent la fin de la pose ; à retravailler ou à remplacer par le nuancier (voir note).
- Repose-main : boudin noir surpiqué, crédible ; le creux du poignet se lit plutôt comme une ombre ovale.

**2. Symétrie parfaite, dégradés génériques, néons, particules ?** Aucun néon ni particule. Seul dégradé : le halo
solaire de la fin (celui des films Réputation). Les objets sont légèrement tournés (−1,2°, +1,4°, −3°), jamais
alignés au cordeau ; la lampe est symétrique (comme l'objet réel).

**3. Plus de trois éléments ? Étiquettes inutiles ? Redites ?** Au plus 3 à chaque instant (tableau de `PLAN.md`,
vérifié sur `zones-1..3.png` et les bandes : les recouvrements de transition ont été supprimés, point 9). Aucune
étiquette ; les chiffres ne sont écrits qu'une fois (sur les fiches), les étoiles de papier ne les répètent pas en
texte. Seule redite assumée : le nom « Ongles Garance » sur la fiche, le ticket et la page d'avis (c'est le même lieu).

**4. Typographie.** `typographie.png`, `prix.png` : « La voisine : », « vernis sec : », « En 2 mois : » avec espace
fine insécable (U+202F) avant les deux-points ; « À l’encaissement » avec « À » accentué et apostrophe ’ ; « Dès 19,99 € »
avec espace insécable ; « 5,0 », « 4,8 », « 35,00 € » en chiffres français ; aucun « — » ni apostrophe droite dans
le texte visible (vérifié par script sur index.html). Restent en apostrophe droite : rien. Mono en capitales : un
seul usage, les libellés de l'app (vraie capture) ; le ticket est en mono bas de casse, le minuteur en chiffres.

**5. Texte coupé, orphelin, débordement, chevauchement ?** Aucun mot seul en fin de bloc ; SMS coupé « Ongles /
Garance : » (coupure d'iOS, naturelle). `hf check` signale des chevauchements de boîtes entre les deux lignes des
fiches (interligne 1,0) : faux positifs, les glyphes ne se touchent pas (`zones-1.png`). Ticket coupé par la carte :
corrigé (point 10). Zones de sécurité : tout le message dans x 100-940, y 270-1248 (`zones-1..3.png`) ; débordent,
comme dans les films 4 à 6 : le bas de l'iPhone, le bas du ticket (« 10:42 35,00 € » vers y 1240-1290) et la mention.

**6. Mouvement mécanique, objet qui flotte, image vide ou fantôme ?** Aucune translation linéaire : poses en
back.out(1,1) à pas + échelle power2.in + petit écrasement, reprises en power2.out puis power3.in, caméra en
power3.inOut, iPhone en back.out(1,15). Rien ne bouge sans main : seuls bougent les objets posés ou repris, le
comptoir (caméra) et le texte. `flashs.py` : **aucun** (660 images). Image 0 (`image-0.png`) : l'accroche entière.
**Cadence à pas** : les paires d'images tenues sont propres (bandes de la fiche B et de la carte : 62/63, 64/65…),
texte et iPhone continus. Sur les bandes, le mélange se lit comme du papier animé à la main (les objets arrivent en
3 à 5 positions, comme en volume animé) et non comme une saccade ; jugé sur des bandes d'images, pas en lecture
continue sur un téléphone : à confirmer à l'œil par Florian. Si ça gêne : `apas()` → ease normal, 1 ligne.

**7. Cohérence.** Fiches 5,0 / 13 et 4,8 / 212 ; ticket 10:42 → « C’est noté : le SMS partira aujourd’hui à 12:42. »
(vraie capture) → iPhone à 12:42, « Deux heures plus tard » : cohérent avec l'offre Essentiel (2 h, 9 h-20 h). SMS :
« Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance : https://vokio.fr/a/k7Qm2 »,
expéditeur « Vokio » (silhouette d'expéditeur alphanumérique) ; dans la bulle, espace avant « : » de la largeur d'une espace
ordinaire (texte brut de lib/avis.ts) mais insécable : Chrome coupait la ligne avant « : », ce qu'iOS ne fait pas
(`sms.png`). Page d'avis : « Ongles Garance »,
« Inès Morel ». Compteur 13 → 41 en 2 mois, note qui reste 5,0. Prix « Dès 19,99 € par mois », vokio.fr/avis en
minuscules. Mention « Établissement fictif » 36 px #6F695F à top 1840, effacée pendant l'iPhone (11,40 → 16,90).

**8. Son.** Musique `reputation/ticket/son/lit-1.wav` (déjà payée), d'un seul tenant depuis le temps 11 : le groove
entre sur « Devinez qui on choisit. » (3,1 s), l'accord final tombe sur le 41e avis (18,75 s). 71 bruitages, tous du
cache labo ou synthétisés, **0 crédit** : chaque pose (glissement + contact sourd), chaque reprise, flacon (toc),
panoramiques (souffle à −12 dB sous la musique), bip de la lampe (synthèse, 2,7 kHz × 2), repose-main (bulle douce),
14 + 4 touches, clic, ticket, iPhone posé et repris, notification, toucher, montée des étoiles, 28 tics (dernier plus
présent), scintillement du logo. Pas de son orphelin (chaque son a son geste, journal `son/journal-sons.json`).
Synchro (`outils/synchro.py`, `synchro.txt`) : bip −18 ms, clic +10 ms, SMS −3 ms, flacon 0 ms, dernier avis 0 ms ;
fiches et carte : le son tombe sur l'image du contact, l'instrument mesure la fin du petit écrasement qui suit
(+67 à +133 ms ; pour la carte, la frappe qui commence à 8,60 s fausse la mesure) : contact vérifié image par image
(fiche B : images 62/63, contact, puis repos à 64). Sonie du livrable **−14,0 LUFS, crête −1,5 dBTP** ;
micro-coupures (`reputation/outils/musique.py`, `trous`) : aucune.

## Note honnête : 6,5 / 10
Ce qui tient : l'accroche sur la fiche dès l'image 0, la comparaison 13 / 212 posée en deux cartes puis « on emporte
la voisine », la vraie saisie avec Inès, le vrai iPhone posé à plat, le compteur qui monte sur la même fiche,
l'accord final sur 41, une matière papier discrète et cohérente, zéro crédit dépensé.

Les deux points les plus faibles :
1. **Le plan du poste (lampe + repose-main).** Lampe dessinée de face dans un monde vu de dessus, état allumé peu
   lisible, creux du repose-main qui ressemble à une ombre. C'est le seul plan où un œil de prothésiste peut tiquer.
   Piste : vue de dessus vraie (dôme ovale, afficheur, flaque de lumière violette sur le comptoir CLAIR, repose-main
   clair) ou remplacer par le nuancier de capsules en éventail qui se referme quand la cliente a choisi.
2. **La moitié basse de l'écran est vide** sur les plans 1-3 et 7 (la règle des trois éléments + les zones de
   sécurité laissent les fiches seules en haut) : l'image fait « présentation » plus que « nature morte riche ».
   Piste : objets de décor hors message sous y 1248 (lime, coton, capsules) qui ne comptent pas comme information,
   ou cadrer plus serré (fiches plus grandes).
Autres réserves : la carte de l'app traitée comme une carte de papier posée sur le comptoir est une convention ;
la cadence à pas n'a été jugée que sur bandes d'images.

## Refaire
```
/root/.pwtest/bin/python outils/saisie_ines.py          # planche « Inès » (lecture seule du conteneur vokio_client)
python3 outils/textures.py                              # textures, graines fixes
cp /opt/vokio-ads/videos/reputation/ticket/assets/fonts/* assets/fonts/
python3 outils/fabriquer.py                             # index.html + minutage.json
flock /tmp/hf-rendu.lock systemd-run --scope -p MemoryMax=2G -p CPUQuota=200% -- /opt/vokio-ads/bin/hf render \
  /opt/vokio-ads/videos/style-metiers/nature-morte --fps 30 -o /dev/shm/nature-morte-muet.mp4
python3 /opt/vokio-ads/videos/reputation/outils/flashs.py /dev/shm/nature-morte-muet.mp4      # « aucun »
python3 outils/son.py && python3 outils/son.py --livrer /dev/shm/nature-morte-muet.mp4 <sortie.mp4>
python3 outils/synchro.py /dev/shm/nature-morte-muet.mp4
python3 /opt/vokio-ads/videos/reputation/outils/planche_zones.py zones.png <sortie.mp4> 0,2.1,3.3,…
```
