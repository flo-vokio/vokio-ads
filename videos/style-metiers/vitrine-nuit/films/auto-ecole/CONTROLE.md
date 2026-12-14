# Auto-école Belvédère (auto-ecole) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/auto-ecole.mp4` · 27.70 s · 831 images · MD5 96f7087c470a1e80dcf21ea289913f8e
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/auto-ecole-planche.png` · minutage prévu : `minutage-auto-ecole.md` · minutage exécuté : `films/auto-ecole/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.60 | 1.60 s | 1.6 s | OK |
| voisine (2 lignes) | 2.37 | 5.20 | 2.83 s |  | OK |
| Devinez qui on choisit. | 3.63 | 5.23 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.53 | 9.73 | 2.20 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.40 | 12.03 | 1.63 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.80 | 14.00 | 1.20 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.70 | 18.10 | 2.40 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.13 | 23.77 | 1.63 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.00 | 27.70 | 2.70 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.53 s, entière à 16.9 s ; le doigt touche le lien à 18.23 s, soit **1.7 s après l'arrivée** (1.33 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.13 s (à 12.87 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Vitesses MESURÉES SUR LES IMAGES DU MP4 (`outils/vitesse_mp4.py`, 15/12)

Corrélation de phase (translation) et Fourier-Mellin (échelle) entre images consécutives, image entière. Plafonds : **110 px par image** (référence : la montée de l'iPhone, jugée bonne ; seules une entrée ou une sortie de cadre peuvent dépasser) et **≈ 3 % d'échelle par image** pour le recul de sortie (médiane ≤ 3 %/i ; au plus 3 images au-dessus de 3,5 %/i, au passage de la vitre). « Uniformes » : images à plus de 90 % unies (aplat gris).

| Mouvement | Durée | Bouge pendant | Vitesse max (px/i) | Zoom max · médian (%/i) | Images à plus de 3,5 %/i | Départ (px/i · %/i) | Images uniformes | Plafond |
|---|---|---|---|---|---|---|---|---|
| panoramique vers le voisin | 0.60 s | 0.60 s | 62 | 0.8 · 0.1 | 0 | 16 · 0.1 | 0 | OK |
| retour vers la boutique | 0.60 s | 0.60 s | 62 | 0.2 · 0.1 | 0 | 13 · 0.1 | 0 | OK |
| poussée à travers la vitrine | 1.50 s | 1.50 s | 22 | 12.8 · 3.3 | 22 | 1 · 0.8 | 0 | OK |
| montée de la tablette | 0.80 s | 0.80 s | 98 | 0.6 · 0.1 | 0 | 4 · 0.1 | 0 | OK |
| recadrage « C’est noté » | 0.60 s | 0.60 s | 12 | 2.6 · 1.6 | 0 | 3 · 0.6 | 0 | OK |
| sortie de la tablette (sortie de cadre) | 0.70 s | 0.70 s | 120 | 0.4 · 0.0 | 0 | 18 · 0.0 | 0 | sortie/entrée de cadre |
| SORTIE : recul de la caméra | 1.10 s | 1.10 s | 14 | 2.8 · 1.4 | 0 | 1 · 0.0 | 0 | OK |
| montée de l'iPhone (entrée de cadre) | 0.70 s | 0.70 s | 106 | 0.3 · 0.0 | 0 | 0 · 0.0 | 0 | sortie/entrée de cadre |
| descente de l'iPhone (sortie de cadre) | 0.60 s | 0.60 s | 126 | 1.4 · 0.0 | 0 | 41 · 0.0 | 0 | sortie/entrée de cadre |
| poussée finale dans l'ampoule | 0.57 s | 0.57 s | 31 | 15.1 · 7.0 | 13 | 4 · 0.8 | 0 | OK |
| carte de fin | 2.50 s | 2.20 s | 1 | 0.1 · 0.0 | 0 | 1 · 0.0 | 0 | OK |

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS Peak: -1.4 dBFS  .
- Zones Reels/TikTok : `films/auto-ecole/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/auto-ecole/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : salle de code : grand écran (question, puis « série terminée »), affiche de signalisation, horloge, chaises bleues dont deux à tablette ; vitrine claire, forfaits affichés, agrément préfectoral (numéro fictif) sur la porte ; devant, la voiture-école blanche et son panneau de toit lumineux (vraie source), feux et clignotant à l'événement ; dedans, l'écran passe en veille. Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,7 », « 4,5 » ; « 5,0 »/« 4,8 » d'un bloc, « 58 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Lucas ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.13 s.
7. Faits : 4,7 / 30 avis ; L’auto-école d’en face 4,5 / 171 avis ; SMS mot pour mot (« Bonjour Lucas, merci pour votre visite. Votre avis compte beaucoup pour Auto-école Belvédère : https://vokio.fr/a/b8Ln4 ») ; envoi à 19:30 (saisie 2 h avant, avant 20 h) ; compteur 30 → 58, note 4,7 → 4,8 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/auto-ecole/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Auto-audit (BRIEF-METIERS-2)

- objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)
- rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus
- voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source
- vie : l'écran du code passe en veille ; dehors, phares et clignotant de la voiture-école (portière, tic-tac)
- voiture-école garée de profil le long du trottoir, entière (x ≈ 210-927) au plan de rue élargi (z_rue −700, poussée 1,2 s) ; partie pendant la sortie, revenue au résultat
- saisie 17:30, SMS 19:30 (nuit en décembre)

## Note : 7/10

Ce qui reste faible :
- plan de rue plus large (voiture entière) : la boutique est plus petite que dans les autres films
- simulateur du voisin petit à l'écran
- durée 27,70 s : un peu au-dessus de la cible 25-27 s (+0,70 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
