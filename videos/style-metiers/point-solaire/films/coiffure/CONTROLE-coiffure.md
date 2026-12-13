# Auto-audit · « Le point solaire » · coiffure (Capucine Coiffure)

Film : `/root/vokio-uploads/videos/style-metiers/point-solaire/coiffure.mp4` · planche `coiffure-planche.png`.
**Durée : 26.77 s** (803 images ; visée 24-27 s : oui).
Minutage prévu (avant rendu) : `minutage-coiffure.md`. Preuves : `controles/` (zones-1/2 : une image toutes les 0,5 s avec
la zone sûre en rouge ; lisible.json ; mesures.json ; bandes de transitions `transition-*.png`).

## Durées lisibles, mesurées sur le MP4

Méthode (`outils/lisible.py`) : images lues une à une ; dans la zone de chaque texte, point orange masqué, on cherche la
plus longue suite d'images IMMOBILES (écart < 0,8 niveau d'une image à l'autre) qui porte le texte entier.

| texte | lisible mesuré sur le MP4 (s) | minimum (s) | règle | respectée |
|---|---|---|---|---|
| Accroche « 4,8 étoiles. 44 avis. » | 1.93 | 1.60 | ≥ 1,6 s, lisible image 0 | oui |
| « Le salon d’en face : 4,6 et 318 avis. » | 2.90 | 2.40 | 0,25 s/mot + 0,6 | oui |
| « Devinez qui on choisit. » | 1.80 | 1.60 | 0,25 s/mot + 0,6 | oui |
| « Vos clientes sont ravies. » | 3.33 | 1.60 | 0,25 s/mot + 0,6 | oui |
| « Elles oublient de le dire. » | 2.03 | 1.85 | 0,25 s/mot + 0,6 | oui |
| « À l’encaissement, son numéro. » | 3.37 | 1.60 | 0,25 s/mot + 0,6 | oui |
| « C’est noté : le SMS partira aujourd’hui à 12:42. » | 1.30 | 1.20 | 1,2 s | oui |
| « Deux heures plus tard, toujours impeccable : » | 5.43 | 2.10 | 0,25 s/mot + 0,6 | oui |
| SMS : bulle entière → le point touche le lien | 1.33 | 1.20 | toucher 1,6-1,8 s après l'ARRIVÉE (bulle entière 0,38 s après) | oui |
| Chiffre final 79 | 1.73 | 1.60 | 1,6 s | oui |
| « en 2 mois. » | 1.80 | 1.55 | 1,6 s (entrée en fondu comprise : 1,55 lisible) | oui |
| Prix + adresse (fin) | 2.60 | 2.50 | 2,5 s, son jusqu'au bout | oui |

Phrases au-delà du maximum de 2,4 s : « Vos clientes sont ravies. » (3.33 s, la 2e ligne la rejoint et le salon bouge :
la cliente part, la caméra glisse), « À l’encaissement, … » (3.37 s, pendant la vraie saisie puis « C’est noté »),
« Deux heures plus tard, … » (5.43 s, au-dessus de l'horloge puis de l'iPhone), « Le salon d’en face : 4,6 et 318 avis. » (2.90 s,
la 3e ligne et l'échange des fiches arrivent) : la phrase y sert de légende à une image qui change, jamais d'attente.


Scène iPhone entière (arrivée → sortie) : 5.00 s (5-6 s : oui). Le point
prend son élan 0,7 s après l'arrivée de la bulle (un petit bond : l'écran n'est jamais figé) et touche le lien
1.70 s après l'arrivée (règle 1,6-1,8 s : oui).

Plus longue suite d'images immobiles du film (mesurée sur tout le MP4) : **1.40 s**, finie à
12.80 s (règle ≤ 1,5 s : oui). La fin vit : le point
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

1. **Objets faux ?** Fauteuil de coiffure à pompe (dossier, assise, accoudoir, vérin, pédale, socle), console murale, grand miroir à reflets, cape pliée, miroir à main posé contre la glace. Le sèche-cheveux n'est pas dessiné (pas assez juste en ligne claire de profil) : on l'entend souffler puis se taire. L'iPhone, Messages et la page d'avis sont le gabarit des films Réputation, inchangé.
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

## Ce qui reste faible

Le demi-tour du fauteuil passe par une image presque vide (le fauteuil vu « de face » n'est qu'un trait) : c'est juste en 2D mais un peu abstrait.

**Note : 8/10.**
