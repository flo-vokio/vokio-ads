# Auto-école Belvédère (auto-ecole) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/auto-ecole.mp4` · 27.63 s · 829 images · MD5 f5089707887e9fbe222757fc75038354
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/auto-ecole-planche.png` · minutage prévu : `minutage-auto-ecole.md` · minutage exécuté : `films/auto-ecole/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.50 | 5.37 | 2.87 s |  | OK |
| Devinez qui on choisit. | 3.77 | 5.37 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.50 | 9.90 | 2.40 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.57 | 12.20 | 1.63 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.97 | 14.27 | 1.30 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.50 | 17.90 | 2.40 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.10 | 23.73 | 1.63 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.13 | 27.63 | 2.50 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.47 s, entière à 16.63 s ; le doigt touche le lien à 18.2 s, soit **1.73 s après l'arrivée** (1.57 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.30 s (à 8.57 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Vitesses des mouvements (BRIEF-METIERS-2 § A, `outils/vitesse.py`)

Plafond commun : **193 px par image** (déplacement maximal d'un repère fixe du cadre, 30 i/s, 1080 × 1920) ; référence = le panoramique vers le voisin de la série v1 (193 px/i), jugé bon. La traversée de la vitre (caméra à moins de 250 de la façade) est exclue et comptée à part ; pour la poussée finale, la mesure s'arrête quand la lumière remplit le cadre.

| Mouvement | Durée | Vitesse max (px/i) | Zoom max (%/i) | Départ (px/i) | v1 : durée · vitesse max | Plafond |
|---|---|---|---|---|---|---|
| panoramique vers le voisin | 0.60 s | 107 | 0.1 | 19 | — | OK |
| retour vers la boutique | 0.60 s | 106 | 0.3 | 26 | — | OK |
| poussée à travers la vitrine | 1.15 s | 170 | 17.0 | 17 | — | OK |
| montée de la tablette | 0.60 s | 130 | 0.0 | 92 | — | OK |
| recadrage « C’est noté » | 0.60 s | 22 | 2.4 | 4 | — | OK |
| sortie de la tablette | 0.60 s | 152 | 0.0 | 42 | — | OK |
| SORTIE de la boutique (recul jusqu'à la rue) | 1.10 s | 188 | 17.6 | 8 | — | OK |
| montée de l'iPhone | 0.70 s | 108 | 0.0 | 75 | — | OK |
| approche de la bulle | 1.40 s | 2 | 0.3 | 0 | — | OK |
| descente de l'iPhone | 0.60 s | 126 | 0.0 | 24 | — | OK |
| poussée finale dans l'ampoule | 0.57 s | 174 | 15.2 | 20 | — | OK |

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS  Peak: -1.5 dBFS .
- Zones Reels/TikTok : `films/auto-ecole/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/auto-ecole/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : salle de code : grand écran (question, puis « série terminée »), affiche de signalisation, horloge, chaises bleues dont deux à tablette ; vitrine claire, forfaits affichés, agrément préfectoral (numéro fictif) sur la porte ; devant, la voiture-école blanche et son panneau de toit lumineux (vraie source), feux et clignotant à l'événement ; dedans, l'écran passe en veille. Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,7 », « 4,5 » ; « 5,0 »/« 4,8 » d'un bloc, « 58 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Lucas ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.30 s.
7. Faits : 4,7 / 30 avis ; L’auto-école d’en face 4,5 / 171 avis ; SMS mot pour mot (« Bonjour Lucas, merci pour votre visite. Votre avis compte beaucoup pour Auto-école Belvédère : https://vokio.fr/a/b8Ln4 ») ; envoi à 19:30 (saisie 2 h avant, avant 20 h) ; compteur 30 → 58, note 4,7 → 4,8 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/auto-ecole/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Auto-audit (BRIEF-METIERS-2)

- objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)
- rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus
- voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source
- vie : l'écran du code passe en veille ; dehors, phares et clignotant de la voiture-école (portière, tic-tac)
- la voiture-école est garée de face devant la porte, entière à l'événement, hors de l'axe de la caméra (109 px à la sortie), la vitrine du voisin reste dégagée
- saisie 17:30, SMS 19:30 (nuit en décembre)

## Note : 7/10

Ce qui reste faible :
- voiture-école vue de face (convention : sa longueur n'est pas représentée)
- au recul de sortie, son rétroviseur passe une fraction de seconde au bord droit du cadre
- durée 27,63 s : un peu au-dessus de la cible 25-27 s (+0,63 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
