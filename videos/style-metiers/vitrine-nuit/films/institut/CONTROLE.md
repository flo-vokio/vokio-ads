# Institut Soline (institut) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/institut.mp4` · 26.83 s · 805 images · MD5 b3bd4b83b2a7314d55f556c378f27b78
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/institut-planche.png` · minutage prévu : `minutage-institut.md` · minutage exécuté : `films/institut/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.53 | 5.33 | 2.80 s |  | OK |
| Devinez qui on choisit. | 3.77 | 5.37 | 1.60 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.37 | 9.73 | 2.37 s | ≤ 2,4 s | OK |
| phrase 4 (2 lignes) | 10.43 | 12.17 | 1.73 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.63 | 13.93 | 1.30 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 14.93 | 17.33 | 2.40 s |  | OK |
| résultat : chiffre final + en 2 mois. | 21.20 | 22.97 | 1.77 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 24.27 | 26.83 | 2.57 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 15.6 s, entière à 15.97 s ; le doigt touche le lien à 17.3 s, soit **1.7 s après l'arrivée** (1.33 s de lecture de la bulle entière) : OK (règle de Florian : 1,6 à 1,8 s).

**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus longue dure 1.23 s (à 12.70 s). **Écran du SMS figé avant le toucher** : 0.00 s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de 33 px (des ascendantes aux descendantes) après recadrage ×1,32.

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.2 LUFS  Peak: -1.5 dBFS .
- Zones Reels/TikTok : `films/institut/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/institut/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : table de soin vue par son pied (drap, serviette pliée, têtière), tabouret avec bougie en pot (vraie source, soufflée pendant le plan) et flacon pompe, étagère de flacons et serviettes roulées, rideau de cabine ; dehors, la lampe tamisée remonte quand le bol chantant marque la fin du soin. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 5,0 », « 4,7 » ; « 5,0 »/« 4,8 » d'un bloc, « 48 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Mélanie ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; plus longue image figée mesurée : 1.23 s.
7. Faits : 5,0 / 20 avis ; La voisine 4,7 / 186 avis ; SMS mot pour mot (« Bonjour Mélanie, merci pour votre visite. Votre avis compte beaucoup pour Institut Soline : https://vokio.fr/a/r4Vt8 ») ; envoi à 19:10 (saisie 2 h avant, avant 20 h) ; compteur 20 → 48, note 5,0 → 5,0 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/institut/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Après audit (13/12)

| Point de l'audit | Correction | Vérifié |
|---|---|---|
| C1 SMS figé 2,2 s | toucher 1,6-1,8 s après la bulle (remarque de Florian), lente poussée ×1,00 → ×1,08 vers la bulle, surlignage du lien 2 images avant le disque | toucher 1.7 s après la bulle ; écran figé 0.00 s |
| C2 intérieur figé 2,6 s | phrase tenue ≤ 2,4 s ; la vie du métier, visible, à mi-phrase | phrase 3 : 2.37 s ; plus longue image figée : 1.23 s |
| C3 durée 28,1-28,5 s | temps morts retirés (voisin, poussée, iPhone, compteur, fin) | 26.83 s |
| C4 voisin : attente puis texte déjà lu | « Devinez » 0,75 s après la voisine ; le caisson du voisin clignote une fois pendant la lecture ; le bloc sort AVANT le retour vers notre boutique | `images/transitions-*.png` |
| C5 compteur : attente puis course | la montée part dès que la ligne apparaît ; contre-audit : 1,8 s, courbe moitié linéaire moitié sinus (moins plate aux bouts), < 1 avis par image | chiffres qui changent pendant 1.67 s, aucune valeur sautée |
| C6 note après le compte | note inchangée (5,0) ; « en 2 mois. » arrive avec le chiffre final | planche de la bascule |
| C7 résultat sur l'enseigne | le résultat sort 0,36 s AVANT la poussée finale | `images/transitions-*.png` (fin) |
| C8 « C’est noté » minuscule | recadrage ×1,32 sur la ligne, tenue 1,25 s | 33 px ; lisible 1.3 s |
| C9 enseigne voisine hors zone | corps et interlettrage calculés pour tenir dans 740 px | `images/zones.png` |
| C10 même voisin pour tous | une vitrine voisine par métier (vernis, spa à voilages et plantes, salon à fauteuils alignés, barbier avec son poteau, garage à porte sectionnelle) | planche |
| D2 éclair ivoire à la traversée | le verre sablé s'assombrit à l'approche | transitions |
| D3 écharde au bord droit | plateau du comptoir décalé | gros plan |
| D6 fin immobile | le point solaire respire (×1,18, aller-retour) | |
| D4 mention | inchangée (décision : déjà utilisée dans les films Réputation) | |
| D5 ponctuation du compteur | « 41 avis » / « en 2 mois. » : une seule phrase sur deux lignes, le point la ferme | |
| Propre au film | mention dédoublée une image à 15,0 s : elle s'efface désormais 0,3 s AVANT l'iPhone (aucun fondu croisé avec lui) | |

## Contre-audit (13/12)

| Point | Correction | Vérifié |
|---|---|---|
| N1/N4 phrase 4 recouverte par la tablette (fantôme au-dessus) | elle entre avec la tablette et sort en 0,25 s, finie AVANT le recadrage (12.33 s < 12.35 s) ; la frappe démarre au besoin un peu plus tard pour qu'elle reste lisible | phrase 4 : 1.73 s ; images autour du recadrage |
| N2 montée visible 1,1-1,2 s | voir C5 | 1.67 s |
| Durée ≤ 27,0 s | « en 2 mois. » se révèle pendant que le compteur ralentit, tenue 1,7 s | 26.83 s ; résultat lisible 1.77 s |
| D1 objet avalé par le dépoli | on entre par la partie CLAIRE de la vitre (caméra au-dessus du haut du dépoli), puis on descend une fois dedans : le dépoli glisse vers le bas au lieu de couvrir le nuancier ou le miroir | images de la traversée |
| N5 tablette coupée par le bord droit | recadrage décalé de 40 px vers la gauche : la carte (×1,32 = 1 183 px de large) déborde des deux côtés, la ligne reste dans x 100-940 | `images/zones.png` |

## Note : 7,5/10

Ce qui reste faible :
- le drap de la table reste un aplat clair un peu raide
- rideau de cabine schématique (rayures)
- durée 26,83 s : dans la cible 25-27 s.
