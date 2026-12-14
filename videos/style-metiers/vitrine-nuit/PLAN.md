# D · Vitrine de nuit · onglerie (ébauche de style, 12/12/2026)

Héritière de « Tout s'explique » (DA « Spectre » : fond nuit, matière plein cadre, lumière additive, caméra continue,
image = fonction pure du temps), adaptée à Vokio et au métier : **la vitrine d'une onglerie un soir de décembre, vue de
la rue, puis l'intérieur dans la pénombre.** 9:16, 1080 × 1920, 30 i/s, sans voix off. **v2 après audit : 30,0 s (900 images)** ; le tableau des plans ci-dessous
décrit la v1 (22 s) : les instants à jour sont dans `minutage.js` (source unique), les changements dans CONTROLE.md « Après audit ».

## 1. Guide de style

### La règle d'or : chaque lumière a une source dans la scène
| Lumière | Source visible | Couleur | Où |
|---|---|---|---|
| Chaude de la boutique | suspension au-dessus de la table, appliques col-de-cygne de l'enseigne | solaire `#EFA424` (seule couleur de marque vive) | Garance |
| Bleu-violet du métier | lampe LED de séchage (dôme blanc, ouverture vers la cliente) | violet `#7B5CFF`, cœur `#C9BBFF` | derrière le dépoli, puis éteinte |
| Blanc neutre | caisson lumineux de l'enseigne et plafonniers de la voisine | `#EDE9E1` désaturé | Nail Studio Lys |
| Rue | un lampadaire (lanterne visible en haut, flaque au sol) | blanc chaud pâle `#E9DCC4` | entre les deux boutiques |
| Écran | la tablette de caisse, l'iPhone | blanc froid | P4, P6 |

Aucune lueur décorative, aucune particule, aucun néon : la voisine est « plus vivante » parce qu'elle a **plus de
sources allumées** (trois lampes LED derrière son dépoli, trois suspensions, un caisson), pas parce qu'elle brille en
couleur. Lumière additive (`lighter`) seulement là où deux lumières se croisent pour de vrai (lueur sur le dépoli,
flaque au sol).

### Pourquoi personne n'est jamais visible (et pourquoi ce n'est pas un truc)
- **Vitrine en verre dépoli jusqu'à 1,60 m**, comme dans la plupart des ongleries et instituts (intimité des clientes) :
  de la rue on voit le plafond, la suspension, le nuancier au mur ; les personnes assises sont cachées, la lampe LED ne
  se voit que par sa **lueur violette diffusée dans le dépoli**.
- La lampe bipe (fin du minuteur), s'éteint : la séance est finie. Quand la caméra passe la vitre, **la table est
  vide** : chaise reculée, serviette pliée sur le repose-main, flacons rebouchés (« le tabouret qui se libère »).
- L'encaissement est filmé **du dessus** (la tablette posée à plat sur le comptoir, vue par la praticienne) : la cliente
  est debout de l'autre côté, hors champ.
- Elle sort : **la porte finit de se refermer, la clochette oscille**. Aucune silhouette, aucune main.

### Couleurs
Nuit `#0A0B14` (DA Spectre) ; murs `#14131A` → `#1C1A20` selon l'éclairage ; texte `#F3F1EC` ; fin aux couleurs Vokio
(ivoire `#FBF9F2`, noir `#262019`, solaire `#EFA424`). Gris de la mention `#6F695F` (contraste 3,5:1 sur la nuit,
4,9:1 sur l'ivoire : seuil AA des grands textes atteint dans les deux cas).

### Typographie
Instrument Serif (local) `#F3F1EC` : accroche 172 px, légendes 82 px (1re ligne droite, 2e en italique, comme la série
Réputation), compteur 172 px. Geist pour la mention. Inter pour l'iPhone (faute de SF). Aucun mono en capitales sauf la
ligne du formulaire réel de l'app (capture). Apostrophes typographiques (’), espace fine insécable avant « : »,
espace insécable dans « 19,99 € ». Jamais de « — ».

### Mouvement
Une seule caméra 3D simple (projection perspective, focale 1000 px) dans un monde continu : façades à Z = 1000,
lampadaire Z = 940, intérieur Z = 1180 à 1860. Panoramique, poussée à travers la vitre, panoramique intérieur, bascule
vers le dessus du comptoir, recul jusqu'à la rue, flou de profondeur (monde rendu en basse définition puis agrandi)
derrière l'iPhone, poussée dans l'ampoule qui devient le point solaire du wordmark. Courbes : cubic/expo in-out,
ressort amorti (clochette, porte), aucun linéaire sur un objet. Textes : mots qui montent derrière leur cache
(power3.out), sortie vers le haut. Tout est absolu (seek dans n'importe quel ordre).

### Fin : retour à l'ivoire (choix et raison)
La fin **repasse aux couleurs Vokio** : (1) règle de marque du brief, (2) cohérence avec les films Réputation 1 à 6
dont la carte de fin est ivoire et halo solaire, (3) le passage a un sens dans le monde de la vidéo : on entre dans la
lumière chaude de la boutique, elle remplit le cadre, et **l'ampoule devient le point solaire du « ı »**. La nuit est
le problème (13 avis, personne ne voit la boutique), la lumière est la réponse. Rester de nuit aurait demandé un
wordmark clair sur fond sombre, qui n'existe pas sur le site.

## 2. Liste des plans (secondes, au dixième ; source : `minutage.js`, lue aussi par `outils/son.py`)

| De | À | Plan | Image | Texte | Son |
|---|---|---|---|---|---|
| 0,0 | 1,9 | P0 rue | Vitrine d'Ongles Garance, enseigne peinte éclairée par 2 col-de-cygne, plafond chaud et nuancier vus par le haut clair, lueur violette dans le dépoli, lampadaire en haut à droite ; poussée lente Z 0 → 40 | « 5,0 étoiles. » / « 13 avis. » dès l'image 0 ; sortie 1,6 | Rhodes seul (musique), rumeur de rue |
| 1,9 | 4,0 | P1 voisine | Panoramique (1,9 → 2,8) jusqu'à Nail Studio Lys : caisson lumineux, 3 suspensions, 3 lueurs violettes | « La voisine : » / « 4,8 et 212 avis. » 2,25 ; sortie 3,05 ; « Devinez qui on choisit. » 3,3 ; sortie 3,9 | souffle de panoramique 1,9 |
| 4,0 | 5,4 | P2 retour | Panoramique retour + poussée vers le dépoli de Garance (Z 20 → 640) ; la lampe bipe 4,95 / 5,10 / 5,25 et s'éteint 5,3 | « Vos clientes sont ravies. » 4,4 | souffle 4,0 ; 3 bips de minuteur |
| 5,4 | 6,75 | P3 intérieur | Traversée de la vitre (le dépoli et le cadre sortent du champ) ; table vide, lampe éteinte, chaise reculée, flacons, lime, serviette ; nuancier flou au mur | + « Elles oublient de le dire. » 5,7 ; sortie 6,6 | souffle de verre 5,4 |
| 6,75 | 9,6 | P4 comptoir | Glissé vers la droite et bascule vers le dessus du comptoir (6,75 → 7,25) : tablette posée à plat, sa lumière sur le bois ; la VRAIE saisie de app.vokio.fr : numéro (7,4 + 0,06 n), « Inès » (8,3 → 8,54), bouton (8,85), « C’est noté : le SMS partira aujourd’hui à 19:30. » (9,0) | « À l’encaissement, » / « son numéro. » 7,0 ; sortie 9,45 | touches, clic |
| 9,6 | 10,8 | P5 sortie | Bascule vers le haut sur la porte : elle finit de se refermer, la clochette oscille (9,75) ; recul jusqu'à la rue (9,85 → 10,65) ; la boutique ferme : plafonnier 10,7, enseigne 10,8 | « Deux heures plus tard, » / « vernis sec : » 10,25 | clochette, porte, 2 interrupteurs |
| 10,8 | 16,6 | P6 iPhone | Rue floue (10,85 → 11,25), l'iPhone monte (10,95), son écran éclaire la nuit ; SMS 11,65 ; toucher sur le lien 14,4 ; la page d'avis (dessinée dans NOTRE DA, sans rien de Google) 14,7 ; 5 étoiles solaires 15,05 + 0,17 k ; il redescend 16,15 | légende jusqu'à 14,1 | glissé, notification, toucher, montée |
| 16,3 | 18,6 | P7 résultat | Retour net sur la vitrine, un autre soir : la boutique allumée, et à 17,45 **une deuxième lampe LED** s'allume derrière le dépoli | « 5,0 étoiles. » / « 13 avis. » 16,55 ; compteur 13 → 41 (16,95 → 18,05) ; « en 2 mois » 17,95 ; sortie 18,5 | tics du compteur (28), bip de lampe |
| 18,55 | 22,0 | P8 fin | Poussée dans l'ampoule de la suspension (18,55 → 19,45), sa lumière remplit le cadre (19,1 → 19,65), le fond devient ivoire, l'ampoule rétrécit jusqu'au point solaire du « ı » (19,65) ; wordmark 19,6, « Réputation » 20,0, « Dès 19,99 € par mois » 20,4, « vokio.fr/avis » 20,8 | | montée douce, scintillement du point |

Mention « Établissements fictifs · captures réelles de app.vokio.fr » (Geist 36 px, `#6F695F`, top 1840) : de l'image 0
à la fin, effacée pendant l'iPhone (10,95 → 16,6). Pluriel : Garance ET Lys sont fictifs ; la saisie est faite de
vraies captures (seul le texte du champ prénom et la ligne de confirmation viennent du banc étalonné, voir §3).

Trois éléments au plus à chaque instant (légende, objet principal, mention). Zones sûres : légendes à x 100 → 940,
top 285 ; compteur et accroche y 290 → 660 ; tablette x 120 → 960, y 560 → 1230 ; iPhone K 1,9 x 128 → 936 (bas hors
cadre, comme la série).

## 3. Cohérence des faits
- 5,0 / 13 avis (Garance), 4,8 / 212 avis (Lys) ; résultat 41 avis « en 2 mois » (28 avis pour environ 200 clientes
  en 8 semaines, soit 14 % : plausible).
- Heures : décembre, nuit à 17:30 ; encaissement 17:30, envoi 19:30 (2 h, avant 20 h : lib/avis.ts) ; l'iPhone affiche
  19:30, « Aujourd’hui 19:30 » ; la boutique ferme entre les deux (19:00).
- SMS exact du brief : « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance :
  https://vokio.fr/a/k7Qm2 », expéditeur « Vokio ».
- Saisie : planche `assets/captures/saisie-planche-ines.png` fabriquée par `outils/saisie_ines.py` (vraies captures,
  bande du prénom et ligne de confirmation rendues par le banc CSS de l'app, étalonnage 99 dB = identique au pixel).
- Prix et adresse : « Dès 19,99 € par mois », « vokio.fr/avis » (minuscules : /AVIS répond 404).

## Série 2 (BRIEF-METIERS-2, 14/12/2026) : recettes

- **Ajouter un métier** : une fiche `metiers/<code>.json` (textes, SMS ≤ 160 caractères, chiffres ; `vavis` vide pour un
  voisin sans nombre d'avis, `devinez` pour une autre 3e ligne, `quand: "demain"` pour un envoi reporté), une planche de
  saisie (`/root/.pwtest/bin/python outils/saisie_ines.py <Prénom> <HH:MM> saisie-planche-<code>.png [aujourd’hui|demain]`),
  un module de dessin `composition/metiers/<code>.js` (API et repères dans `composition/metiers/_modele.js`), ses sons
  dans `outils/son.py` (`EVT_NOUVEAUX`, `VIE_NOUVEAUX`), puis `bash outils/produire.sh <code>`.
- **Vitesses** : `/root/.pwtest/bin/python outils/vitesse.py <code> [--json …]` mesure chaque mouvement (px par image
  d'un repère fixe, zoom en % par image, départ) ; plafond commun 193 px/i (panoramique de la v1, jugé bon) ; tableau
  avant/après dans chaque CONTROLE.md (`VN_ICI=<archive>` pour mesurer une ancienne version).
- **Courbes** : caméra en sinus, travellings avant/arrière en distance géométrique (`dolly()`) ; sortie de boutique 1,1 s,
  poussées 1,0 s, tablette 0,6 s, iPhone 0,7 / 0,6 s, recadrage « C’est noté » 0,6 s.
