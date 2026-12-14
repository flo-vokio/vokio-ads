# Style D « Vitrine de nuit » retenu · 5 métiers de plus + retouche de rythme (14/12/2026)

Décision de Florian après les 20 films : « Je veux garder le style D, avec la boutique à chaque fois réaliste.
1. Le rythme est globalement bon, mais quelques animations sont un peu rapides (par exemple, dans certaines vidéos, le
dézoom pour sortir de la boutique peut être un peu rapide parfois). 2. Ajoute 5 autres métiers avec le style D.
3. Ok, garde celle de Google » (la page d'avis de l'iPhone reste telle quelle).

Tout BRIEF.md, BRIEF-METIERS.md (grille de rythme, avec le toucher du SMS à 1,6-1,8 s après la bulle) et les leçons des
audits restent valables.

## A. Retouche de rythme sur les 5 films existants (et règle pour les 10)
- Mouvements de caméra « de sortie » (dézoom / recul hors de la boutique, retour dans la rue) : 0,9 à 1,2 s avec un
  ease-in-out doux (départ et arrivée lents), jamais un départ sec. Les autres mouvements : 0,6 à 1,0 s.
- Instrument : mesurer pour CHAQUE mouvement la vitesse maximale (px par image sur un repère fixe, et facteur d'échelle par
  image pour les zooms) et la durée ; fixer un plafond commun (le mouvement le plus doux actuellement jugé bon donne la
  référence) et vérifier qu'aucun mouvement ne le dépasse. Tableau dans CONTROLE.
- La durée totale peut monter jusqu'à 28 s si c'est le prix de la douceur ; ne rien rallonger d'autre.

## B. « La boutique à chaque fois réaliste »
Chaque façade et chaque intérieur doivent ressembler à une vraie boutique de ce métier en France, la nuit : matériaux
(bois, carrelage, métal, verre), détails réels (horaires collés sur la vitre, plaque de rue, store replié, lettrage
d'enseigne propre au métier, affichage réglementaire du métier quand il existe), proportions justes, lumière venant de
vraies sources. Monte d'un cran la matière (textures, reflets discrets sur la vitre, lumière de bord) sans tomber dans la
lueur générique. Vérifie chaque objet hors contexte, en grand, avant de le garder.

## C. Les 5 nouveaux métiers (chiffres = liste de prospection d'Aubagne ; noms fictifs à revérifier dans
`/root/vokio-deploy/prospection-reputation-261126/sortie/prospects.json`)

| | restaurant | auto-école | salle de sport | toiletteur | opticien |
|---|---|---|---|---|---|
| Établissement | Le Tilleul | Auto-école Belvédère | Studio Olympe | Toilettage Pompon | Optique Lumen |
| Accroche | 4,2 étoiles. 207 avis. | 4,7 étoiles. 30 avis. | 5,0 étoiles. 11 avis. | 4,7 étoiles. 52 avis. | 4,9 étoiles. 38 avis. |
| Concurrent (fictif) | Le restaurant d'à côté : 4,6. (La Table des Cyprès) | L'auto-école d'en face : 4,5 et 171 avis. (Auto-école Horizon) | La salle d'à côté : 4,6 et 128 avis. (Club Pégase) | Le toiletteur d'à côté : 4,6 et 154 avis. (Patte & Poil) | L'opticien d'en face : 4,7 et 279 avis. (Optique Clairvue) |
| Phrase « Devinez » | Devinez où l'on réserve. | Devinez qui on choisit. | Devinez qui on choisit. | Devinez qui on choisit. | Devinez qui on choisit. |
| Phrase 3 | Les mécontents écrivent. Les clients ravis oublient. | Vos élèves sont ravis. Ils oublient de le dire. | Vos adhérents sont ravis. Ils oublient de le dire. | Leurs maîtres sont ravis. Ils oublient de le dire. | Vos clients sont ravis. Ils oublient de le dire. |
| Phrase 4 | À l'addition, son numéro. | Permis réussi, son numéro. | Après la séance, son numéro. | Au retour du chien, son numéro. | À la remise des lunettes, son numéro. |
| Heure de saisie → SMS | 21:40 → « C’est noté : le SMS partira demain à 10:00. » | 15:10 → 17:10 | 17:20 → 19:20 | 11:30 → 13:30 | 16:15 → 18:15 |
| Phrase 5 | Le lendemain, à 10 h : | Deux heures plus tard, encore sur son nuage : | Deux heures plus tard, douche prise : | Deux heures plus tard, le chien sent encore bon : | Deux heures plus tard, il voit enfin net : |
| Client(e) | Camille | Lucas | Thomas | Nadia | Marc |
| SMS exact | Bonjour Camille, merci pour votre visite. Votre avis compte beaucoup pour Le Tilleul : https://vokio.fr/a/c7Mv1 | Bonjour Lucas, merci pour votre visite. Votre avis compte beaucoup pour Auto-école Belvédère : https://vokio.fr/a/b8Ln4 | Bonjour Thomas, merci pour votre visite. Votre avis compte beaucoup pour Studio Olympe : https://vokio.fr/a/f3Rz9 | Bonjour Nadia, merci pour votre visite. Votre avis compte beaucoup pour Toilettage Pompon : https://vokio.fr/a/h6Qe2 | Bonjour Marc, merci pour votre visite. Votre avis compte beaucoup pour Optique Lumen : https://vokio.fr/a/w2Jy5 |
| Compteur et note | 207 → 255, note 4,2 → 4,4 (bascule à 4,3 au 14e avis ajouté = 221, à 4,4 au 48e = 255) | 30 → 58, note 4,7 → 4,8 (calcule l'instant de bascule) | 11 → 37, note 5,0 | 52 → 81, note 4,7 → 4,8 (calcule) | 38 → 64, note 4,9 |

Restaurant : le problème du métier est la NOTE, pas le nombre d'avis (26 % des restaurants de la liste sont à 4,2 ou
moins) ; l'accroche et la fin mettent la note en avant. L'addition réglée à 21:40 : l'app reporte l'envoi au lendemain
10:00 (règle réelle : rien entre 20 h et 9 h) ; réutilise l'état « demain à 10:00 » fabriqué pour le film Réputation n° 4
(`/opt/vokio-ads/videos/reputation/outils/note_demain.py`). Vérifie chaque SMS ≤ 160 caractères et chaque note
recalculée (hypothèse : nouveaux avis à 5 étoiles).

Objets et vitrines (vrais, reconnaissables, sans personnage ni geste) :
- **Restaurant** : salle vue par la vitrine, tables dressées, petites lampes de table, ardoise du jour, l'addition dans sa
  coupelle sur une table vide, chaises retournées en fin de service ; son : couverts, porte.
- **Auto-école** : vitrine avec affiches du code et tarifs, bureau d'accueil, voiture-école garée devant avec son
  panneau de toit « AUTO-ÉCOLE » (lumineux : une vraie source) ; son : clignotant, portière, moteur.
- **Salle de sport** : grande baie vitrée, rangée de tapis de course et racks d'haltères, néons de plafond qui
  s'éteignent par rangées, casiers ; son : haltère reposé, bip de tapis.
- **Toiletteur** : vitrine avec baignoire de toilettage surélevée, table de toilettage à potence, séchoir sur pied,
  laisses accrochées, gamelle ; son : séchoir qui s'arrête, clochette de porte, petite médaille de collier.
- **Opticien** : murs de montures éclairés par réglettes, miroir sur pied, comptoir, présentoir de lunettes de soleil
  ; son : étui à lunettes qui se ferme, porte.

## D. Production et contrôles
- Un film par métier dans `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/<metier>.mp4` (+ planche), codes
  `restaurant`, `auto-ecole`, `salle-de-sport`, `toiletteur`, `opticien`. Les 5 anciens re-rendus avec la retouche A
  (et B si tu améliores la matière commune). Garde les versions actuelles dans `archives/serie-v1/`.
- Rendu bridé, un à la fois, `free -m` avant. Auto-audit complet par film (durées lisibles, vitesses de caméra,
  transitions image par image, zones, son), commits par métier, rien sur le Drive, rien en production.
