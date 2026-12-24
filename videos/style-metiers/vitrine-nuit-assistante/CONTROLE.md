# Contrôles · Vitrine de nuit · assistante · garage

Fichier contrôlé : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/garage.mp4`, **version finale (v8,
24/12/2026)**, md5 `0478c961f96c6fd51ac065ae650539b8` (`images/md5.txt`, calculé APRÈS la livraison : les mesures
portent sur ce fichier-là). H.264 1080 × 1920, 30 i/s, **897 images = 29,90 s**, AAC 192 k.

Toutes les mesures sont faites SUR LE MP4 et relancées par `bash outils/produire.sh` : `outils/mesure.py` (durées
lisibles, images figées), `outils/vitesse_mp4.py` (corrélation de phase et Fourier-Mellin image par image),
`outils/planches.py` (vue iPhone, zones, planche contact), `reputation/outils/flashs.py`, ebur128.

## 1. Synthèse

| Contrôle | Mesure | Règle | |
|---|---|---|---|
| Flashs (image isolée) | aucun | 0 | OK |
| Sonie | −13,8 LUFS intégrés, crête −1,5 dBTP | −14 ± 0,5 ; ≤ −1 | OK |
| Image figée la plus longue (hors fin) | 0,70 s (4,43 s, plan du voisin) | ≤ 1,5 s | OK |
| Image figée sur la carte de fin | 0,07 s (la carte respire) | ≤ 1,5 s | OK |
| Durée | 29,90 s | ≈ 27-30 s | OK (haut de fourchette) |
| Traversée de la boutique en sortie | 0,97 s, 29,8 px/i, 7,5 %/i | 0,9-1,2 s | OK |
| SMS mot pour mot | gabarit n8n « Programmer SMS » (rendez-vous, hors démo, filtre GSM) | | OK (vérifié aussi par l'audit) |
| Prix, adresse | « 59 € par mois, sans engagement » (page garage : « 59 €/mois, sans engagement »), « vokio.fr/garage » | site | OK |
| « — », « Julie », « Alauzet » | absents | 0 | OK |
| Cadrage iPhone plein écran | textes x ≥ 154, rien d'essentiel après x 930 (`images/vue-iphone.png`) | x 150-930 | OK |
| Zone sûre des textes | y 285-640 (`images/zones.png`) | y 270-1248 | OK |

## 2. Durées lisibles mesurées (≥ 90 % des pixels du texte présents)

| Texte | De → à (s) | Lisible | Grille (0,25 s/mot + 0,6) |
|---|---|---|---|
| « 19:40. / Le garage est fermé. » (dès l'image 0) | 0,00 → 1,87 | 1,87 s | ≥ 1,6 |
| « Le garage d’à côté : / messagerie. » (bloc) | 2,53 → 5,23 | 2,70 s | 1,85 + 3e ligne |
| « Le client raccroche. » | 3,87 → 5,23 | 1,37 s | 1,35 |
| « Chez vous, / Vokio décroche. » | 8,53 → 10,20 | 1,67 s | 1,60 |
| « Le rendez-vous / est dans l’agenda. » | 11,70 → 13,50 | 1,80 s | 1,85 |
| bloc recadré « Karim / 08:00 · Diagnostic freinage » (32 px) | 14,57 → 15,97 | 1,40 s | ≥ 1,2 |
| « Il raccroche, / c’est confirmé. » | 17,93 → 19,57 | 1,63 s | 1,60 |
| SMS (bulle entière) | 19,97 → 23,10 | 3,13 s | ≈ 3 s |
| dont recadré ×1,20 | 21,80 → 23,07 | 1,27 s | ≥ 1,2 |
| « 8:00. / Il est déjà là. » | 24,33 → 26,20 | 1,87 s | 1,85 |
| fin : wordmark, « décroche. », prix, adresse | 27,37 → 29,90 | 2,53 s | ≥ 2,5 |

## 3. Vitesses mesurées sur les images du MP4

| Mouvement | Début (s) | Durée | v max (px/i) | zoom max (%/i) | départ |
|---|---|---|---|---|---|
| accroche : lente poussée | 0,00 | 1,65 | 0,8 | 0,02 | 0,0 |
| panoramique vers le voisin | 1,65 | 0,60 | 104,9 | 0,07 | 0,0 |
| retour vers notre garage | 5,12 | 0,60 | 104,9 | 0,12 | 0,5 |
| poussée : rue → porte → comptoir (un travelling) | 6,27 | 3,92 | 202,9 * | 8,98 | 5,9 |
| dont le passage de la porte (± 0,4 s) | 7,67 | 0,80 | 17,4 | 1,20 | 2,8 |
| travelling dans l'écran de la tablette | 10,19 | 1,00 | 53,8 | 7,01 | 4,1 |
| pose + approche ×1,07 | 11,19 | 2,52 | 0,5 | 0,35 | |
| recadrage sur le bloc ×1,6 | 13,71 | 0,90 | 29,3 | 2,82 | 3,1 |
| SORTIE : écran → rue (un travelling) | 15,81 | 1,70 | 61,3 | 7,54 | 5,1 |
| dont la traversée de la boutique | 16,54 | 0,97 | 29,8 | 7,54 | |
| montée de l'iPhone | 19,28 | 0,70 | 108,0 | 0,33 | 0,0 |
| SMS : approche ×1,03 / recadrage ×1,20 / dérive | 20,28 | 1,1 / 0,8 / 0,8 | 0,3 / 2,6 / 0,4 | 0,03 / 0,78 / 0,04 | |
| descente de l'iPhone (0,8 s) | 22,98 | 0,80 | 126,4 | 0,12 | 18,6 |
| le matin : rideau qui se lève | 24,73 | 0,90 | 0,3 | 0,01 | |
| poussée finale dans l'ampoule | 26,35 | 0,57 | 125,8 | 10,46 | 9,9 |
| carte de fin | 27,52 | 2,35 | 0,6 | 0,07 | |

Repères (film Réputation garage, même outil) : panoramiques 105 px/i ; poussée à travers la vitrine 60 px/i,
12,3 %/i ; descente iPhone 126 px/i ; poussée finale 49 px/i, 7,2 %/i.
\* Le pic de 202,9 px/i (images 199-200, 6,63-6,67 s) est un repliement de la mesure sur les lames rayées du rideau
métallique (corrélation de phase sur un motif périodique) : les images voisines mesurent 45 et 51 px/i et la
planche image par image (196-203) montre un glissement régulier vers la porte, sans saut.
La poussée finale (125,8 px/i, 10,5 %/i) vient de la voiture du premier plan qui sort du cadre par le bas.

## 4. Audit indépendant et corrections

Un agent séparé (sans mes conclusions : le MP4, les règles, les outils) a audité la v2 (**6/10**), puis contre-audité
la v5 (**6,5/10**). Les auto-évaluations de la série surestimaient : ce sont ses notes qui comptent.

| Relevé de l'audit | Correction (version) |
|---|---|
| SMS : 4,7 s sans événement | deux temps, 3,1 s : la bulle arrive (×1,03) puis recadrage doux ×1,20, date soulignée par iOS (v3, v8) |
| poussée par la porte : à-coup 20,5 %/i puis genou à 14,6 %/i | un seul travelling rue → comptoir qui freine d'un bout à l'autre ; verre passé à mi-course : 1,2 %/i (v7) |
| deux écrans dans l'accueil | une seule tablette, de face, son écran montre l'agenda ; v3 « entrait » dans l'écran par un calque grossi (contre-audit : double exposition) → v6 : vrai travelling de caméra, le calque DOM est la tablette projetée, même rectangle à chaque image, aucun fondu, aucun comptoir redessiné par-dessus |
| sortie de l'écran trop rapide puis arrêt avant le recul | un seul travelling écran → rue, plateau, 1,7 s (7,5 %/i au plus) (v6) |
| rendez-vous posé pendant « Comment puis-je vous aider ? » | voix coupée après « …Garage du Rond-Point ! » (3,55 s) ; le bloc se pose après, avec la phrase (v3) |
| 1re tonalité inaudible, souffle sur « Sarah » | tonalité +8 dB (40,6 dB contre 31,9 de musique dans la bande 440 Hz, mesure de l'audit) ; souffle −6 dB, décalé (v3) |
| agenda figé et trop long (6,3 s) | approche ×1,07 puis recadrage ; plan 10,19 → 15,81 s (5,6 s) ; phrase raccourcie (« est dans l’agenda ») (v6) |
| recadrage trop rapide, « REVENIR À » coupé, « JOUR » et heures hors vue iPhone | ×1,6 en 0,9 s (2,8 %/i) ; « JOUR » et les heures dans x 150-930, l'en-tête sort par le haut (v6, v8) |
| légende coupée par le cadre de la tablette | la tablette reste sous la phrase (approche sans montée) (v6) |
| voisin allumé et ouvert qui ne répond pas | fermé lui aussi : même situation, deux issues (v3) |
| légende sur la bulle ; 4 éléments à la sortie de l'iPhone ; iPhone pas sorti du cadre ; descente trop vive | phrase seule sur le monde flou ; « 8:00. » après la sortie complète (1 950 px en 0,8 s, 126 px/i comme la série) (v3, v6) |
| textes à x 147 | x 154 (v3) |
| flash à 26,03 s (v4) | amorçage des tubes en paliers de 3 images au moins (v5) |

## 5. Ce qui reste discutable

- **Sans le son, rien ne montre l'appel lui-même** : « Vokio décroche. » est porté par le texte (et par la vraie voix
  avec le son). Je n'ai pas inventé d'écran « appel en cours » dans l'app (il n'existe pas tel quel).
- **La voix** est la vraie démo du site, avec le prénom de son assistante (« Sarah ») ; la série Réputation n'avait
  pas de voix.
- **L'agenda** est la vraie vue « jour » de l'app rendue par sa CSS compilée avec des données fictives (banc, comme la
  saisie des films Réputation), pas la capture d'un vrai compte ; « Revenir à aujourd’hui » y figure, comme dans l'app
  quand on regarde un autre jour.
- La mention « Établissements fictifs » s'efface sous l'iPhone (≈ 4,5 s), règle de la série.
- La voiture rouge occupe le premier plan pendant la poussée finale (≈ 0,4 s).
- 29,9 s : en haut de la fourchette ; le plan de l'agenda (5,6 s) reste le plus long du film.

## Planches et mesures

- `images/contact.png` (une image par 0,5 s ; copie : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/garage-planche.png`)
- `images/vue-iphone.png` : recadrage 884 × 1920 (x 98-982) aux 10 instants clés, repères x 150 / x 930 en pointillé
- `images/zones.png` : zone sûre Reels + TikTok (x 100-940, y 270-1248)
- `images/mesures.json`, `images/vitesses-mp4.json`, `images/flashs.txt`, `images/sonie.txt`, `images/md5.txt`
- Planches de l'audit (hors dépôt) : `/dev/shm/audit-vna/` (v2) et `/dev/shm/audit-vna/v5/` (v5)
