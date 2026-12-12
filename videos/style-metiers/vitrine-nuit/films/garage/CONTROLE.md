# Garage Ferrand (garage) · Vitrine de nuit · contrôle

Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/garage,mp4` · 28.50 s · 855 images · MD5 68df85fffd1264252f8b5375bbf2aeab
Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/garage-planche.png` · minutage prévu : `minutage-garage.md` · minutage exécuté : `films/garage/minutage.js`

## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)

| Texte | De | À | Lisible | Règle | |
|---|---|---|---|---|---|
| accroche | 0.00 | 1.77 | 1.77 s | 1.6 s | OK |
| voisine (2 lignes) | 2.53 | 6.50 | 3.97 s |  | OK |
| Devinez qui on choisit. | 4.67 | 6.53 | 1.87 s | 1.6 s | OK |
| phrase 3 (2 lignes) | 7.87 | 10.53 | 2.67 s | 2.4 s | OK |
| phrase 4 (2 lignes) | 11.33 | 13.93 | 2.60 s | 1.6 s | OK |
| C’est noté (ligne verte) | 13.00 | 14.23 | 1.23 s | 1.2 s | OK |
| phrase 5 (2 lignes) | 15.27 | 17.93 | 2.67 s |  | OK |
| résultat : chiffre final + en 2 mois. | 22.90 | 24.80 | 1.90 s | 1.6 s | OK |
| fin : wordmark, Réputation, prix, adresse | 25.73 | 28.50 | 2.77 s | 2.5 s | OK |

**SMS** : la bulle arrive (notification) à 16.03 s, entière à 16.4 s ; le doigt touche le lien à 18.43 s, soit **2.4 s après l'arrivée** (2.03 s de lecture de la bulle entière) : OK (règle 2,2 à 2,5 s).

## Contrôles

- Images vides isolées (`flashs.py`) : aucun.
- Sonie / crête (ebur128, MP4 livré) :  I: -14.0 LUFS  Peak: -1.5 dBFS .
- Zones Reels/TikTok : `films/garage/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.
- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/garage/images/transitions-*.png`, regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre garde 2 à 3 images de verre sablé (passage net, sans fondu).

## Grille « ça fait IA ? »

1. Objets : atelier : pont élévateur à deux colonnes vide dont les bras redescendent, panneau à outils, établi, pneus, réglettes suspendues (vraies sources froides) ; comptoir : les clés et leur étiquette cartonnée ; dehors, le rideau métallique descend à la fermeture, la voiture du client démarre et s'éloigne (son seul). Chaque objet a été regardé seul, en grand, sur les captures avant rendu.
2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.
3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.
4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « 4,8 », « 4,5 » ; « 5,0 »/« 4,8 » d'un bloc, « 52 avis » lisible sans « l ».
5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « Karim ») ; enseigne jamais tronquée (la caméra entre et sort dans son axe).
6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; aucun plan figé plus de 1,5 s sans changement (détail de sortie du métier à l'intérieur).
7. Faits : 4,8 / 30 avis ; Le garage d’à côté 4,5 / 264 avis ; SMS mot pour mot (« Bonjour Karim, merci pour votre confiance. Votre avis compte beaucoup pour Garage Ferrand : https://vokio.fr/a/t5Wd7 ») ; envoi à 19:50 (saisie 2 h avant, avant 20 h) ; compteur 30 → 52, note 4,8 → 4,9 (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».
8. Son : un son par geste (journal `films/garage/son/journal-sons.json`), aucun appel payant, musique « lit-1 » sans saut, fondu final ; aucune coupure.

## Note : 6/10

Ce qui reste faible :
- atelier vide et sombre : moins chaleureux que les salons
- la voiture n'est pas montrée (son seul, faute d'une voiture crédible dans ce style)
- durée 28,5 s, un peu au-delà des 24-27 s visés : le style vit de ses trajets de caméra (rue, voisin, vitrine, comptoir, rue), chacun déjà ramené à 0,6-0,8 s.
