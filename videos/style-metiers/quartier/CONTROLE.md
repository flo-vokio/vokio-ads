# C · Le quartier · auto-audit (12/12/2026)

> La première passe ci-dessous décrit la version de 22,0 s. La version livrée (30,0 s) est décrite dans la section
> « Après audit » en fin de fichier : elle prime sur tout ce qui la contredit plus haut.

Livrables : `/root/vokio-uploads/videos/style-metiers/quartier-onglerie.mp4` (22,0 s, 660 images, 1080×1920, 30 i/s,
H.264 + AAC) et `/root/vokio-uploads/videos/style-metiers/quartier-planche.png` (8 images clés).
Preuves dans `images/controle/` : `zones.png` (18 instants, zone sûre x 100-940 / y 270-1248 en rouge, outil
`reputation/outils/planche_zones.py`), `transitions-a.png` et `transitions-b.png` (chaque transition à ±2 images, 17
transitions), `premieres-images.png` (images 0 à 29).

## Outils lancés (sorties)
- `reputation/outils/flashs.py` sur le muet final : « 660 images, flashs : aucun ».
- `ffmpeg ebur128` sur le MP4 livré : **-13,7 LUFS intégrés, crête vraie -1,5 dBTP**, LRA 1,4 LU (mix.wav : -14,0 LUFS,
  -1,51 dBTP ; l'AAC remonte de 0,3 LU).
- `reputation/outils/musique.py trous` sur le mix : « micro-coupures : aucune ».
- `outils/saisie_ines.py` (prénom « Inès » sur le vrai formulaire) : étalonnage du banc contre les vraies captures,
  bande du champ prénom (y 439-491 à l'échelle 3) : « C » contre saisie-15, « Cla » contre saisie-17, « Claire » contre
  saisie-pleine : **PSNR 99 dB, écart max 0** (pixels identiques) ; seule cette bande est remplacée.
- `hf lint` : 0 erreur, 5 avertissements (structure en sections comme les films Réputation ; la mesure du point du ı est
  faite à la construction, avant l'enregistrement de la timeline, pas dans un rappel ; `.pleine` posé par `gsap.set`).
- Synchro des bruitages (attaque mesurée dans `son/bruitages.wav` contre l'instant du journal) : encre +10 ms, papier
  +3, coup +6, entrée +4, clic +6, tic 0, verre +5, notification 0, toucher +4 ; la montée des étoiles part à +56 ms par
  construction (attaque lente du son des films Réputation). Les « -50 ms » affichés par la mesure pour porte, plume, touche,
  souffle, compteur sont la queue du son précédent dans la fenêtre de mesure, pas une avance : les instants viennent de
  `minutage.js`, la source que lit aussi l'image.

## Grille « ça fait IA ? »

1. **Objet à la forme fausse ?** Non. Aucun objet de métier dessiné (pas de lampe, pas de flacon, pas de main). L'iPhone,
   Messages, le toucher et la page d'avis sont le gabarit des films Réputation (`iphone_avis.py`, K 1,9), inchangé ;
   l'horloge reprend la géométrie de l'horloge de Carte sur table (anneau, 12 repères, angles exacts : 10:42 → 12:42,
   preuve `zones.png` à 10,8 s). Le plan est fictif et le dit (mention).
   Réserve : la page d'avis est la reconstruction SANS logo des films 1 à 6 (déjà validée par Florian) ; elle reste
   proche de la vraie fenêtre Google, alors que le BRIEF interdit d'imiter Google pour les FICHES : je l'ai gardée parce
   que le BRIEF demande de réutiliser « iPhone, bulle, doigt, étoiles déjà au point ». À trancher par Florian.
2. **Symétrie, dégradés, néon, particules ?** Non. Grille de rues tirée au hasard (graine fixe) PUIS ondulée (les rues
   plient aux carrefours), ruelles qui coupent 4 îlots sur 10, place et arbres placés irrégulièrement. Deux encres en aplats
   et trames, aucun dégradé dans le dessin ; les seuls dégradés et ombres sont ceux des vraies interfaces (carte de l'app,
   iPhone). Les passants sont des personnes (ils vont quelque part), pas des particules.
3. **Plus de trois éléments ? Étiquettes inutiles ? Texte en double ?** Au plus trois : titre + plan (épingles, noms,
   passants dedans) ; titre + carte de saisie ; titre + horloge + iPhone pendant 0,75 s (l'iPhone monte par-dessus
   l'horloge, qui disparaît une fois couverte) ; fin : mot, Réputation, prix, adresse posés un par un. La mention du bas est
   celle des films Réputation (informative). Seules étiquettes : les deux noms d'établissements (le chiffre n'est PAS
   répété dans l'étiquette : il est dans le titre). Geist Mono une seule fois (vokio.fr/avis).
4. **Typographie ?** Accents (« étoiles », « À l’encaissement », « Réputation », « Établissement »), apostrophe
   typographique (’), espace fine insécable U+202F avant « : » (« La voisine : », « vernis sec : ») et avant « € »
   (« 19,99 € »), virgule décimale (5,0 · 4,8 · 19,99). Aucun tiret « — ». Le SMS garde le texte exact du BRIEF (espace
   insécable avant « : » pour qu'il ne passe pas seul à la ligne).
5. **Texte coupé, orphelin, débordement, chevauchement ?** Aucun (`zones.png`) : chaque titre tient sur deux lignes
   équilibrées sans mot seul (« Devinez qui / on choisit. », « Elles oublient / de le dire. », « Deux heures plus tard, /
   vernis sec : ») ; les titres commencent à x 106 (marge des empattements) ; « Nail Studio Lys » finit avant x 940 dans
   les plans larges (caméra calculée pour ça : Ongles Garance à x 275, échelle ≤ 0,78 ; corrigé, la 1re version
   débordait de 20 à 70 px). Le nom d'Ongles Garance passe AU-DESSUS de son épingle (dessous, il cachait le départ du
   chemin d'Inès ; corrigé). Aucun titre ne chevauche le suivant (la légende « Deux heures… » finissait 0,05 s après
   l'entrée de « 13 avis. » : corrigé).
6. **Mouvement mécanique, objet qui flotte, image vide ou fantôme ?** Caméra : ressorts amortis en forme close (somme d'un
   ressort par changement, k 38 / d 12,5), jamais de translation linéaire. Passants et Inès : vitesse sine.inOut le long des
   rues, disparition quand ils entrent sous l'épingle (pas de fondu). Compteur 13 → 41 : power2.inOut. Disque qui vole vers
   le point du ı : ressort (120 / 22) avec un petit arc. Encres : passe d'impression (apparition nette décalée puis glissement
   de 0,26 s), jamais de fondu d'encre. Épingle d'Ongles Garance au repos dès l'image 0 (la 1re version la montrait en
   pleine passe, anneau creux visible : corrigé). `flashs.py` : aucun. Images sans plan : 7,725 → 7,85 s (titre seul,
   la carte de saisie entre en 0,5 s) et 18,975 → 19,55 s (le point solaire seul sur le papier, voulu : c'est l'épingle qui
   devient le point du ı) ; aucune image vide.
7. **Cohérence ?** 13 avis et 5,0 (accroche) ; voisine 4,8 et 212 ; encaissement à 10:42 (heure de la vraie capture),
   « C’est noté : le SMS partira aujourd’hui à 12:42. » (vraie capture), horloge 10:42 → 12:42, iPhone et « Aujourd’hui
   12:42 » : deux heures. SMS mot pour mot : « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour
   Ongles Garance : https://vokio.fr/a/k7Qm2 », expéditeur « Vokio ». Prénom tapé « Inès » (banc étalonné), compte
   « Inès Morel » sur la page d'avis (fictif). Compteur 13 → 41 « en 2 mois. » = 3,5 avis par semaine. Aire des épingles
   proportionnelle aux avis (rayon 30 × √(avis / 13)) : 13 → 30, 41 → 53, 212 → 121. Prix « Dès 19,99 € par mois »,
   adresse vokio.fr/avis en minuscules. Mention « Établissement fictif · captures réelles de app.vokio.fr » : la saisie
   est faite de vraies captures, sauf la ligne du prénom des 6 états « Inès » (rendue par le banc avec les CSS et polices
   compilées de l'app, au pixel près identique au vrai rendu ; même méthode que la confirmation du film n° 4).
   **Écart assumé** avec la consigne « l'épingle grossit jusqu'à peser autant que la voisine » : à 41 avis l'aire honnête
   reste 5 fois plus petite que celle de Lys, et 212 avis en deux mois ne serait pas plausible. Le gain se montre par les
   passants : à 3,7-5,4 s ils entrent tous chez Lys, à 17,75-18,8 s cinq passants entrent chez Ongles Garance.
8. **Son ?** Musique existante (lit-1, aucune génération), saut sur la grille vérifié par le script (même temps de la
   mesure), groove qui entre pile sur « Vos clientes sont ravies. », tension sous l'horloge, résolution au SMS, accord
   final tenu, fondu d'une seconde. Un son par geste visible : épingle (encre), caméra qui glisse (papier), Lys (coup mat +
   encre), chaque passant qui entre (glissé feutre, 9), porte (clochette synthétisée), chemin d'Inès (plume), coupe
   (papier), 18 touches, clic, horloge (encre + 8 tics aux quarts d'heure), iPhone (verre), notification, toucher,
   étoiles (montée), sortie (souffle), 28 tics du compteur, envol (souffle), point posé (encre), mot (scintillement). Aucun
   son sans image. Musique nivelée lentement vers -17 dB efficaces (sinon l'accroche, Rhodes seul, sortait 10 dB sous le
   corps). Je ne peux pas écouter : à vérifier à l'oreille, la clochette synthétisée et la densité des 28 tics du compteur.

## Ce qui reste faible (note honnête : 6,5 / 10)
- **Le style ne vit que dans la moitié du film.** Le plan imprimé porte 0-7,7 s et 17,1-19 s ; le milieu (saisie, horloge,
  iPhone, 9 s) est du papier nu avec des interfaces réelles : on croit voir deux films collés. Piste : garder une bande du
  plan sous la carte de saisie et sous l'iPhone (Inès toujours visible sur la place), ou passer l'horloge DANS la place.
- **La chute est faible.** Honnête mais peu spectaculaire : Ongles Garance grossit (rayon ×1,78) sans rattraper Lys, et
  les passants (points de 18 px) se voient mal sur téléphone. Piste : un deuxième plan « dans un an » (projection à
  annoncer comme telle) ou une autre mesure du poids que le total (avis récents), à décider avec Florian.
- Le plan reste une grille générée : au plan serré de l'accroche, la trame d'îlots est très présente et peut se lire comme
  une texture plutôt qu'un quartier. Une vraie rue courbe ou un tracé dessiné à la main l'humaniserait.
- Son non écouté.

## Après audit (audit indépendant `/root/vokio-uploads/videos/style-metiers/audit-quartier/RAPPORT.md`, décisions du coordinateur)

Version livrée : **30,0 s, 900 images** (mêmes chemins : `quartier-onglerie.mp4`, `quartier-planche.png`). Preuves
refaites sur le rendu final dans `images/controle/` : `zones.png` (18 instants), `transitions-1..3.png` (24 transitions,
chacune image par image à ±3 images), `premieres-images.png` (images 0 à 29).

| # audit | Défaut | Correction | État |
|---|---|---|---|
| 1 (bloquant) | « Julie » et « 06 12 34 56 78 » visibles | La carte s'ouvre avec le geste : champ du numéro SEUL pendant la frappe (le champ prénom et son exemple sont hors cadre), puis le prénom au premier « I », puis le bouton. Après l'envoi : nouvel état fabriqué par `outils/saisie_ines.py` = champs remplis (Inès) + la vraie ligne « C’est noté : le SMS partira aujourd’hui à 12:42. », tenu 1,75 s (13,10 → 14,85). Ouvertures nettes (une ouverture animée coupait un libellé ou la confirmation en deux pendant 0,3 s, vu image par image) | corrigé ; « Julie » n'apparaît plus à aucune image |
| 2 (bloquant) | « 13 avis. en 2 mois. », 41 tenu 0,4 s | Le compteur monte seul (23,10 → 24,30), « en 2 mois. » n'arrive qu'à 41, tenu 2,05 s (24,30 → 26,35) | corrigé |
| 3 (bloquant) | appel à l'action 1,5 s | prix et adresse ensemble à 26,95 s, tenus 3,05 s jusqu'à la dernière image ; musique jusqu'au bout (accord final, fondu de 0,6 s seulement) | corrigé |
| 4 | espace avant « : » invisible | espace insécable normale U+00A0 + 0,07 em sur les deux-points (« La voisine : », « vernis sec : ») | corrigé |
| 5 | passants illisibles | marqueurs de 34 px à l'écran (taille fixe) avec liseré papier de 6 px, plus lents (1,6 à 1,9 s), sur les trottoirs de la Rue Neuve | corrigé |
| 6 | plan « texture générée » | plan refait : une rue principale large et NOMMÉE (« RUE NEUVE », absente de la Base Adresse Nationale à Aubagne, vérifié), deux rues parallèles étroites, rues de traverse avec carrefours en T, moins d'îlots et de tailles différentes, cours intérieures, une place ; plus d'ondulation ni de tirage au hasard ; **trame fixe à l'écran** (tout le plan est recalculé en coordonnées écran à chaque image : la trame ne grossit plus avec la caméra, seuls les contours bougent) ; défaut de repérage fixe de (4, 3,5) px | corrigé (à juger à l'œil) |
| 7 | îlot solaire inexpliqué | jardin supprimé : le solaire ne porte plus que les épingles, le chemin d'Inès, l'aiguille et l'ombre des titres | corrigé |
| 8 | phrases trop courtes | règle 0,35 s par mot + 0,5 s : accroche 2,30 s (1,9 requis), « La voisine… » 2,70 s (2,6), « Devinez… » 1,95 s (1,9), « Vos clientes… » 1,95 s (1,9), « Elles oublient… » 2,25 s (2,25), « C’est noté… » 1,75 s (décision : ≥ 1,5), « Deux heures plus tard, vernis sec : » 8,1 s, SMS 4,50 s entre la bulle et le toucher (≥ 4,5), « 41 avis. en 2 mois. » 2,05 s, prix + adresse 3,05 s | corrigé |
| 9 | bruitages noyés | écarts remontés de 6 à 13 dB + creux de 5 dB de la musique sous la saisie et sous le compteur. Émergence mesurée (crête du bruitage contre niveau efficace de la musique, `outils/emergence.py`) : touches +3,6 à +6,6 dB, tics de l'horloge +3,9 / +6,8, compteur +3,0 / +5,6, entrées des passants +6,9 / +8,2, verre +8,0, papier +2,5 / +4,8, clic +5,0, notification +4,0, toucher +3,0, porte +6,7, encre +4,0 / +6,1 (minimum / moyenne). La montée des étoiles (attaque lente) est calée en niveau efficace 3 dB sous la musique sur 1,6 s | corrigé (mesure ; à confirmer au casque) |
| 10 | mention qui dépasse de l'iPhone | elle s'efface (0,15 s) AVANT l'entrée du téléphone | corrigé |
| 11 | nom de Lys rogné | coupé dès le départ de la caméra (6,85 s) | corrigé |
| 12 | textes de la carte < 36 px | carte recadrée (marges intérieures rognées) et agrandie de 0,78 à 0,865 (+11 %) : chiffres saisis ≈ 38 px, libellés mono ≈ 25 px, confirmation ≈ 31 px. Les libellés restent sous 36 px et deux libellés mono cohabitent dès que le prénom s'ouvre : c'est la vraie interface, on ne peut pas l'agrandir davantage dans x 100-940 | partiellement corrigé |
| 13 | titres dédoublés à l'entrée | plus de glissement : ombre de repérage fixe dès la première image | corrigé |
| 14 | vol du point trop long | 0,3 s, le mot s'imprime pendant l'arrivée | corrigé |
| 15 | horloge : aiguille noire seule 4 images | les deux encres s'impriment ensemble ; l'iPhone monte par-dessus l'horloge | corrigé |
| 16 | page d'avis proche de Google | gardée telle quelle (décision du coordinateur : gabarit des films Réputation validé par Florian) | non modifié, voulu |
| 17 | la chute montre qu'on perd | nouvelle chute : même cadrage serré que l'accroche (Lys hors champ), l'épingle d'Ongles Garance grossit de 13 à 41 avis (aire honnête, rayon ×1,78) AUTOUR d'un cercle pointillé qui garde sa taille d'il y a deux mois ; des passants entrent chez elle pendant que d'autres continuent vers Lys (ils se partagent) | corrigé (gain visible, aires toujours honnêtes) |
| 18 | moitié basse vide sous la saisie | inchangé (la carte est plus grande, l'espace reste) | accepté |
| 19 | mention sous l'interface Reels | convention des films Réputation | inchangé |

Autres demandes : mention au pluriel « Établissements fictifs · captures réelles de app.vokio.fr » (deux établissements).
« Captures réelles » reste exact pour l'interface ; deux montages sont faits à partir des vraies captures (prénom
« Inès » rendu par le banc étalonné au pixel près ; état « rempli + C’est noté », qui n'existe pas tel quel dans l'app,
puisqu'elle vide les champs après l'envoi : choix du coordinateur pour ne jamais montrer « Julie »).

Contrôles du rendu final : `flashs.py` « 900 images, flashs : aucun » ; MP4 livré **-13,8 LUFS, crête vraie -1,5 dBTP** ;
micro-coupures : aucune ; 24 transitions vues image par image (`transitions-1..3.png`) : aucun titre superposé à un autre,
aucun fragment de lettre ou trait isolé (les deux cas trouvés, ouverture animée de la carte qui coupait « PRÉNOM » et la
ligne « C’est noté » en deux, ont été corrigés avant ce rendu ; à 22,95 s l'iPhone a quitté l'image avant la coupe) ;
zone sûre respectée sur 18 instants (`zones.png`). Seule passe d'impression gardée : l'arrivée de Lys (2,80 s, 0,26 s,
le disque solaire se pose décalé puis glisse à sa place, voulu).

Musique : lit-1 lue d'un trait avec 3,0 s de décalage (plus de saut) : groove à l'arrivée de Lys, tension pendant la
lecture du SMS, résolution sur les étoiles, accord final jusqu'à la dernière image. Aucun appel payant.

**Note après corrections : 7 / 10.** Restent faibles : (1) le milieu du film (saisie, horloge, iPhone, 11 s) reste sur
papier nu, sans le plan ; (2) les libellés de la vraie carte de saisie sous 36 px ; le son n'a pas été écouté.
