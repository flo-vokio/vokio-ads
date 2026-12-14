# Optique Lumen (opticien) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/opticien.mp4` · 27.50 s · 825 images · MD5 464d0e4b9320ca8622dda2204587aa69
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/opticien-planche.png` · minutage prévu : `minutage-opticien.md` · minutage exécuté : `films/opticien/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.60 | 1.60 s | 1.6 s | OK |
| voisine (2 lignes) | 2.37 | 5.20 | 2.83 s |  | OK |
| Devinez qui on choisit. | 3.63 | 5.23 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.33 | 9.53 | 2.20 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.23 | 11.87 | 1.63 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.60 | 13.83 | 1.23 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.47 | 17.90 | 2.43 s |  | OK |
| résultat : chiffre final + en 2 mois. | 21.93 | 23.60 | 1.67 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 24.80 | 27.50 | 2.70 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.33 s, entière à 16.73 s ; le doigt touche le lien à 18.03 s, soit **1.7 s après l'arrivée** (1.3 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.13 s (à 12.67 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Vitesses MESURÉES SUR LES IMAGES DU MP4 (`outils/vitesse_mp4.py`, 15/12)

Corrélation de phase (translation) et Fourier-Mellin (échelle) entre images consécutives, image entière. Plafonds : **110 px par image** (référence : la montée de l'iPhone, jugée bonne ; seules une entrée ou une sortie de cadre peuvent dépasser) et **≈ 3 % d'échelle par image** pour le recul de sortie (médiane ≤ 3 %/i ; au plus 3 images au-dessus de 3,5 %/i, au passage de la vitre). « Uniformes » : images à plus de 90 % unies (aplat gris).

| Mouvement | Durée | Bouge pendant | Vitesse max (px/i) | Zoom max · médian (%/i) | Images à plus de 3,5 %/i | Départ (px/i · %/i) | Images uniformes | Plafond |
|---|---|---|---|---|---|---|---|---|
| panoramique vers le voisin | 0.60 s | 0.60 s | 106 | 0.3 · 0.0 | 0 | 15 · 0.0 | 0 | OK |
| retour vers la boutique | 0.60 s | 0.60 s | 105 | 0.3 · 0.0 | 0 | 17 · 0.0 | 0 | OK |
| poussée à travers la vitrine | 1.30 s | 1.30 s | 24 | 9.2 · 3.1 | 17 | 0 · 1.2 | 0 | OK |
| montée de la tablette | 0.80 s | 0.83 s | 98 | 1.2 · 0.1 | 0 | 3 · 0.1 | 0 | OK |
| recadrage « C’est noté » | 0.60 s | 0.60 s | 12 | 2.6 · 1.6 | 0 | 3 · 0.5 | 0 | OK |
| sortie de la tablette (sortie de cadre) | 0.70 s | 0.70 s | 120 | 2.1 · 0.0 | 0 | 13 · 0.0 | 0 | sortie/entrée de cadre |
| SORTIE : recul de la caméra | 1.10 s | 1.10 s | 20 | 3.2 · 3.0 | 0 | 1 · 0.0 | 0 | OK |
| montée de l'iPhone (entrée de cadre) | 0.70 s | 0.70 s | 108 | 0.3 · 0.0 | 0 | 0 · 0.0 | 0 | sortie/entrée de cadre |
| descente de l'iPhone (sortie de cadre) | 0.60 s | 0.60 s | 126 | 0.8 · 0.0 | 0 | 35 · 0.0 | 0 | sortie/entrée de cadre |
| poussée finale dans l'ampoule | 0.57 s | 0.57 s | 26 | 9.3 · 5.5 | 14 | 7 · 1.9 | 0 | OK |
| carte de fin | 2.50 s | 2.27 s | 1 | 0.1 · 0.0 | 0 | 0 · 0.0 | 0 | OK |

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS Peak: -1.5 dBFS  .
- Zones Reels/TikTok : `films/opticien/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/opticien/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : trois pans de murs de montures (laque, chêne clair, étagères de verre, montures variées lisibles : verres, pont, branches) éclairés par réglettes, qui s'éteignent par pans ; miroir ovale sur pied ; tourniquet de solaires qui finit de tourner ; colonne lumineuse « SOLAIRES » en vitrine ; « tiers payant · mutuelles » sur la porte. Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,9 », « 4,7 » ; « 5,0 »/« 4,8 » d'un bloc, « 64 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Marc ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.13 s.
7. Faits : 4,9 / 38 avis ; L’opticien d’en face 4,7 / 279 avis ; SMS mot pour mot (« Bonjour Marc, merci pour votre visite. Votre avis compte beaucoup pour Optique Lumen : https://vokio.fr/a/w2Jy5 ») ; envoi à 19:50 (saisie 2 h avant, avant 20 h) ; compteur 38 → 64, note 4,9 → 4,9 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/opticien/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Auto-audit (BRIEF-METIERS-2)

- objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)
- rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus
- voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source
- pans éteints dans le noir ; vitrine claire (murs de montures vus de la rue) ; miroir qui reflète la vitrine et la rue ; saisie 17:50, SMS 19:50
- vie : les trois pans de montures s'éteignent l'un après l'autre (trois clics) ; dehors, la colonne « SOLAIRES » s'éteint ; étui qui se ferme sur « À la remise des lunettes »
- note 4,9 inchangée, compteur 38 → 64

## Note : 7,5/10

Ce qui reste faible :
- reflet du miroir simple
- montures du voisin petites vues de la rue
- durée 27,50 s : un peu au-dessus de la cible 25-27 s (+0,50 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
