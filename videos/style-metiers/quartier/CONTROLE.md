# C · Le quartier · auto-audit (12/12/2026)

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
