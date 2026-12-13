# Ongles Garance (onglerie) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/onglerie.mp4` · 27.10 s · 813 images · MD5 36af3d371c071acf4a96527390d26480
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/onglerie-planche.png` · minutage prévu : `minutage-onglerie.md` · minutage exécuté : `films/onglerie/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.53 | 5.33 | 2.80 s |  | OK |
| Devinez qui on choisit. | 3.77 | 5.37 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.37 | 9.73 | 2.37 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.53 | 12.23 | 1.70 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.43 | 13.70 | 1.27 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 14.67 | 16.83 | 2.17 s |  | OK |
| résultat : chiffre final + en 2 mois. | 21.23 | 23.23 | 2.00 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 24.53 | 27.10 | 2.57 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 15.4 s, entière à 15.73 s ; le doigt touche le lien à 17.1 s, soit **1.7 s après l'arrivée** (1.37 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.33 s (à 8.40 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS  Peak: -1.5 dBFS .
- Zones Reels/TikTok : `films/onglerie/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/onglerie/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : lampe LED de trois quarts (arche de LED, afficheur « 60 »), allumée à l'entrée du plan puis éteinte franchement à mi-phrase (l'arche et la lumière sur le repose-main s'éteignent), repose-main et serviette, flacons, lime, nuancier de capsules ; dehors, la lueur violette de la lampe derrière le dépoli et les bips du minuteur. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 5,0 », « 4,8 » ; « 5,0 »/« 4,8 » d'un bloc, « 41 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Inès ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.33 s.
7. Faits : 5,0 / 13 avis ; La voisine 4,8 / 212 avis ; SMS mot pour mot (« Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance : https://vokio.fr/a/k7Qm2 ») ; envoi à 19:30 (saisie 2 h avant, avant 20 h) ; compteur 13 → 41, note 5,0 → 5,0 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/onglerie/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Après audit (13/12)

| Point de l'audit | Correction | Vérifié |
|---|---|---|
| C1 SMS figé 2,2 s | toucher 1,6-1,8 s après la bulle (remarque de Florian), lente poussée ×1,00 → ×1,08 vers la bulle, surlignage du lien 2 images avant le disque | toucher 1.7 s après la bulle ; écran figé 0.00 s |
| C2 intérieur figé 2,6 s | phrase tenue ≤ 2,4 s ; la vie du métier, visible, à mi-phrase | phrase 3 : 2.37 s ; plus longue image figée : 1.33 s |
| C3 durée 28,1-28,5 s | temps morts retirés (voisin, poussée, iPhone, compteur, fin) | 27.10 s |
| C4 voisin : attente puis texte déjà lu | « Devinez » 0,75 s après la voisine ; le caisson du voisin clignote une fois pendant la lecture ; le bloc sort AVANT le retour vers notre boutique | `images/transitions-*.png` |
| C5 compteur : attente puis course | la montée part dès que la ligne apparaît, 1,7 s, accélère puis ralentit | montée 1,7 s (minutage) |
| C6 note après le compte | note inchangée (5,0) ; « en 2 mois. » arrive avec le chiffre final | planche de la bascule |
| C7 résultat sur l'enseigne | le résultat sort 0,36 s AVANT la poussée finale | `images/transitions-*.png` (fin) |
| C8 « C’est noté » minuscule | recadrage ×1,32 sur la ligne, tenue 1,25 s | 33 px ; lisible 1.27 s |
| C9 enseigne voisine hors zone | corps et interlettrage calculés pour tenir dans 740 px | `images/zones.png` |
| C10 même voisin pour tous | une vitrine voisine par métier (vernis, spa à voilages et plantes, salon à fauteuils alignés, barbier avec son poteau, garage à porte sectionnelle) | planche |
| D2 éclair ivoire à la traversée | le verre sablé s'assombrit à l'approche | transitions |
| D3 écharde au bord droit | plateau du comptoir décalé | gros plan |
| D6 fin immobile | le point solaire respire (×1,18, aller-retour) | |
| D4 mention | inchangée, à valider par Florian (pluriel justifié, « captures réelles » ne vaut que pour la saisie) | |
| D5 ponctuation du compteur | « 41 avis » / « en 2 mois. » : une seule phrase sur deux lignes, le point la ferme | |
| Propre au film | flacon coupé au bord gauche du cadre : flacons rapprochés de la lampe, entiers dans le cadre | |

## Note : 7,5/10

Ce qui reste faible :
- la traversée du dépoli garde 2 à 3 images de verre sombre (plus d'éclair ivoire)
- dessin en aplats (pas de textures)
- durée 27,10 s : un peu au-dessus de la cible 25-27 s (+0,10 s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.
