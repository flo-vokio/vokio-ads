# Capucine Coiffure (coiffure) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/coiffure,mp4` · 28.50 s · 855 images · MD5 86576c1fc25c01095cbb8139b5d19263
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/coiffure-planche.png` · minutage prévu : `minutage-coiffure.md` · minutage exécuté : `films/coiffure/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.53 | 6.50 | 3.97 s |  | OK |
| Devinez qui on choisit. | 4.67 | 6.53 | 1.87 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.87 | 10.53 | 2.67 s | 2.4 s | OK |
| phrase 4 (2 lignes) | 11.30 | 13.20 | 1.90 s | 1.6 s | OK |
| C’est noté (ligne verte) | 13.00 | 14.23 | 1.23 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.23 | 17.67 | 2.43 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.90 | 24.80 | 1.90 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.73 | 28.50 | 2.77 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.03 s, entière à 16.4 s ; le doigt touche le lien à 18.43 s, soit **2.4 s après l'arrivée** (2.03 s de lecture de la bulle entière) : OK (règle 2,2 à 2,5 s).

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.0 LUFS  Peak: -1.5 dBFS .
- Zones Reels/TikTok : `films/coiffure/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/coiffure/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : poste de coiffage : miroir encadré de deux réglettes LED (vraies sources), tablette avec miroir à main posé, sèche-cheveux, vaporisateur, cape pliée ; fauteuil à pompe vide qui finit de pivoter ; dehors, le sèche-cheveux se tait (son). Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,8 », « 4,6 » ; « 5,0 »/« 4,8 » d'un bloc, « 79 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Sarah ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; aucun plan figé plus de 1,5 s sans changement (détail de sortie du métier à l'intérieur).
7. Faits : 4,8 / 44 avis ; Le salon d’en face 4,6 / 318 avis ; SMS mot pour mot (« Bonjour Sarah, merci pour votre visite. Votre avis compte beaucoup pour Capucine Coiffure : https://vokio.fr/a/p2Hx6 ») ; envoi à 19:40 (saisie 2 h avant, avant 20 h) ; compteur 44 → 79, note 4,8 → 4,9 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/coiffure/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Note : 6,5/10

Ce qui reste faible :
- le miroir à main est petit sur la tablette du fond : détail du métier peu lisible
- le sèche-cheveux n'existe que par le son devant la vitrine
- durée 28,5 s, un peu au-delà des 24-27 s visés : le style vit de ses trajets de caméra (rue, voisin, vitrine, comptoir, rue), chacun déjà ramené à 0,6-0,8 s.
