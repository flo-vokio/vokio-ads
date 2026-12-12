# Nature morte · onglerie · auto-audit (12/12/2026, BRIEF-METIERS.md)

Film : `/root/vokio-uploads/videos/style-metiers/nature-morte/onglerie.mp4` (26,7 s) · planche `/root/vokio-uploads/videos/style-metiers/nature-morte/onglerie-planche.png` · preuves `/root/vokio-uploads/videos/style-metiers/nature-morte/controle-onglerie/`
(zones-1/2.png, transitions.png, lisible.md, gestes.txt, sonie.txt, flashs.txt, images-vides.txt). Le film a été rendu
depuis la dernière version de la source : `films/onglerie/index.html` est identique à la sortie actuelle de `outils/serie.py`. Minutage prévu : `minutage-onglerie.md`.

## Durées lisibles MESURÉES sur le MP4 (outils/mesure_lisible.py)
| Moment | Mesuré (s) | Règle | OK |
|---|---|---|---|
| Accroche (fiche A) lisible dès l'image 0, seule jusqu'à l'arrivée de la fiche voisine | 1,67 | ≥ 1,6 s | oui |
| Fiche du concurrent immobile | 2,53 | ≥ 0,25 × mots + 0,6 | oui |
| Légende devinez immobile (à partir de 4.10 s) | 1,83 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende ravies (1re ligne) immobile (à partir de 6.87 s) | 3,50 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende oublient (2e ligne) immobile (à partir de 8.40 s) | 1,97 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende caisse immobile (à partir de 11.17 s) | 3,03 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende légende du SMS immobile (à partir de 14.90 s) | 4,13 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende « En 2 mois : » immobile (à partir de 19.67 s) | 3,50 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| « C’est noté » lisible (apparition → la carte est soulevée) | 1,30 | 1,2 s | oui |
| SMS : bulle à 15.0 s ; le doigt part à 16.167 s (+1.17 s) | 1,17 | le doigt part dès +1,2 s | oui |
| SMS : le doigt touche le lien à 17.267 s | 2,27 | toucher entre +2,2 et +2,5 s | oui |
| Scène iPhone entière (arrivée → sortie du cadre) | 5,14 | 5 à 6 s | oui |
| Chiffre final + « En 2 mois : » tenus | 1,70 | 1,6 s | oui |
| Montée du compteur | 1,60 | 1,5 à 2 s | oui |
| Fin (wordmark, prix, adresse) immobile jusqu'à la dernière image (à partir de 23.93 s) | 2,77 | 2,5 s | oui |

## Grille « ça fait IA ? »
1. **Formes** : nuancier de capsules en éventail, flacon de la couleur choisie ; décor : lime, disques de coton. Chaque objet a été regardé seul et en grand (`outils/apercu_objets.py`) avant d'être gardé ; aucun ne forme de visage. iPhone, Messages, page d'avis : gabarit des films Réputation, inchangé.
2. **Dégradés, néons, particules** : aucun ; seul dégradé, le halo solaire de la fin.
3. **Trois éléments au plus** : légende + deux objets au poste, légende + carte + ticket à la caisse, légende + iPhone, légende + fiche. Le décor du bas reste fixe, sous la zone du message, et ne demande pas l'attention.
4. **Typographie** : espace fine avant « : », apostrophes ’, aucun « — ». Mono en capitales : seulement les libellés de l'app (vraie capture).
5. **Texte coupé, débordement** : lignes des fiches ajustées à leur largeur ; tout le message reste dans x 100-940, y 270-1248 (`zones-1/2.png`), sauf le bas de l'iPhone et la mention, comme dans les films Réputation.
6. **Transitions regardées image par image** (`transitions.png`, une image sur deux, 9 fenêtres) : sortie de la fiche voisine (5 positions vers la droite), deux panoramiques, gestes A et B du poste, caisse → iPhone, appui sur la 5e étoile (cascade 0,2 s), iPhone → fiche, fiche → fin. Aucun chevauchement de légendes, aucun saut d'une image.
   **Mouvement** : poses et reprises à pas avec dépassement et ombre qui se resserre, caméra en power3.inOut. Flashs : aucun. Zone du message vide : aucune.
7. **Cohérence** :
   - Accroche 5,0 étoiles. 13 avis., concurrent Nail Studio Lys 4,8 et 212 avis.
   - Prénom tapé « Inès ». Le champ prénom est vide, sans texte d'exemple, pendant la frappe du numéro ; l'état envoyé garde le numéro et le prénom.
   - Ticket à 10:42, « C’est noté : … aujourd’hui à 12:42. », SMS reçu à 12:42.
   - SMS exact : « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance : https://vokio.fr/a/k7Qm2 »
   - Compteur 13 → 41, note finale 5,0 : les nouveaux avis sont des 5 étoiles, et la note bascule quand l'arrondi change.
   - Prix « Dès 19,99 € par mois », vokio.fr/avis, mention « Établissements fictifs ». Les noms de l'établissement et du concurrent sont absents de la liste de prospection (3 600 noms vérifiés).
8. **Son** : musique lit-1 (déjà payée), saut en arrière de 2 mesures pour que l'accord final précède le wordmark ; bruitages du cache ou synthétisés, **0 crédit**. Musique baissée de 5 dB sous chaque geste ; 74 gestes, 0 sous le seuil (`gestes.txt`). Sonie : Input Integrated:    -14.1 LUFS ; Input True Peak:      -1.3 dBTP.

## Note : 7/10
Ce qui reste faible :
- la fermeture de l'éventail dit « fin de la pose » de façon un peu abstraite
- décor du bas identique sur les plans de fiches
