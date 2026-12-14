# Optique Lumen (opticien) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/opticien.mp4` · 27.63 s · 829 images · MD5 c15aa6ed1d211670c6842be49f9e24e8
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/opticien-planche.png` · minutage prévu : `minutage-opticien.md` · minutage exécuté : `films/opticien/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.53 | 5.33 | 2.80 s |  | OK |
| Devinez qui on choisit. | 3.77 | 5.37 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.50 | 9.90 | 2.40 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.57 | 12.20 | 1.63 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.97 | 14.27 | 1.30 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.47 | 17.90 | 2.43 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.07 | 23.73 | 1.67 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.13 | 27.63 | 2.50 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.47 s, entière à 16.63 s ; le doigt touche le lien à 18.2 s, soit **1.73 s après l'arrivée** (1.57 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.20 s (à 13.03 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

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
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS  Peak: -1.4 dBFS .
- Zones Reels/TikTok : `films/opticien/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/opticien/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : trois pans de murs de montures (laque, chêne clair, étagères de verre, montures variées lisibles : verres, pont, branches) éclairés par réglettes, qui s'éteignent par pans ; miroir ovale sur pied ; tourniquet de solaires qui finit de tourner ; colonne lumineuse « SOLAIRES » en vitrine ; « tiers payant · mutuelles » sur la porte. Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,9 », « 4,7 » ; « 5,0 »/« 4,8 » d'un bloc, « 64 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Marc ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.20 s.
7. Faits : 4,9 / 38 avis ; L’opticien d’en face 4,7 / 279 avis ; SMS mot pour mot (« Bonjour Marc, merci pour votre visite. Votre avis compte beaucoup pour Optique Lumen : https://vokio.fr/a/w2Jy5 ») ; envoi à 18:15 (saisie 2 h avant, avant 20 h) ; compteur 38 → 64, note 4,9 → 4,9 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/opticien/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Auto-audit (BRIEF-METIERS-2)

- objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)
- rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus
- voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source
- vie : les trois pans de montures s'éteignent l'un après l'autre (trois clics) ; dehors, la colonne « SOLAIRES » s'éteint ; étui qui se ferme sur « À la remise des lunettes »
- note 4,9 inchangée, compteur 38 → 64

## Note : 7,5/10

Ce qui reste faible :
- pans éteints encore lisibles en gris (les suspensions restent allumées)
- reflet du miroir schématique
- la saisie a lieu en journée selon le brief (16:15 → 18:15), le film reste « de nuit » : seules l'heure du SMS et l'iPhone la disent
- durée 27,63 s : un peu au-dessus de la cible 25-27 s (+0,63 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
