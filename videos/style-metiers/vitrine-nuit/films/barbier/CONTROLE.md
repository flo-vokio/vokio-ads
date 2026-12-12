# Barbier Hélix (barbier) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/barbier,mp4` · 28.20 s · 846 images · MD5 7c4588ee879910bd112c3022fe58ef3f
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/barbier-planche.png` · minutage prévu : `minutage-barbier.md` · minutage exécuté : `films/barbier/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.53 | 6.20 | 3.67 s |  | OK |
| Devinez qui on choisit. | 4.37 | 6.23 | 1.87 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.57 | 10.23 | 2.67 s | 2.4 s | OK |
| phrase 4 (2 lignes) | 11.00 | 12.90 | 1.90 s | 1.6 s | OK |
| C’est noté (ligne verte) | 12.70 | 13.93 | 1.23 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.00 | 17.67 | 2.67 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.60 | 24.50 | 1.90 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.43 | 28.20 | 2.77 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 15.73 s, entière à 16.1 s ; le doigt touche le lien à 18.13 s, soit **2.4 s après l'arrivée** (2.03 s de lecture de la bulle entière) : OK (règle 2,2 à 2,5 s).

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.0 LUFS  Peak: -1.4 dBFS .
- Zones Reels/TikTok : `films/barbier/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/barbier/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : fauteuil de barbier de dos (têtière, dossier capitonné, accoudoirs, repose-pieds), carrelage métro, miroir, tondeuse dont le voyant s'éteint, rasoir pliant, serviettes roulées ; dehors, le poteau tournant éclairé (vraie source qui bouge) et la tondeuse qui s'arrête (son). Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,8 », « 4,7 » ; « 5,0 »/« 4,8 » d'un bloc, « 58 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Yanis ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; aucun plan figé plus de 1,5 s sans changement (détail de sortie du métier à l'intérieur).
7. Faits : 4,8 / 27 avis ; Le voisin 4,7 / 241 avis ; SMS mot pour mot (« Bonjour Yanis, merci pour votre visite. Votre avis compte beaucoup pour Barbier Hélix : https://vokio.fr/a/m9Kc3 ») ; envoi à 19:20 (saisie 2 h avant, avant 20 h) ; compteur 27 → 58, note 4,8 → 4,9 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/barbier/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Note : 7/10

Ce qui reste faible :
- socle et repose-pieds chromés en aplats clairs
- la tondeuse et son voyant sont petits
- durée 28,2 s, un peu au-delà des 24-27 s visés : le style vit de ses trajets de caméra (rue, voisin, vitrine, comptoir, rue), chacun déjà ramené à 0,6-0,8 s.
