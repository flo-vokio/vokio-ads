# Nature morte · garage · auto-audit (12/12/2026, BRIEF-METIERS.md)

Film : `/root/vokio-uploads/videos/style-metiers/nature-morte/garage.mp4` (27,1 s) · planche `/root/vokio-uploads/videos/style-metiers/nature-morte/garage-planche.png` · preuves `/root/vokio-uploads/videos/style-metiers/nature-morte/controle-garage/`
(zones-1/2.png, transitions.png, lisible.md, gestes.txt, sonie.txt, flashs.txt, images-vides.txt). Le film a été rendu
depuis la dernière version de la source : `films/garage/index.html` est identique à la sortie actuelle de `outils/serie.py`. Minutage prévu : `minutage-garage.md`.

## Durées lisibles MESURÉES sur le MP4 (outils/mesure_lisible.py)
| Moment | Mesuré (s) | Règle | OK |
|---|---|---|---|
| Accroche (fiche A) lisible dès l'image 0, seule jusqu'à l'arrivée de la fiche voisine | 1,67 | ≥ 1,6 s | oui |
| Fiche du concurrent immobile | 2,83 | ≥ 0,25 × mots + 0,6 | oui |
| Légende devinez immobile (à partir de 4.40 s) | 1,87 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende ravies (1re ligne) immobile (à partir de 7.20 s) | 3,47 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende oublient (2e ligne) immobile (à partir de 8.73 s) | 1,93 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende caisse immobile (à partir de 11.50 s) | 3,10 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende légende du SMS immobile (à partir de 15.43 s) | 4,00 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende « En 2 mois : » immobile (à partir de 20.03 s) | 3,53 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| « C’est noté » lisible (apparition → la carte est soulevée) | 1,30 | 1,2 s | oui |
| SMS : bulle à 15.4 s ; le doigt part à 16.567 s (+1.17 s) | 1,17 | le doigt part dès +1,2 s | oui |
| SMS : le doigt touche le lien à 17.667 s | 2,27 | toucher entre +2,2 et +2,5 s | oui |
| Scène iPhone entière (arrivée → sortie du cadre) | 5,14 | 5 à 6 s | oui |
| Chiffre final + « En 2 mois : » tenus | 1,70 | 1,6 s | oui |
| Montée du compteur | 1,60 | 1,5 à 2 s | oui |
| Fin (wordmark, prix, adresse) immobile jusqu'à la dernière image (à partir de 24.33 s) | 2,77 | 2,5 s | oui |

## Grille « ça fait IA ? »
1. **Formes** : bon de réparation sur planchette (coche tracée au B), clé plate posée ; caisse : trousseau avec étiquette « 14 » à la place du ticket ; décor : écrous, clé Allen. Chaque objet a été regardé seul et en grand (`outils/apercu_objets.py`) avant d'être gardé ; aucun ne forme de visage. iPhone, Messages, page d'avis : gabarit des films Réputation, inchangé.
2. **Dégradés, néons, particules** : aucun ; seul dégradé, le halo solaire de la fin.
3. **Trois éléments au plus** : légende + deux objets au poste, légende + carte + ticket à la caisse, légende + iPhone, légende + fiche. Le décor du bas reste fixe, sous la zone du message, et ne demande pas l'attention.
4. **Typographie** : espace fine avant « : », apostrophes ’, aucun « — ». Mono en capitales : seulement les libellés de l'app (vraie capture).
5. **Texte coupé, débordement** : lignes des fiches ajustées à leur largeur ; tout le message reste dans x 100-940, y 270-1248 (`zones-1/2.png`), sauf le bas de l'iPhone et la mention, comme dans les films Réputation.
6. **Transitions regardées image par image** (`transitions.png`, une image sur deux, 9 fenêtres) : sortie de la fiche voisine (5 positions vers la droite), deux panoramiques, gestes A et B du poste, caisse → iPhone, appui sur la 5e étoile (cascade 0,2 s), iPhone → fiche, fiche → fin. Aucun chevauchement de légendes, aucun saut d'une image.
   **Mouvement** : poses et reprises à pas avec dépassement et ombre qui se resserre, caméra en power3.inOut. Flashs : aucun. Zone du message vide : aucune.
7. **Cohérence** :
   - Accroche 4,8 étoiles. 30 avis., concurrent Garage de la Garrigue 4,5 et 264 avis.
   - Prénom tapé « Karim ». Le champ prénom est vide, sans texte d'exemple, pendant la frappe du numéro ; l'état envoyé garde le numéro et le prénom.
   - Clés rendues à 10:42 (trousseau, pas de ticket), « C’est noté : … aujourd’hui à 12:42. », SMS reçu à 12:42.
   - SMS exact : « Bonjour Karim, merci pour votre confiance. Votre avis compte beaucoup pour Garage Ferrand : https://vokio.fr/a/t5Wd7 »
   - Compteur 30 → 52, note finale 4,9 : les nouveaux avis sont des 5 étoiles, et la note bascule quand l'arrondi change.
   - Prix « Dès 19,99 € par mois », vokio.fr/avis, mention « Établissements fictifs ». Les noms de l'établissement et du concurrent sont absents de la liste de prospection (3 600 noms vérifiés).
8. **Son** : musique lit-1 (déjà payée), saut en arrière de 2 mesures pour que l'accord final précède le wordmark ; bruitages du cache ou synthétisés, **0 crédit**. Musique baissée de 5 dB sous chaque geste ; 67 gestes, 0 sous le seuil (`gestes.txt`). Sonie : Input Integrated:    -14.1 LUFS ; Input True Peak:      -1.1 dBTP.

## Note : 7/10
Ce qui reste faible :
- pas de pont élévateur ni de voiture : vus de dessus en papier, non crédibles ; le moteur n'est pas bruité (aucune prise en cache)
- « Le garage d’à côté : » est réduit en taille pour tenir sur la fiche
