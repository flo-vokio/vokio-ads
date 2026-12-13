# Auto-audit · « Le point solaire » · coiffure (Capucine Coiffure)

Film : `/root/vokio-uploads/videos/style-metiers/point-solaire/coiffure.mp4` · planche `coiffure-planche.png`.
**Durée : 26.47 s** (794 images ; visée 24-27 s : oui).
Minutage prévu (avant rendu) : `minutage-coiffure.md`. Preuves : `controles/` (zones-1/2 : une image toutes les 0,5 s avec
la zone sûre en rouge ; lisible.json ; mesures.json ; bandes de transitions `transition-*.png`).

## Durées lisibles, mesurées sur le MP4

Méthode (`outils/lisible.py`) : images lues une à une ; dans la zone de chaque texte, point orange masqué, on cherche la
plus longue suite d'images IMMOBILES (écart < 0,8 niveau d'une image à l'autre) qui porte le texte entier.

| texte | lisible mesuré sur le MP4 (s) | minimum (s) | règle | respectée |
|---|---|---|---|---|
| Accroche « 4,8 étoiles. 44 avis. » | 1.73 | 1.60 | ≥ 1,6 s, lisible image 0 | oui |
| « Le salon d’en face : 4,6 et 318 avis. » | 3.70 | 2.40 | 0,25 s/mot + 0,6 | oui |
| « Devinez qui on choisit. » | 1.80 | 1.60 | 0,25 s/mot + 0,6 | oui |
| « Vos clientes sont ravies. » | 3.10 | 1.60 | 0,25 s/mot + 0,6 | oui |
| « Elles oublient de le dire. » | 2.10 | 1.85 | 0,25 s/mot + 0,6 | oui |
| « À l’encaissement, son numéro. » | 2.73 | 1.60 | 0,25 s/mot + 0,6 | oui |
| « C’est noté : le SMS partira aujourd’hui à 12:42. » | 1.10 | 1.05 | ≥ 1,05 s lue (contre-audit : −0,45 s de présence) | oui |
| « Deux heures plus tard, toujours impeccable : » | 5.43 | 2.10 | 0,25 s/mot + 0,6 | oui |
| SMS : arrivée de la bulle → le point touche le lien | 1.70 | 1.60 | 1,6-1,8 s | oui |
| Chiffre final 79 | 1.73 | 1.60 | 1,6 s | oui |
| « en 2 mois. » | 1.80 | 1.55 | 1,6 s (entrée en fondu comprise : 1,55 lisible) | oui |
| Prix + adresse (fin) | 2.60 | 2.50 | 2,5 s, son jusqu'au bout | oui |

Phrases au-delà du maximum de 2,4 s : « Vos clientes sont ravies. » (3.10 s, la 2e ligne la rejoint et le salon bouge :
la cliente part, la caméra glisse), « À l’encaissement, … » (2.73 s, pendant la vraie saisie puis « C’est noté »),
« Deux heures plus tard, … » (5.43 s, au-dessus de l'horloge puis de l'iPhone), « Le salon d’en face : 4,6 et 318 avis. » (3.70 s,
la 3e ligne et l'échange des fiches arrivent) : la phrase y sert de légende à une image qui change, jamais d'attente.


Scène iPhone entière (arrivée → sortie) : 5.03 s (5-6 s : oui). Le point
prend son élan 0,7 s après l'arrivée de la bulle (un petit bond : l'écran n'est jamais figé) et touche le lien
1.70 s après l'arrivée (règle 1,6-1,8 s : oui).

Plus longue suite d'images immobiles du film (mesurée sur tout le MP4) : **1.20 s**, finie à
25.03 s (règle ≤ 1,5 s : oui). La fin vit : le point
fait encore un petit bond sur le ı 1,1 s après l'apparition de l'adresse ; son (signature, musique) jusqu'à la dernière image. Une seule étoile touchée (la 5e), cascade 0,18 s, tenue 0,6 s, sortie.

## Contrôles

- Images vides ou flash (`flashs.py`) : aucun.
- Sonie : **-13.8 LUFS**, crête vraie **-1.5 dBTP** (visé -14 / ≤ -1).
- Zone sûre x 100-940, y 270-1248 : `controles/zones-1.png`, `zones-2.png` (une image toutes les 0,5 s).
- Mention « Établissements fictifs · captures réelles de app.vokio.fr » pendant tout le film, effacée sous l'iPhone.
- Prénom saisi « Sarah » (jamais « Julie » : le texte d'exemple du champ vide est effacé par outils/prenom.py,
  et la carte part avant de se vider après l'envoi), numéro 06 39 98 41 78
  (tranche ARCEP réservée à la fiction). SMS exact du brief, expéditeur « Vokio ». Page d'avis : gabarit inchangé.
- Note finale affichée 4,9 (nouveaux avis à 5 étoiles : vérifié par le calcul dans metiers/coiffure.json).

## Grille « ça fait IA ? »

1. **Objets faux ?** Fauteuil de coiffure (appui-tête, grand socle rond, vérin à pompe, repose-pieds), console, grand miroir à reflets, miroir à main accroché, sèche-cheveux posé, cape pliée. L'iPhone, Messages et la page d'avis sont le gabarit des films Réputation, inchangé.
   Aucun personnage, aucune main : le point fait le doigt (lien, 5e étoile).
2. **Symétrie, dégradés, lueurs, particules ?** Aucun. Une seule couleur vive, le solaire, pour le point.
3. **Plus de trois éléments ? redites ?** Phrase + dessin + point dans chaque plan ; « Devinez qui on choisit. » arrive
   en 3e ligne (jamais deux titres l'un sur l'autre : la phrase suivante n'entre qu'une fois la précédente sortie,
   vérifié image par image, `transition-*.png`).
4. **Typographie.** Apostrophes courbes, espace fine avant « : », « 4,8 », « 19,99 € », aucun tiret « — ».
5. **Coupures, orphelins, débordements ?** Aucun mot seul en fin de bloc ; textes ≥ 36 px ; tout dans la zone sûre
   sauf le bas de l'iPhone et la mention (comme les films Réputation) ; zones-1/2.
6. **Mouvement mécanique, image vide, fragment ?** Balistique du point (gravité constante, durées déduites), aucun
   masque qui coupe une lettre (entrées en fondu d'un bloc), dessins effacés en fondu d'un bloc avant le plan suivant,
   aucune image flash (`flashs.py`). Le fauteuil vide pivote d'un demi-tour (vu de profil, il s'inverse en 0,6 s).
7. **Cohérence.** 4,8 / 44 avis ; salon d’en face 4,6 / 318 ; saisie 10:42 → SMS 12:42 ; SMS exact (Sarah, Capucine Coiffure) ; 44 → 79, note 4,8 → 4,9 (nouveaux avis à 5 étoiles, calcul vérifié).
8. **Son.** Un son par geste : impacts du point (hauteur et niveau selon l'appui), plume du trait, sèche-cheveux qui souffle puis se tait, fauteuil qui pivote, clochette, battant, touches (une
   par chiffre, une par lettre du prénom), clic, tics d'horloge, notification, toucher du lien, toucher de l'étoile + une
   note, tics du compteur, signature la · sol · ré au contact du ı ; musique lit-1 d'un seul tenant, grand accord sur
   l'arrivée du point au compteur ; son jusqu'à la dernière image. Sonie et crête mesurées ci-dessus.

## Après audit (audit indépendant de la série, 13/12)

| défaut (tous les films) | état | ce qui a été fait |
|---|---|---|
| échange des lignes : ligne qui s'efface en descendant, point qui flotte sur le chiffre du concurrent, bande qui rogne « ★ » | **corrigé** | la ligne de l'établissement reste opaque et passe DEVANT l'autre comme une carte (bord dessiné, ombre légère, 0,5 s) ; le point est posé dessus et descend avec elle ; plus aucun fondu ni bande (`controles/transition-01-echange.png`) |
| temps mort après « C’est noté » (1,37 s figée), phrase « À l’encaissement » tenue 3,4-3,6 s | **corrigé** | saisie resserrée (≈ 0,35 s gagnées) ; pendant « C’est noté », le point quitte la phrase et se pose sur le bord de la carte : plus longue image immobile du film ≤ 1,2 s (mesurée) |
| « La voisine… » seule 1,0 s avant « Devinez » | **corrigé** | seule et lisible 1,6 s avant l'entrée de « Devinez qui on choisit. » |
| signe du départ vu 0,35 s avant la caméra | **corrigé** | la caméra part 0,75 s après le signe ; « Elles oublient de le dire. » arrive avec le signe |
| fin du plan salon molle | **corrigé** | le point roule plus vite vers la porte ; sortie du plan 0,25 s après son arrêt |
| le point cache « détails » sur la page d'avis | **corrigé** | après le toucher du lien, il saute AVANT l'ouverture de la page et attend au-dessus des étoiles, puis touche la 5e |
| l'iPhone ne bouge pas entre la bulle et le toucher | **corrigé** | léger rapprochement de caméra 1 → 1,04 autour de la bulle (le point suit le même rapprochement) ; toucher mesuré 1,67 s après l'arrivée de la bulle |
| « C’est noté » ≈ 34 px | **corrigé** | ligne de la vraie capture à l'échelle 1,08 (≈ 37 px), dans la zone sûre |
| mention « de app.vokio.fr » | **corrigé** | « Établissements fictifs · captures réelles d’app.vokio.fr » |
| scène iPhone 4,9 s | **corrigé** | 5,0 s (page d'avis lue 0,78 s avant l'étoile) |
| pastille du prix « comme un bouton », page d'avis Google reconstruite, libellés de la capture < 36 px | **non corrigé** | DA du site et gabarit des films Réputation validés par Florian (décision de la coordination) ; pixels de la vraie app |
| pivot du fauteuil par aplatissement | **non corrigé** | gardé (2 images sur téléphone) ; un pivot en trois dessins demanderait trois fauteuils justes de plus |

Propre à ce film : **Miroir à main** : accroché au mur à un clou, à gauche de la glace (plus debout sur son manche). **Fauteuil** : grand socle rond, vérin à pompe court et pédale, repose-pieds, appui-tête ; l'accoudoir s'arrête au dossier (plus aucun trait qui traverse). **Sèche-cheveux** : dessiné sur la console (corps, grille, embout, poignée, fil) ; il vibre tant qu'on l'entend et s'arrête au départ de la cliente. **Corrigé.**

## Après contre-audit (13/12)

| point du contre-audit | état | ce qui a été fait |
|---|---|---|
| le point passe sur le texte du SMS, à l'aller et au retour | **corrigé** | à l'aller, il ROULE le long du bord bas de la bulle (sous la dernière ligne, hors du texte) jusque sous le lien, puis fait un petit bond vertical sur le lien (toucher toujours 1,7 s après la bulle) ; au retour, la page d’avis s’ouvre 0,1 s après le toucher, feuille blanche d’abord (son contenu arrive 0,2 s plus tard, comme une page qui se charge) : le point saute au-dessus de la page encore vide ni sur le champ de texte (`controles/verif-contre-sms.png`) |
| « C’est noté » : écran presque vide trop longtemps | **corrigé** | la ligne arrive dès que la carte part (fondu 0,12 s), tenue 1,0 s prévue (≈ 1,1 s lue immobile, présence 1,55 s au lieu de 2,0), le point ne fait plus de saut sur la pastille et part vers l'horloge quand elle s'est effacée : présence de la ligne 2,0 → 1,55 s, films raccourcis de 0,23 à 0,4 s (26,40-26,57 s) ; plus longue image immobile du film toujours ≤ 1,2 s |
| le point tombe sur la pastille « C’est noté » qui s'efface | **corrigé** | il reste sur la phrase jusqu'à l'effacement de la pastille, puis saute vers l'horloge |
| bord de la carte d'échange qui traîne (5,07-5,17 s) | **corrigé** | bord et ombre tenus 0,3 s puis effacés en 0,12 s (au lieu de 0,55 + 0,15) |

Propre à ce film : Rien de propre à ce film (les deux fauteuils coiffure / barbier restent proches de silhouette : non traité, ils ne passent pas l'un après l'autre).

## Ce qui reste faible

Le demi-tour du fauteuil passe par une image presque vide (aplatissement 2D). Le sèche-cheveux debout sur sa poignée est petit.

**Note : 7.5/10.**
