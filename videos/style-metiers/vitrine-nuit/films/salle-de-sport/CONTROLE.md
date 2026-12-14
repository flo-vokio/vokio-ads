# Studio Olympe (salle-de-sport) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/salle-de-sport.mp4` · 27.50 s · 825 images · MD5 b9503510d1da0e3c3b85b1a9ea2df73a
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/salle-de-sport-planche.png` · minutage prévu : `minutage-salle-de-sport.md` · minutage exécuté : `films/salle-de-sport/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.60 | 1.60 s | 1.6 s | OK |
| voisine (2 lignes) | 2.37 | 5.20 | 2.83 s |  | OK |
| Devinez qui on choisit. | 3.63 | 5.23 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.33 | 9.53 | 2.20 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.20 | 11.87 | 1.67 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.60 | 13.83 | 1.23 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.43 | 17.57 | 2.13 s |  | OK |
| résultat : chiffre final + en 2 mois. | 21.93 | 23.60 | 1.67 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 24.80 | 27.50 | 2.70 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.33 s, entière à 16.7 s ; le doigt touche le lien à 18.03 s, soit **1.7 s après l'arrivée** (1.33 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.13 s (à 12.67 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Vitesses MESURÉES SUR LES IMAGES DU MP4 (`outils/vitesse_mp4.py`, 15/12)

Corrélation de phase (translation) et Fourier-Mellin (échelle) entre images consécutives, image entière. Plafonds : **110 px par image** (référence : la montée de l'iPhone, jugée bonne ; seules une entrée ou une sortie de cadre peuvent dépasser) et **≈ 3 % d'échelle par image** pour le recul de sortie (médiane ≤ 3 %/i ; au plus 3 images au-dessus de 3,5 %/i, au passage de la vitre). « Uniformes » : images à plus de 90 % unies (aplat gris).

| Mouvement | Durée | Bouge pendant | Vitesse max (px/i) | Zoom max · médian (%/i) | Images à plus de 3,5 %/i | Départ (px/i · %/i) | Images uniformes | Plafond |
|---|---|---|---|---|---|---|---|---|
| panoramique vers le voisin | 0.60 s | 0.60 s | 102 | 0.2 · 0.1 | 0 | 27 · 0.0 | 0 | OK |
| retour vers la boutique | 0.60 s | 0.60 s | 105 | 0.5 · 0.1 | 0 | 0 · 0.0 | 0 | OK |
| poussée à travers la vitrine | 1.30 s | 1.30 s | 101 | 9.2 · 3.0 | 18 | 4 · 1.1 | 0 | OK |
| montée de la tablette | 0.80 s | 0.83 s | 98 | 0.7 · 0.0 | 0 | 3 · 0.1 | 0 | OK |
| recadrage « C’est noté » | 0.60 s | 0.60 s | 12 | 2.6 · 1.6 | 0 | 3 · 0.5 | 0 | OK |
| sortie de la tablette (sortie de cadre) | 0.70 s | 0.70 s | 120 | 0.9 · 0.0 | 0 | 13 · 0.0 | 0 | sortie/entrée de cadre |
| SORTIE : recul de la caméra | 1.10 s | 1.10 s | 10 | 2.4 · 1.5 | 0 | 1 · 0.0 | 0 | OK |
| montée de l'iPhone (entrée de cadre) | 0.70 s | 0.70 s | 108 | 0.4 · 0.0 | 0 | 0 · 0.0 | 0 | sortie/entrée de cadre |
| descente de l'iPhone (sortie de cadre) | 0.60 s | 0.60 s | 126 | 0.9 · 0.0 | 0 | 35 · 0.0 | 0 | sortie/entrée de cadre |
| poussée finale dans l'ampoule | 0.57 s | 0.57 s | 93 | 7.3 · 4.5 | 13 | 12 · 2.1 | 0 | OK |
| carte de fin | 2.50 s | 2.23 s | 1 | 0.1 · 0.0 | 0 | 0 · 0.0 | 0 | OK |

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS  Peak: -1.4 dBFS .
- Zones Reels/TikTok : `films/salle-de-sport/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/salle-de-sport/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : grande baie sans dépoli : trois tapis de course vus de dos (consoles allumées, en veille), rack d'haltères hexagonaux, casiers métalliques, miroir mural, sol caoutchouc ; quatre rangées de réglettes froides qui s'éteignent par rangées ; lecteur de badge à la porte. Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 5,0 », « 4,6 » ; « 5,0 »/« 4,8 » d'un bloc, « 37 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Thomas ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.13 s.
7. Faits : 5,0 / 11 avis ; La salle d’à côté 4,6 / 128 avis ; SMS mot pour mot (« Bonjour Thomas, merci pour votre visite. Votre avis compte beaucoup pour Studio Olympe : https://vokio.fr/a/f3Rz9 ») ; envoi à 19:20 (saisie 2 h avant, avant 20 h) ; compteur 11 → 37, note 5,0 → 5,0 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/salle-de-sport/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Auto-audit (BRIEF-METIERS-2)

- objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)
- rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus
- voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source
- le point solaire de la fin naît de la suspension industrielle de l'entrée, allumée au résultat
- baie sans verre sablé ; vie : trois rangées de néons s'éteignent du fond vers la vitrine (trois claquements) ; dehors, un tapis passe en veille (double bip)
- note 5,0 inchangée, compteur 11 → 37

## Note : 7/10

Ce qui reste faible :
- vélos du voisin petits vus de la rue
- durée 27,50 s : un peu au-dessus de la cible 25-27 s (+0,50 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
