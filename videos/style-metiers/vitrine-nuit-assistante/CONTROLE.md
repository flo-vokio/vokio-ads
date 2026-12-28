# Contrôles · Vitrine de nuit · assistante · garage

Fichier contrôlé : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/garage.mp4`, **v11 (24/12/2026)**,
md5 `8efc760cdba1475f2d346f7a530f9263` (`images/md5.txt`). H.264 1080 × 1920, 30 i/s, **882 images = 29,40 s**.
Archives : `archives/garage-v8.mp4`, `garage-v9.mp4`, `garage-v10.mp4`.

## 0. v11 : audit de la v10 (7/10, « publiable avec trois corrections »), récit inchangé

| Point | Correction | Mesure sur le MP4 v11 |
|---|---|---|
| Bloquant 1 : sous-titre sur les horaires du vitrage (5,27-5,43 s) | Le 1er sous-titre attend que le vitrage ait quitté le cadre (départ = passage de la porte − 0,55 s) | dernière image avec les horaires : 163 (5,43 s) ; le sous-titre commence à s'écrire à l'image 166 (5,53 s) ; lisible 6,00 → 8,13 s (2,13 s) |
| Bloquant 2 : saut sec vers la carte ivoire | Montée au blanc progressive pendant la poussée dans l'ampoule (point solaire du wordmark) : l'ivoire monte sur 8 images, le wordmark n'apparaît qu'ensuite | images 774 → 782 : luminance 44 → 64 → 101 → 144 → 181 → 208 → 226 → 237 → 241, contraste (écart-type) 31 → 6 sans palier |
| Bloquant 3 : accroche hors zone sûre, mention absente | L'iPhone de l'appel reste 280 px plus bas que l'iPhone du SMS (120 px plus haut que la v10) et ne remonte plus ; la mention est visible dès l'image 0, au-dessus de l'iPhone (y 596, entre la phrase et les appliques), puis reprend sa place quand il sort | texte blanc de l'écran d'appel : y 900 → 1156 (nom), « appel… » / durée ≈ 1175-1205 : dans y 270-1248 ; mention présente à l'image 0 (écart-type de sa zone 17,6 contre ≈ 3 pour le fond) |
| Approche de la tablette qui s'arrête sec (9,3 s) | Courbe « smootherstep » (vitesse en q²(1−q)²) | décélération de 5,3 %/i à 0,01 %/i sur 14 images (265-279) ; pic 7,3 %/i |
| Recul depuis la tablette trop vif, iPhone collé | Recul allongé à 2,9 s ; 0,3 s de calme avant la montée de l'iPhone | recul 4,44 %/i au plus (v10 : 7,5) ; fin du recul 16,58 s, iPhone 16,88 s |
| Rideau en 0,5 s | Rideau en 1,3 s, courbe en plateau | 23,53 → 24,83 s |
| Case de Karim à ≈ 07:44 | La position du bloc est relevée sur les images du banc (différence avant / après), et l'agenda est décalé de façon fixe (identique au pixel avant et après) | haut de la case sur la ligne 08:00, bas sur 09:00 (`images/vue-iphone.png`, gros plan) |
| Qui parle, sans le son | Le client en romain, l'assistante en italique (la 2e ligne de la série) | « J’ai un bruit bizarre au freinage. » en romain ; « Je peux vous proposer huit heures. » et « Parfait, je vous note ça. » en italique |

Contrôles généraux v11 : aucun flash ; −13,8 LUFS, crête −1,5 dBTP ; image figée la plus longue 0,33 s ; passage de la
porte 1,19 %/i ; textes : accroche 1,87 s, appel 3,07 s, « À sa place, Vokio décroche. » 1,90 s, sous-titres 2,13 /
2,17 / 1,87 s, bloc 1,87 s, SMS 4,63 s, « 08:00. Il est déjà là. » 1,87 s, carte de fin 2,93 s.

Les sections suivantes décrivent la v10 (corrections de l'audit de la v9), toujours valables.

## 1. v10 : audit de la v9 (6/10), consigne « si ça fait trop IA, simplifier » : on retire

| # | Demande | Ce qui a changé | Mesure sur le MP4 v10 |
|---|---|---|---|
| 1 | Pneus qui flottent derrière la tablette | Supprimés : ma pile au pied du comptoir et la pile du mur du fond. Le tableau des clés est dessiné dans le plan du mur (Z 1860) et ne glisse pas par rapport à lui : gardé | poussée et recul vérifiés image par image (7,6-9,4 s, 13,3-15,0 s) : plus aucun objet entre le pied et le mur ; le haut de la tablette ne monte jamais au-dessus de y 500 (la hauteur de caméra suit la distance pendant l'entrée et la sortie) |
| 2 | L'appel dès l'image 0, le voisin raccourci ou supprimé | Plus de voisin ni de messagerie. Image 0 : l'iPhone du client appelle « Garage du Rond-Point » (« appel… ») devant le rideau baissé, l'enseigne au-dessus, avec « 19:40. Le garage est fermé. » et la tonalité (1,5 s) en même temps. Au déclic (1,85 s), la durée tourne, l'iPhone remonte, puis « À sa place, Vokio décroche. » | à l'image 0, l'appel, le rideau et la phrase sont visibles ensemble ; la caméra avance dès l'image 0 ; nom lisible 2,13 → 4,50 s |
| 3 | Milieu muet et noir | Les répliques réelles sont sous-titrées une à une : « J’ai un bruit bizarre au freinage. » (5,12 s), « Je peux vous proposer huit heures. » (7,94 s), « Parfait, je vous note ça. » (10,76 s). Chaque extrait part 0,05 s après son sous-titre. L'écran de la tablette éclaire plus loin dans la pièce. L'approche intérieure passe à ≈ 1,4 s. La réponse du client n'est pas utilisable dans l'enregistrement (65,2-65,7 s, à −28 dB) : on finit sur « Parfait, je vous note ça. » (66,80-67,60 s, réel) et la pose du bloc. Fondu final de la musique : 1 s | sous-titres lisibles 2,13 / 2,13 / 1,83 s ; luminance de la pièce 33-35 (v9 : 15, avec 81 % des pixels sous 20 ; v10 : 45-48 %) |
| 4 | Écran Messages vide | La bulle est à l'écran dès la première image où l'iPhone est visible, sans fondu | entrée de l'iPhone à 14,78 s, image par image : la bulle monte avec lui |
| 5 | SMS : poussée douce et continue, 4,5-5 s, motif et date mis en avant | Poussée continue ×1,00 → ×1,10 vers « Diagnostic freinage, le vendredi 18 décembre à 08:00 » (date soulignée par iOS), texte inchangé | bulle lisible 15,43 → 20,07 s (4,63 s) ; jamais immobile (0,7 px/i au plus, mouvement sur 4,47 s des 4,50 s) |
| 6 | Agenda : titre, bloc, bouton coupé ; enseigne voisine ; prix | La phrase « Le rendez-vous est dans l’agenda » est retirée : la réplique « Parfait, je vous note ça » et le bloc disent la même chose. Le bloc Karim monte de 46 px et se pose (0,3 s). L'agenda est défilé jusqu'à la grille (banc `agenda_banc.py`) : l'en-tête et « Revenir à aujourd’hui » sont hors de l'écran, jamais coupés. Plus de voisin, donc plus d'enseigne qui baisse. Fin : « Dès 59 € par mois, sans engagement » | bloc lisible 11,77 → 13,50 s ; carte de fin 2,93 s |
| | Durée ≤ 30 s | | **27,30 s** |

## 2. Synthèse des contrôles

| Contrôle | Mesure | Règle | |
|---|---|---|---|
| Flashs | aucun | 0 | OK |
| Sonie | −14,1 LUFS, crête −1,5 dBTP | −14 ± 0,5 ; ≤ −1 | OK |
| Image figée la plus longue (hors fin) | 0,27 s | ≤ 1,5 s | OK |
| Luminance de l'accroche (0,3 s) | 50,6 | ≈ 38 (référence) | OK |
| Passage de la porte (± 0,4 s) | 0,3 px/i, 1,67 %/i | doux | OK |
| Poussée rue → comptoir (au plus) | 12,0 %/i | référence 12,3 | OK |
| Traversée de la boutique en sortie | 0,97 s, 34,7 px/i, 7,5 %/i | 0,9-1,2 s | OK |
| Cadrage plein écran iPhone | textes x ≥ 154 ; heures de l'agenda à x ≈ 150 | x 150-930 | OK (`images/vue-iphone.png`) |

## 3. Durées lisibles mesurées

| Texte | De → à (s) | Lisible (s) | Grille (s) |
|---|---|---|---|
| « 19:40. / Le garage est fermé. » (sur l'appel) | 0,00 → 1,87 | 1,87 | ≥ 1,6 |
| écran d'appel « Garage du Rond-Point » | 2,13 → 4,50 | 2,37 | ≥ 1,2 |
| « À sa place, / Vokio décroche. » | 2,53 → 4,40 | 1,87 | 1,85 |
| « J’ai un bruit bizarre au freinage. » | 5,60 → 7,73 | 2,13 | 2,10 |
| « Je peux vous proposer huit heures. » | 8,40 → 10,53 | 2,13 | 2,10 |
| « Parfait, je vous note ça. » | 11,27 → 13,10 | 1,83 | 1,85 |
| bloc « Karim / 08:00 · Diagnostic freinage » | 11,77 → 13,50 | 1,73 | ≥ 1,2 |
| SMS | 15,43 → 20,07 | 4,63 | 4,5-5 |
| « 08:00. / Il est déjà là. » | 21,33 → 23,20 | 1,87 | 1,85 |
| carte de fin | 24,37 → 27,30 | 2,93 | ≥ 2,9 |

## 4. Vitesses mesurées (px par image, % de grossissement par image)

| Mouvement | Début (s) | Durée (s) | v max | zoom max |
|---|---|---|---|---|
| accroche (bouge dès l'image 0) | 0,00 | 1,60 | 0,1 | 0,01 |
| l'iPhone remonte au décroché | 1,60 | 0,60 | 35,4 | 2,94 |
| poussée rue → porte → comptoir (un travelling) | 4,72 | 3,00 | 264,1 * | 12,04 |
| dont le passage de la porte | 5,67 | 0,80 | 0,3 | 1,67 |
| travelling dans l'écran | 7,72 | 1,60 | 14,7 | 6,01 |
| pose + lente approche | 9,32 | 3,96 | 0,2 | 0,16 |
| sortie écran → rue | 13,28 | 1,70 | 54,8 | 7,51 |
| montée / lecture / descente de l'iPhone (SMS) | 14,78 / 15,48 / 19,98 | 0,7 / 4,5 / 0,8 | 108,0 / 0,7 / 94,8 | 4,14 / 0,04 / 0,03 |
| poussée finale dans l'ampoule | 23,35 | 0,57 | 210,4 * | 8,94 |

\* Pics isolés de la mesure : au départ de la poussée, l'iPhone qui sort et les lames rayées du rideau ; pendant la
poussée finale, le capot de la voiture qui sort par le bas. À l'image par image, les mouvements sont réguliers.

## 5. Ce qui reste discutable

- Le contrepoint du voisin (prévu au brief) est retiré, à la demande, pour la clarté.
- La voiture du matin : le haut est dans la zone sûre, les roues sont sous y 1248.
- La voix du client est celle de l'enregistrement public de la démo (un vrai appel).
- L'agenda est le banc de la vraie CSS de l'app, avec des données fictives, défilé jusqu'à la grille.
- La mention « Établissements fictifs » est masquée par l'iPhone pendant l'appel (0-5,2 s) et pendant le SMS.

## 6. Historique

Audit v2 : 6/10 · contre-audit v5 : 6,5/10 · audit v8 : 6/10 · audit v9 : 6/10 (`AUDIT-v8.md` et `AUDIT-v9.md`
dans le dossier de livraison). La v10 reste à réauditer par un agent neuf (pas lancé ici).

## Planches et mesures

- `images/contact.png` (copie : `…/vitrine-nuit-assistante/garage-planche.png`), `images/vue-iphone.png`, `images/zones.png`
- `images/mesures.json`, `images/vitesses-mp4.json`, `images/flashs.txt`, `images/sonie.txt`, `images/md5.txt`


---

# Barbier et onglerie v2 (28/12/2026) : audit `AUDIT-barbier-onglerie-v1.md` (barbier 7/10, onglerie 8,5/10)

v1 archivées (`archives/barbier-v1.mp4`, `archives/onglerie-v1.mp4`) ; son et minutage inchangés (pistes audio de la v1
recollées, MD5 audio identiques ; `minutage.js` identiques) ; 900 et 850 images.

- **Barbier, agenda (bloquant)** : Mathis 12:00 et Noah 18:00 passés à 45 min ; capture refaite : les deux lignes de chaque
  bloc sont entières (Mathis, Hugo, Lucas, Théo, Noah) ; 15 h, 16 h et 17 h libres avant la pose ; contrôlé à 12,0 s.
- **Barbier, enseigne tournante** : ombre portée sur le mur, deux pattes murales (platine vissée + bras jusqu'aux embouts,
  en haut et en bas), plus de tige dans le vide ; contrôlé de nuit (4,9 s) et de jour (25,0 s).
- **Barbier, fauteuil** : la colonne monte sous l'assise (plus de vide) ; contrôlé à 5,73 s.
- **Onglerie, chaise** : le dossier descend jusqu'à l'assise (même dessin à toutes les profondeurs) ; contrôlé à 5,73 s,
  14,8 s et 23,33 s.
- **Mention** : elle ne réapparaît en haut qu'au départ du 1er sous-titre (barbier 5,52 s, onglerie 5,27 s), une fois les
  horaires de la porte sortis du cadre ; plus rien à 5,37 s ni à 5,10 s ; contrôle mention contre décor : 0 % ; contraste
  sous 3:1 seulement pendant son fondu d'entrée (3-4 images).
- Contrôles : aucun flash ; −13,7 / −13,8 LUFS ; durées lisibles toutes OK ; md5 barbier 89af4ab8b93fdbb8f7e860bc492d7ded,
  onglerie c741e97f20d95c0b1d15410983cbbd4b.
- Série Réputation (`../vitrine-nuit/`, non modifiée) : même code pour l'enseigne tournante (tige pendante, aucune fixation,
  visible dans `barbier.mp4` à 6,0 s, gros plan de la façade) et pour la chaise (dossier 24 unités au-dessus de l'assise ;
  dans `onglerie.mp4` la jonction est cachée par la table à 14,5 s et la chaise est lointaine à 1,0 s).

# Barbier et onglerie v1 (27/12/2026) : même gabarit que institut v4 / coiffure v4

`bash outils/produire.sh barbier|onglerie` ; fiches `fiche-barbier.json`, `fiche-onglerie.json` ; boutiques de la série
Réputation (dessinées par la composition, rien de modifié dans `../vitrine-nuit/`). Les trois films livrés ne sont pas
rendus à nouveau (chaque ajout est conditionné : `mention_haute`, sous-titres de 3 lignes, délais de la fiche).

## Barbier du Cours · `barbier.mp4` (md5 1c166581e8f0fc45a56f1da10820c007, 900 images = 30,00 s, −13,7 LUFS)

- Répliques (appel-barbier.mp3 → film) : accueil 0,12-0,61 + 1,285-2,99 s → 1,85 s (sans « Nina ») ; client
  « Est-ce que vous aurez de la place demain pour une coupe et barbe en fin de journée ? » 5,57-6,98 + 7,50-8,72 +
  9,03-9,89 s → 5,54 s (« euh » 7,06-7,42 et la pause après « barbe » retirés, fondus croisés de 40 ms, coupe avant
  « plutôt ») ; assistante « Demain à quinze heures, seize heures ou dix-sept heures. » 14,55-16,91 s → 9,34 s ;
  client « Seize heures, s’il vous plaît. » 19,27-20,23 s → 12,46 s (après le « euh », attaque de 20 ms).
- Heures : porte MAR – SAM 9 h – 19 h ; appel vendredi 15 janvier à 19:20, SMS 19:21 ; rendez-vous samedi 16 janvier
  16:00 « Coupe et barbe » (Théo, jamais prononcé) ; agenda 12:00-19:00, 15 h, 16 h et 17 h libres avant la pose ;
  lendemain « 15:55. Son fauteuil l’attend. » (8,0:1).
- SMS : « Bonjour Théo, votre rendez-vous est confirmé : Coupe et barbe, le samedi 16 janvier à 16:00, Barbier du Cours.
  Pour annuler, appelez-nous. - Vokio ». Fin : « Dès 59 € par mois, sans engagement », vokio.fr/barbier (x 247-783).

## L’Atelier des Ongles · `onglerie.mp4` (md5 45ea8de01b78b03f9c273cad99f9d7fb, 850 images = 28,33 s, −13,8 LUFS)

- Répliques (appel-onglerie.mp3 → film) : accueil 0,12-0,79 + 1,61-3,85 s → 1,85 s (sans « Lola ») ; cliente
  « Est-ce que vous avez une disponibilité pour demain à onze heures ? » 21,98-24,92 s → 5,29 s (après le « euh ») ;
  assistante « Oui, c’est possible. » 28,15-29,12 s → 8,50 s ; cliente « Oui, c’est parfait. » 33,86-34,88 s → 10,57 s.
- Heures : appel vendredi 15 janvier à 19:30, SMS 19:31 ; rendez-vous samedi 16 janvier 11:00 « Pose de
  semi-permanent » (Blandine) ; agenda 09:00-16:00, 11 h libre avant la pose ; lendemain « 10:55. Sa table est
  prête. » (8,0:1).
- SMS (gabarit réel : apostrophe droite après filtrage GSM-7) : « Bonjour Blandine, votre rendez-vous est confirmé : Pose
  de semi-permanent, le samedi 16 janvier à 11:00, L'Atelier des Ongles. Pour annuler, appelez-nous. - Vokio ». Fin :
  vokio.fr/onglerie (x 230-801).

## Contrôles (les deux films)

- Texte contre décor, image par image (capture avec et sans les textes au même instant, contours du décor sous le
  texte) : accroche, décroche, trois sous-titres, lendemain : 0 % partout (étalonnage : le garage v14 donnait 2,03 % à
  5,79 s). Mention : 0 % (une image sur deux) ; elle se tient au-dessus des sous-titres (y 205-241) de la fin de l'appel
  au recul, parce que le comptoir, le socle et le pied de la tablette balaient le bas de l'image ; contraste minimal
  4,18:1 (barbier), 3,78:1 (onglerie), aucune image sous 3:1.
- Sous-titres de 3 lignes en 60 px : au moins 30 px au-dessus du haut de la tablette. Textes dans x 154-914.
- Écran de la tablette : surface saturée de 90 % à 10 % en 5 (barbier) / 8 (onglerie) images à l'entrée ; au recul,
  le calque net s'efface en 3 à 4 images puis la lueur revient en 8 images. Heures de l'agenda à x 155-174.
- Durées lisibles toutes OK ; SMS 4,53 s ; aucun flash ; image figée la plus longue 0,50 / 0,47 s ; dérive d'ouverture
  0-1,5 s : 1,5 % (barbier), 4,6 % (onglerie).
- Transcription locale du film : barbier « Est-ce que vous aurez de la place demain pour une coupée barbe en fin de
  journée ? », « Demain à 15h, 16h ou 17h. 16h s'il vous plaît. » (« seize heures » isolé est mal compris par le petit
  modèle à travers la bande téléphone) ; onglerie « Oui c'est possible. », « Oui, c'est parfait. », « …pour demain à 11h ? ».

## Ce qui n'est pas tenu ou reste discutable

- Onglerie : la prestation (« Pose de semi-permanent ») n'est pas dite dans le film (elle est à l'agenda et au SMS).
- Barbier : 30,00 s pile ; pour tenir, la sortie part avec le dernier sous-titre et le lendemain est resserré.
- Le « euh » retiré du barbier est coupé en pleine voyelle (« demain-euh ») : fondu croisé de 40 ms.

# Garage v15 (26/12/2026) : les néons ne traversent plus le 1er sous-titre

Contrôle du coordinateur sur la v14 : pendant la poussée (≈ 5,7-6,5 s), les réglettes du plafond passaient sur
« J'ai un bruit bizarre au freinage. » (image 186 : une barre sur la ligne de base). v14 archivée :
`archives/garage-v14.mp4`.

- Réglettes : rangées à Z 1200 / 1330 / 1440 (au lieu de 1220 / 1440 / 1660), suspendues 14 unités plus haut (monture
  Y 840-850, tube 848-854) ; même échelle, même nombre ; minutage inchangé ; piste son de la v14 recollée telle quelle
  (MD5 audio identique c8ecbc8b…), 882 images.
- Distance minimale néon / bande de texte (y 280-520), calculée à chaque image sur la caméra de la composition (x 150-930) :
  « À sa place, Vokio décroche. » 335 px ; sous-titre 1 **50 px** (v14 : 0, chevauchement de 5,62 à 6,25 s) ;
  sous-titre 2 1 531 px ; sous-titre 3 6 311 px (néons hors cadre). Planches image par image : sous-titre 1 (5,6-6,6 s à
  30 i/s, v14 contre v15), puis à 10 i/s la phrase « décroche » (2,0-4,7 s), la fin du sous-titre 1, les sous-titres 2 et 3
  avec le gros plan (8,3-13,8 s) et le recul (13,7-16,6 s).
- Écart avec la v14 : images identiques sauf 5,23-5,97 s (poussée), 15,80-16,67 s (recul dans la boutique) et
  24,6-26,0 s (réglettes allumées vues par la porte au matin, toujours visibles) ; ailleurs ≤ 0,47 niveau.
- Contrôles : aucun flash ; −13,8 LUFS, crête −1,4 dB ; durées lisibles toutes OK ; md5 7b9565f742e61c6298a53859afcdb9bd.

# Série (26/12/2026) : garage v14, institut v4, coiffure v4 après l'audit de la série (6 / 7 / 7,5)

Audit : `AUDIT-serie-v1.md`. Archivées : `archives/garage-v13.mp4`, `archives/institut-v3.mp4`, `archives/coiffure-v3.mp4`.

## Garage (md5 ddf09bdbe41303e7dd363739f9f36f69, 882 images, −13,8 LUFS, aucun flash)

- **G1 fin coupée** : extrait 66,80-67,735 s (v12/v13 : 67,76). « ça » = 67,66-67,71 s (horodatage whisper par jeton),
  « pour » commence à 67,82 s. Film : « ça » 12,07-12,11 s, fondu 12,095-12,135 s, plus rien au-dessus de −60 dB après
  12,135 s (v13 : 12,160 s). Transcription du film 11,3-13,0 s : v13 « Parfait, je vous nage ça pour… » ; v14
  « Parfait, je vous n'aide pas. » (plus de « pour » ; « note ça » reste mal transcrit par le petit modèle).
- **G2 « proposer / huit heures »** : c'est un seul extrait de la voix d'origine, qui marque une pause de 0,18 s
  (61,85-62,03 s, jusqu'à −66 dB). v14 : la pause est raccourcie de 0,10 s (60,56-61,895 + 61,995-62,355 s), raccord en
  fondu croisé de 20 ms (aucun trou) ; creux le plus bas entre les deux mots : −47 dB (v13 −66 dB). Transcription du film
  8,3-10,3 s : « Je peux vous proposer 8 heures ? » (v13 et v14). Sous-titre : « Je peux vous proposer huit heures ? ».
- **G3** : sous-titre du client décalé de +0,10 s (5,62 s ; la voix ne bouge pas, attaque audible du « J' » à 5,58-5,78 s).
- **M5 aube** : à 24,6 s, ciel RVB 50/53/66 → 56/62/80, rue 13/12/17 → 21/24/32 ; « 08:00. Il est déjà là. » 9,1:1.

## Les trois films

- **M1 mention** : couleur lue sur l'image même (luminance médiane du fond sous la mention : blanc cassé #F2EFE8 en
  dessous de 0,20, brun-noir #1E1B18 au-dessus). Captures de l'agenda en data URI (`captures.js`) pour que le canvas
  reste lisible. Mesure à chaque image où elle est visible (hors iPhone du SMS et changement de place) : contraste
  minimal garage 4,56:1, institut 3,79:1, coiffure 3,82:1 (médianes 12,6 / 9,8 / 9,8) ; aucune image sous 3:1.
- **M2 lumière de l'écran** : la lueur de l'écran du décor s'éteint d'abord (largeur projetée 245 → 620 px, courbe
  cubique), puis le calque net apparaît (560 → 820 px). Surface saturée (> 235) de 90 % à 10 % : v13/v3 en 0 à 1 image ;
  v14/v4 en 4 à 5 images à l'entrée et 5 images à la sortie (garage 8,13-8,27 / 15,27-15,43 s ; institut 8,00-8,13 /
  15,40-15,57 s ; coiffure 8,13-8,30 / 15,73-15,90 s) ; luminance moyenne de l'écran : plus forte variation d'une image
  3,2 à 5,9 niveaux (v13/v3 : 7,0 à 7,6, avec le saut).
- **M3 heures de l'agenda** : gros plan 20 px plus à droite : heures à x 174 au début du gros plan, 155-156 à la fin de la
  lente approche (v13/v3 : 154 → 134-135).
- **Dates (janvier 2027)** : garage, appel jeudi 14 janvier au soir, SMS « le vendredi 15 janvier à 08:00 » ; institut
  et coiffure, appel vendredi 15 janvier au soir, SMS « le samedi 16 janvier à 16:00 / 10:00 » ; agendas du banc au
  vendredi 15 / samedi 16 janvier (14/01/2027 jeudi, 15/01 vendredi, 16/01 samedi : vérifié).

## Institut (md5 f177c5312198dd5cada8a801b37127f1, 895 images) et coiffure (md5 e65d304fcca02f9a2daa83f759967ca6, 890 images)

- **M4 chutes** : « 15:55. Tout est prêt pour elle. » (lisible 2,20 s) et « 09:55. Son fauteuil l’attend. » (1,73 s),
  encre sombre comme en v3.
- **I2 agenda** : grille cadrée de 12:00 à 19:00 (v3 : 14:00-19:00, 23 % de l'écran vide) ; bloc Blandine 16:00 au milieu.
- **I3 titre** : lisible 1,70 s (v3 1,60 s ; règle 1,6).
- Toutes les durées lisibles OK (outils/mesure.py) ; −13,8 LUFS ; aucun flash ; image figée la plus longue 0,43 / 0,47 s.

# Garage v13 (26/12/2026) : le comptoir ne se déplie plus (même correction que les déclinaisons v3)

v12 archivée : `archives/garage-v12.mp4`. Seul changement : la caméra figée à la pose du plan large (z 1130) et le zoom
uniforme `Z2`, de l'entrée dans l'écran (7,72 s) au retour au plan large pendant le recul, puis reprise de la caméra 3D
à la même pose (aucun saut). `film/minutage.js` identique à la v11/v12 ; image rendue puis piste son de la v12 recollée
telle quelle (flux audio copié : MD5 audio identique 92b74829…), 882 images comme la v12.

- **Plateau du comptoir** (profondeur visible du dessus / largeur de l'écran de la tablette, calculée sur la caméra de la
  composition, une valeur par 0,1 s sur 7,6-9,7 s et 13,7-16,6 s) : v12 de 0 à 0,85 à 8,8 s, 1,59 à 9,0 s, 2,56 au
  gros plan, 0,93 à 14,4 s ; v13 **0 partout** (le dessus n'est jamais vu : seule reste la tranche avant, 0,07 de la
  largeur de l'écran, constante). Le socle garde son rapport 30:4.
- **Contrôle image par image** : entrée 7,7-9,4 s et recul 13,7-16,6 s (v12 contre v13 aux mêmes instants).
- **Écart avec la v12 hors de ces passages** : 0,00 niveau en moyenne (max 0,12) ; les images ne diffèrent que de 8,10 à
  15,43 s (max 18,7 niveaux, au gros plan).
- Vitesses : tablette 7,3 %/i (v12 7,3), sortie 4,4 %/i ; aucun flash ; −13,8 LUFS, crête −1,4 dB ; image figée la plus
  longue 0,33 s ; md5 dfceb0dda360d77071f4d8ce1b839707.

# Déclinaisons v3 (26/12/2026) : institut et coiffure après l'audit v2 (5 et 6/10)

Audits : `AUDIT-institut-v2.md`, `AUDIT-coiffure-v2.md` (dossier de livraison). v2 archivées : `archives/institut-v2.mp4`,
`archives/coiffure-v2.mp4`. Garage non touché (chaque changement est conditionné aux déclinaisons).

- **1. Comptoir qui « se déplie » (bloquant)** : la cause est la caméra 3D qui s'approche à 21 unités du plateau
  (Y 1240) en restant au-dessus. Le garage a exactement la même géométrie et le même défaut (ses images à 8,0-9,0 s
  montrent le même plateau qui s'ouvre) : reprendre sa caméra n'aurait rien corrigé. v3 : de l'entrée dans l'écran
  jusqu'au retour au plan large de l'accueil, la caméra 3D reste à la pose du plan large (z 1130) et l'image est
  zoomée d'une échelle UNIFORME (`Z2` dans `P()` et `plan()`), calée pour que la tablette suive exactement le même
  rectangle qu'avant (calque DOM et gros plan de l'agenda inchangés). Le plateau reste une tranche, le socle un trait
  (rapport 30:4 conservé), le mur et le comptoir grandissent ensemble. Au recul, la vraie caméra 3D reprend quand elle
  repasse z 1130 (même pose : aucun saut). Contrôlé image par image (institut 7,4-9,2 s et 13,7-16,6 s ; coiffure
  7,7-9,5 s et 14,1-17,0 s). Vitesses inchangées (tablette 7,2 %/i, sortie 5,8 %/i).
- **2. Phrase du lendemain** : encre #262019, aucune ombre : contraste 8,0:1 mesuré (texte L 0,012, mur L 0,451 ;
  v2 1,9:1). 2e ligne ramenée à x ≤ 652 (corps ajusté après chargement des polices) : fin du texte x 645, plaque de rue
  x 776 : 131 px de marge (les deux films). Institut : « Le créneau est réservé. » (« pris » était ambigu, audit).
  Mesure de lecture : 1,93 s (institut), 1,97 s (coiffure), règle 1,85 s.
- **3. Fin de « épilation »** : extrait prolongé de 9,82 à 9,92 s (creux, avant « s'il vous plaît ») : 50 ms avant la fin
  −44 dB sous la crête de l'enregistrement (v2 −15 dB), 40 ms avant −42 dB (v2 −17 dB).
- **4. « À seize heures, c'est disponible »** : gardé. L'enregistrement n'a aucun « je peux vous proposer ». La cliente
  dit bien « Vers seize heures. » (40,88-41,80 s), mais isolé, il est mal compris (la transcription locale entend « vers
  2 heures ») et l'ajouter (+1 s) pousserait l'institut au-delà de 30 s.
- **5. Ouverture** : l'iPhone de l'appel pousse dès l'image 0 (échelle 1 → 1,061, départ rapide) : dérive mesurée de 0 à
  1,5 s : 2,10 % (institut), 1,60 % (coiffure) ; v2 0,08 %. (Le garage mesure 0,02 % sur la même fenêtre : il n'était
  pas la référence de mouvement.) Image figée la plus longue : 0,43 s / 0,47 s.
- **6. Accueil non sous-titré** : non fait. Le nom est déjà écrit deux fois à l'écran au même moment (enseigne, écran
  d'appel) sous « À sa place, Vokio décroche. » ; un sous-titre de plus ferait quatre textes. Les extraits d'accueil sont
  coupés dans des silences (−60 dB et moins). Pas d'extrait plus propre pour le « j'aimerais » traînant de l'institut :
  toute coupe dans 6,33-9,92 s casse « d'épilation » (vérifié par transcription).
- Écran d'appel iOS : inchangé (consigne).

| Film | md5 | Images | Sonie | Flashs |
|---|---|---|---|---|
| institut.mp4 | 39f4e8a2fb655c4522fd1de5c15c4517 | 885 (29,50 s) | −13,8 LUFS, −1,5 dB | aucun |
| coiffure.mp4 | 39b1807ab0a914e24760bd1e9ed37bf1 | 897 (29,90 s) | −13,8 LUFS, −1,5 dB | aucun |

Durées lisibles (toutes OK) : institut accroche 1,60 · appel 3,27 · décroche 1,90 · sous-titres 3,17 / 1,90 / 1,40 · bloc
1,77 · SMS 4,53 · lendemain 1,93 · fin 2,97 s. Coiffure 1,87 · 3,50 · 1,87 · 2,43 / 2,53 / 1,70 · 2,00 · 4,53 · 1,97 · 2,93 s.

# Garage v12 (26/12/2026) : le son seul (coupes de voix)

Demande du coordinateur après la v2 des déclinaisons : coupe sèche à 10,17 s (fin de « huit heures », la voix tombait
d'environ 10 dB en 5 ms sous la musique). v11 archivée : `archives/garage-v11.mp4`.

- **Image inchangée, bit pour bit** : la piste vidéo de la v11 est recopiée telle quelle (`son.py --livrer
  archives/garage-v11.mp4`). MD5 des images décodées identique (b7dab2ea9d9cf3e748ef4242e389e231), 882 images.
  `film/minutage.js` est identique à la v11 : la fiche fige la pose du bloc (`voix_fin_pose` 12,01).
- **Son** : −13,8 LUFS, crête −1,4 dB (v11 : −13,9 / −1,5). Fondus de 40 ms (v11 : 20 ms) ; la musique remonte après
  la vraie fin de la dernière réplique.
- **Fins d'extrait** (appel-garage.mp3 ; niveau RMS 10 ms au point de coupe ; niveau 20 ms avant le fondu ; plus forte
  chute en 5 ms partant d'un niveau ≥ −40 dBFS) :

| Extrait | v11 | v12 |
|---|---|---|
| accueil 1 (« Bonjour, ») | 0,700 s · −65 dBFS · aucune chute | inchangé |
| accueil 2 (« … Garage du Rond-Point ! ») | 3,550 s · −78 dBFS · aucune chute | inchangé |
| client 1 (« J'ai un… ») | 7,400 s · −17 dBFS · −16 avant · 11 dB/5 ms | 7,815 s · −40 dBFS · −31 avant · 9 dB/5 ms |
| client 2 (« bruit bizarre au freinage ») | 10,320 s · −33 dBFS · −22 avant · 11 dB/5 ms | 10,430 s · −49 dBFS · −47 avant · aucune chute |
| assistante (« Je peux vous proposer huit heures ») | 62,400 s · −19 dBFS · 10 dB/5 ms (film 10,17 s) | 62,355 s · −39 dBFS · 9 dB/5 ms (film 10,19 s) |
| assistante (« Parfait, je vous note ça ») | 67,600 s · −23 dBFS · −14 avant · 13 dB/5 ms (coupait « note ») | 67,760 s · −36 dBFS · −22 avant · 5 dB/5 ms |

- Débuts : client 6,62 s (attaque, v11 6,70 s en pleine syllabe), assistante 60,56 s (creux −64 dBFS, v11 60,62 s).
- Relues par transcription locale : « J'ai un bruit bizarre au freinage. », « Je peux vous proposer 8 heures. ».
- Aucun chevauchement : fins 4,50 / 8,02 / 10,18 / 12,17 s, départs suivants 5,57 / 8,39 / 11,21 s.
- Ce qui ne passe pas la règle ≤ −42 dBFS : trois fins tombent en parole continue, sans creux plus profond, et le texte
  et les heures des sous-titres sont figés par l'image : 7,815 s (−40), 62,355 s (« neuf heures » suit sans pause, −39),
  67,76 s (« pour Florian » suit, −36). Ce sont les creux les plus profonds disponibles ; la chute qui reste à 62,355 s
  est surtout la fin naturelle de « heures » (la source perd 11 dB en 20 ms à cet endroit).

# Déclinaisons v2 (26/12/2026) : institut et coiffure après l'audit v1 (5,5 et 6/10)

Audits : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/AUDIT-institut-v1.md`, `AUDIT-coiffure-v1.md`.
v1 archivées : `archives/institut-v1.mp4`, `archives/coiffure-v1.mp4`. Relancer : `bash outils/produire.sh institut|coiffure`.

## Commun aux deux films

- **Porte fantôme (bloquant)** : la porte ne bouge plus (`sortie.porte/clochette/loquet` = 999, `anglePorte` = 0), plus de
  clochette ni de loquet au son. Le lendemain est une vitrine de jour immobile, lumières allumées avec le jour, lente
  poussée puis poussée finale vers l'ampoule. Phrases factuelles, sans arrivée promise : « 16:00. Le créneau est pris. »,
  « 10:00. Le fauteuil est réservé. » (le fauteuil se voit dans la vitrine). Contrôle image par image (porte recadrée à
  10 i/s sur tout le lendemain) : battant, poignée, vinyle et reflets suivent le seul travelling, aucune déformation.
- **iPhone du SMS sur la vitrine de jour** : l'iPhone descend (0,8 s) sur la nuit floue ; le jour se lève ensuite
  (`tel.jour` = sortie + 0,55 → + 0,95 s, sous le flou) ; le monde redevient net quand l'iPhone a quitté le cadre
  (`tel.net` = sortie + 0,8). Vérifié à 10 i/s : aucune image avec l'iPhone et la façade de jour nette ensemble.
- **Mention « Établissements fictifs »** sur l'accroche : #A8A296 (v1 #6F695F) : contraste 4,2 à 4,3:1 sur le fond
  (luminance relative 0,048-0,051 ; v1 2,0:1 à ma mesure, 2,3:1 à celle de l'audit) ; blanc cassé de jour, gris sur
  l'ivoire de fin.
- **Voix** : fondus de 40 ms (v1 20 ms) ; chaque coupe de fin tombe dans un creux (≤ −42 dB sous la crête locale) ; une
  réplique ne part qu'après la fin de la précédente ; la voix part 0,02 s après son sous-titre, et le sous-titre reste
  tant qu'elle parle. Chaque extrait relu par transcription (whisper.cpp small, local, gratuit).

## Institut · `institut.mp4` (md5 `a85dd31ea9bf640176a19c4784c49123`, 882 images = 29,40 s)

- « mm » à 9,80-10,17 s (audit) : **absent de l'institut v1**. Sa piste voix est numériquement muette de 9,46 à 10,72 s,
  et les bruitages aussi ; le mix n'y contient que la musique. Le son entendu vient de `garage.mp4`, que l'audit a
  soustrait comme référence : la 3e réplique du garage (extrait 60,62-62,40 s posé à 8,39 s) s'arrête à 10,17 s, à
  −12 dB sous sa crête puis −101 dB en 12 ms. **C'est une coupe réelle du garage** (non retouché ici). En v2, la piste
  voix de l'institut ne contient aucune coupe hors creux.
- 1re réplique : un seul extrait continu 6,33-9,82 s (v1 : trois morceaux, dont une coupe à −12 dB à 6,76 s ; whisper
  entendait « défilé à science ») : relu « J'aimerais réserver pour une prestation d'épilation. » ; sous-titre 3,07 s.
- Adresse de fin : 40 px, interlettrage .10em (au lieu de 44 px / .14em) : x 169-864 (v1 112-918).
- « demi-jambes » : le motif de l'agenda et du SMS devient « Épilation » (gabarit inchangé) : « Bonjour Blandine, votre
  rendez-vous est confirmé : Épilation, le samedi 19 décembre à 16:00, Institut Camélia. Pour annuler, appelez-nous. - Vokio ».
- Répliques (enregistrement → film) : accueil 0,00-0,74 + 1,52-3,70 → 1,85 s ; cliente 6,33-9,82 → 5,29 s ; assistante
  « À seize heures, c'est disponible » 46,60-47,90 → 9,05 s ; cliente « Oui, c'est parfait » 49,55-50,50 → 11,62 s.
- Mesures : aucun flash ; −13,8 LUFS, crête −1,5 dB ; image figée la plus longue 0,30 s ; accroche 1,60 s ; appel
  2,87 s ; décroche 1,90 s ; sous-titres 3,07 / 1,90 / 1,40 s ; bloc 1,77 s (posé à 12,12 s, pendant « c'est parfait ») ;
  SMS 4,53 s ; « 16:00. Le créneau est pris. » 1,87 s ; fin 2,93-2,97 s ; lendemain 0,33 %/i au plus ; sortie 5,8 %/i.

## Coiffure · `coiffure.mp4` (md5 `de3b8a9fbec4afc6e2c20a480b502da8`, 897 images = 29,90 s)

- Sous-titre 2 : « Neuf heures, dix heures / ou onze heures. » (2 lignes), voix réduite à la même phrase (22,42-24,80 s,
  relue « 9 heures, 10 heures ou 11 heures. ») : lisible 2,53 s ; environ 75 px entre la 2e ligne et le haut de la tablette.
- « Dix heures, c'est bien. » : la v1 démarrait à 30,62 s, au milieu de « Dix » (la parole commence à 30,40 s), et
  chevauchait la fin de l'assistante (voix 2 jusqu'à 12,24 s, voix 3 dès 11,81 s). v2 : extrait 30,33-31,45 s, sous-titre
  à 11,86 s, voix à 11,88 s, parole audible vers 11,95 s (écart ≤ 0,1 s) ; la voix 2 finit à 11,04 s.
- 1re réplique : 6,66-9,22 s (creux à 6,66 ; la v1 à 6,62 prenait la fin de « bonjour », relue « Je voudrais ») : relue
  « J'aimerais prendre rendez-vous pour un balayage pour demain. »
- Agenda : grille visible dès 09:00 ; 9:00-10:00 libre (créneau proposé) ; Camille 10:00-12:00 Balayage ; Inès 13:00,
  Lou 14:30 (11 h + 2 h ne chevauche plus rien). Mathis 09:00 retiré (il contredisait « neuf heures » proposé).
- Mesures : aucun flash ; −13,8 LUFS, crête −1,5 dB ; image figée la plus longue 0,43 s ; accroche 1,87 s ; appel 3,07 s ;
  sous-titres 2,43 / 2,53 / 1,67 s ; bloc 2,00 s ; SMS 4,53 s ; « 10:00. Le fauteuil est réservé. » 1,83 s (grille 1,85,
  tolérance −0,1) ; fin 2,93 s ; adresse x 232-799.

## Ce qui reste discutable (v2)

- Le lendemain sans personne : il dit un fait (créneau pris, fauteuil réservé) et non une arrivée ; on peut aussi le
  supprimer (SMS → carte de fin, environ 2,5 s de moins).
- La coupe de l'institut : la demande de l'heure (« vers seize heures ») reste coupée au montage.
- Accueil de la coiffure : « du » avalé dans l'enregistrement d'origine (« l'assistante vocale … Salon Marchand ») ;
  l'enseigne et l'écran d'appel le rattrapent.
- La coupe sèche à 10,17 s de `garage.mp4` (voir plus haut) : à corriger dans une passe garage si on la confirme à l'oreille.
- La composition source `film/index.html` est partagée : chaque changement est conditionné aux déclinaisons ; le garage
  n'a pas été rendu à nouveau.

<details><summary>v1 (archivée)</summary>

# Déclinaisons (26/12/2026) : institut et coiffure, même structure que la v11 du garage

Même composition (`film/index.html`, recopiée dans `film-<métier>/`), mêmes outils lancés avec `VNA_METIER=<métier>`
(`bash outils/produire.sh institut|coiffure`). Fiches : `fiche-institut.json`, `fiche-coiffure.json`. Boutiques de la
série Réputation (même dessin, même échelle) renommées d'après l'enregistrement réel ; rien n'est modifié dans
`../vitrine-nuit/`. Sans voisin, sans objet ajouté ; le lendemain se passe de jour (10:00 et 16:00 en décembre : la
façade de jour de la série, déjà utilisée par le film restaurant) ; à la place de la voiture du garage, la cliente
entre sans être montrée : la porte s'ouvre et se referme, la clochette sonne.

## Institut · `institut.mp4` (md5 `f3e075c9e156d68f58104fe70db56a60`, 852 images = 28,40 s)

- Établissement : **Institut Camélia** (enregistrement `appel-institut-beaute.mp3`) : enseigne, écran d'appel, agenda, SMS.
- Répliques réelles (dans l'enregistrement → dans le film) : accueil « Bonjour, … l’assistante vocale de l’Institut
  Camélia ! » (0,00-0,74 + 1,52-3,70 s → 1,85 s) ; la cliente « J’aimerais… réserver pour une prestation… d’épilation »
  (6,31-6,76 + 7,43-8,92 + 9,24-9,86 s → 5,32 s, romain) ; l'assistante « À seize heures, c’est disponible » (46,60-47,90 s
  → 8,14 s, italique) ; la cliente « Oui, c’est parfait » (49,55-50,50 s → 10,71 s, romain). Écartés : « samedi dix-neuf
  septembre » (le mois contredit l'image), le prénom (non dit dans le film).
- Heures : porte « MAR – SAM 9 h 30 – 19 h » ; appel vendredi 18/12 à 19:20 ; SMS 19:21 ; rendez-vous samedi 19/12 à
  16:00 (Épilation demi-jambes, 45 min, au bon créneau de la grille) ; le lendemain : « 16:00. Elle est à l’heure. »
- SMS (gabarit « Programmer SMS », branche rendez-vous, mot pour mot) : « Bonjour Blandine, votre rendez-vous est
  confirmé : Épilation demi-jambes, le samedi 19 décembre à 16:00, Institut Camélia. Pour annuler, appelez-nous. - Vokio ».
- Fin : « Vokio / décroche. / Dès 59 € par mois, sans engagement / vokio.fr/institut-beaute » (page institut : « 59 €/mois,
  sans engagement »).
- Mesures : aucun flash ; −13,9 LUFS, crête −1,5 dBTP ; image figée la plus longue 0,30 s ; accroche 1,60 s ; écran
  d'appel 2,87 s ; « À sa place, Vokio décroche. » 1,90 s ; sous-titres 2,13 / 1,90 / 1,40 s ; bloc 1,27 s ; SMS 4,63 s
  (poussée 0,6 px/i, jamais figé) ; « 16:00. Elle est à l’heure. » 1,87 s ; carte de fin 2,93 s. Texte blanc de l'écran
  d'appel à y 900-1144 ; mention visible à l'image 0 ; 1er sous-titre après la sortie des horaires du vitrage (contrôle
  image par image 4,9-5,8 s) ; passage de la porte 0,60 %/i ; travelling dans l'écran 7,3 %/i ; sortie 6,1 %/i ;
  montée au blanc sur 7 images (luminance moyenne 119 → 243, écart type 32 → 5) ; luminance de l'accroche 51, de la pièce 35.

## Coiffure · `coiffure.mp4` (md5 `86b9d7d308eea0b12dc63d6cad4e1f30`, 893 images = 29,77 s)

- Établissement : **Salon Marchand** (enregistrement `appel-coiffure.mp3`).
- Répliques réelles : accueil « Bonjour, … l’assistante vocale du Salon Marchand ! » (0,50-1,27 + 2,22-3,97 s →
  1,85 s) ; la cliente « J’aimerais prendre rendez-vous pour un balayage pour demain » (6,62-9,22 s → 5,57 s, romain) ;
  l'assistante « Je peux vous proposer neuf heures, dix heures ou onze heures » (21,30-24,85 s → 8,69 s, italique,
  3 lignes) ; la cliente « Dix heures, c’est bien » (30,62-31,45 s → 11,81 s, romain). Écartés : « samedi dix-neuf
  septembre », le prénom.
- Heures : porte « MAR – SAM 9 h – 19 h » ; appel vendredi 18/12 à 19:25 ; SMS 19:26 ; rendez-vous samedi 19/12 à
  10:00 (Balayage, 2 h) ; le lendemain : « 10:00. Elle est à l’heure. »
- SMS : « Bonjour Camille, votre rendez-vous est confirmé : Balayage, le samedi 19 décembre à 10:00, Salon Marchand.
  Pour annuler, appelez-nous. - Vokio ».
- Fin : « Dès 59 € par mois, sans engagement / vokio.fr/coiffure ».
- Mesures : aucun flash ; −13,8 LUFS, crête −1,5 dBTP ; image figée la plus longue 0,37 s ; accroche 1,87 s ; écran
  d'appel 3,07 s ; sous-titres 2,43 / 2,30 / 1,67 s ; bloc 1,60 s ; SMS 4,63 s ; « 10:00. Elle est à l’heure. » 1,87 s ;
  carte de fin 2,97 s ; passage de la porte 0,55 %/i ; travelling dans l'écran 7,3 %/i ; sortie 5,9 %/i ; montée au blanc
  sur 7 images (luminance moyenne 113 → 242, écart type 31 → 5).

## Ce qui reste discutable (déclinaisons)

- Le lendemain de jour (10:00, 16:00) : la phrase blanche sur la façade claire tient grâce à une ombre portée renforcée ;
  la mention passe en blanc cassé de jour.
- L'institut enchaîne « réserver une épilation » puis « à seize heures, c’est disponible » : la demande de l'heure
  (« vers seize heures ») est coupée au montage.
- Coiffure : la proposition tient sur 3 lignes (10 mots, 2,30 s mesurées pour 2,4 s de grille).
- Les prénoms du SMS et de l'agenda sont ceux de l'appel réel (Blandine, Camille), jamais prononcés dans le film.
- La composition source `film/index.html` a été généralisée (le garage rend la même image : écart moyen 1,3 à 1,9 niveau
  avec le MP4 v11, bruit de compression) ; garage.mp4 n'a pas été rendu à nouveau.

</details>
