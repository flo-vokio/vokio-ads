# Le Tilleul (restaurant) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/restaurant.mp4` · 27.77 s · 833 images · MD5 225a8b1250255c223942f0589e646c2a
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/restaurant-planche.png` · minutage prévu : `minutage-restaurant.md` · minutage exécuté : `films/restaurant/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.43 | 5.40 | 2.97 s |  | OK |
| Devinez qui on choisit. | 3.80 | 5.43 | 1.63 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.53 | 9.87 | 2.33 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.57 | 12.23 | 1.67 s | 1.6 s | OK |
| C’est noté (ligne verte) | 13.00 | 14.30 | 1.30 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.47 | 17.37 | 1.90 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.27 | 23.87 | 1.60 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.27 | 27.77 | 2.50 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.5 s, entière à 16.67 s ; le doigt touche le lien à 18.23 s, soit **1.73 s après l'arrivée** (1.57 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.20 s (à 13.07 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Vitesses des mouvements (BRIEF-METIERS-2 § A, `outils/vitesse.py`)

Plafond commun : **193 px par image** (déplacement maximal d'un repère fixe du cadre, 30 i/s, 1080 × 1920) ; référence = le panoramique vers le voisin de la série v1 (193 px/i), jugé bon. La traversée de la vitre (caméra à moins de 250 de la façade) est exclue et comptée à part ; pour la poussée finale, la mesure s'arrête quand la lumière remplit le cadre.

| Mouvement | Durée | Vitesse max (px/i) | Zoom max (%/i) | Départ (px/i) | v1 : durée · vitesse max | Plafond |
|---|---|---|---|---|---|---|
| panoramique vers le voisin | 0.60 s | 107 | 0.1 | 19 | — | OK |
| retour vers la boutique | 0.60 s | 106 | 0.3 | 35 | — | OK |
| poussée à travers la vitrine | 1.15 s | 181 | 18.0 | 13 | — | OK |
| montée de la tablette | 0.60 s | 130 | 0.0 | 92 | — | OK |
| recadrage « C’est noté » | 0.60 s | 22 | 2.4 | 4 | — | OK |
| sortie de la tablette | 0.60 s | 152 | 0.0 | 45 | — | OK |
| SORTIE de la boutique (recul jusqu'à la rue) | 1.10 s | 186 | 17.4 | 9 | — | OK |
| montée de l'iPhone | 0.70 s | 108 | 0.0 | 76 | — | OK |
| approche de la bulle | 1.40 s | 2 | 0.3 | 0 | — | OK |
| descente de l'iPhone | 0.60 s | 126 | 0.0 | 26 | — | OK |
| poussée finale dans l'ampoule | 0.57 s | 177 | 15.4 | 22 | — | OK |

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.1 LUFS  Peak: -1.4 dBFS .
- Zones Reels/TikTok : `films/restaurant/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/restaurant/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : salle de bistrot : ardoise du jour (cadre chêne, liseuse en laiton, quatre plats et leurs prix), table de l'addition au premier plan (nappe, lampe sans fil, coupelle inox et ticket plié), table dressée (carafe, verres), chaises bistrot retournées sur une table de marbre, porte de cuisine à hublot, carreaux de ciment ; dehors, le néon « OUVERT » grésille et s'éteint ; dedans, les lampes s'éteignent une à une. Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,2 », « 4,6 » ; « 5,0 »/« 4,8 » d'un bloc, « 255 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Camille ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.20 s.
7. Faits : 4,2 / 207 avis ; Le restaurant d’à côté 4,6 / None avis ; SMS mot pour mot (« Bonjour Camille, merci pour votre visite. Votre avis compte beaucoup pour Le Tilleul : https://vokio.fr/a/c7Mv1 ») ; envoi à 10:00 (saisie 2 h avant, avant 20 h) ; compteur 207 → 255, note 4,2 → 4,4 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/restaurant/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Auto-audit (BRIEF-METIERS-2)

- objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)
- rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus
- voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source
- parquet de bistrot sombre (le damier est retiré) ; « Devinez où l’on réserve. » tenue 0,05 s de plus (ligne plus longue)
- la NOTE porte le film : accroche 4,2, deux bascules pendant la montée (4,3 au 221e avis, 4,4 au 255e), compteur 1,9 s plus linéaire (aucune valeur sautée)
- addition à 21:40 : « C’est noté : le SMS partira demain à 10:00. » (état fabriqué comme pour Réputation n° 4), « Le lendemain, à 10 h : »
- vie : les lampes de table s'éteignent une à une (8,4 / 8,8 / 9,3 s), trois clics ; dehors, le néon « OUVERT » grésille et s'éteint

## Note : 7,5/10

Ce qui reste faible :
- chaises retournées sombres, lues sans plus
- bouteilles du voisin un peu régulières
- durée 27,77 s : un peu au-dessus de la cible 25-27 s (+0,77 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
