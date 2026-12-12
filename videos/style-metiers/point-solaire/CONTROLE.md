# Auto-audit · B « Le point solaire » · onglerie (12/12/2026)

Livrables : `/root/vokio-uploads/videos/style-metiers/point-solaire-onglerie.mp4` (22,0 s, 660 images, 1080 × 1920,
30 i/s, H.264 + AAC 256 k), muet `point-solaire-onglerie-muet.mp4`, planche `point-solaire-planche.png` (8 images).
Preuves dans `controles/` : `zones-1..3.png` (38 instants, zone sûre en rouge), `transition-*.png` (chaque passage
d'un plan à l'autre, image par image), `image-0-a-1s.png` (30 premières images), `planche-livree.png`, `synchro.txt`.
Toutes ces images ont été regardées une par une (Read), pas seulement générées.

## Ce que l'audit a trouvé et fait corriger (avant → après)

1. **Le trait ne se dessinait pas** : `stroke-dashoffset` animé en CSS sautait de 0 à 1 à la fin du tween (cadre de la
   fiche, horloge, salon apparaissaient ou disparaissaient d'un coup). Mesuré en cherchant les instants (0,00 → 1,00
   sans valeur intermédiaire). Passé par l'attribut SVG : progression continue vérifiée (0,08 → 0,81 → 1,00).
2. **L'accroche sortait tronquée** (lignes coupées en bandes à 2,1-2,45 s) : les lignes de la fiche, à fond ivoire,
   étaient déjà là par-dessus. Lignes masquées tant que l'accroche s'efface (`transition-a-b.png`).
3. **Le point traversait des lettres** : premier saut du bout de « étoiles » vers le « 13 » à travers « étoiles »,
   saut de la fiche vers la table à travers « 212 ». Nouveau trajet : il tombe sur la ligne de « avis. », puis bondit
   entre les deux lignes (interligne porté à 1,28 pour qu'il passe), et saute vers le bas pour quitter la fiche.
4. **Physique fausse dans le salon** : la bille « cognait » une porte située dans le plan du mur, alors qu'elle roule
   dans la pièce. Elle s'arrête maintenant DEVANT la porte refermée, en freinant (plus de choc impossible).
5. **Chevauchements de textes** entre plans (C → D à 8,47 s, D → E à 11,0 s) et de l'iPhone avec les restes de
   l'horloge (12,9 s), de la fiche avec le wordmark (19,5 s) : instants recalés, effacements raccourcis ; vérifié
   image par image (`transition-c-d.png`, `transition-d-e.png`, `transition-horloge-tel.png`, `transition-f-g.png`).
6. **Lignes de la fiche qui débordaient** du cadre pendant le ressort de l'échange (dépassement 8 %) : elles sont
   dans un cadre qui coupe ; contours intacts à 4,9 s.
7. **Relais point → point du wordmark** : fait pendant l'écrasement amorti, il « sautait » (222 niveaux d'écart). Fait
   après l'amorti : même centre (700,8 ; 460,0), même diamètre 44 px ; reste ≤ 1 px d'arrondi de rendu (images
   614 → 615, invisible en lecture).
8. **« : » orphelin en début de ligne dans la bulle** du SMS : espaces insécables dans « Ongles Garance : ».
9. **Prénom** : les vraies captures tapent « Claire », le SMS dit « Inès ». `outils/ines.py` remonte les états avec
   « I, In, Inè, Inès » : banc construit avec le CSS compilé de l'app (lecture seule), étalonné sur la vraie capture
   (intérieur du champ prénom : PSNR 99 dB, écart 0) ; hors de l'intérieur du champ, pixels identiques aux vraies
   captures (vérifié dans l'outil).
10. **Son** : saut de musique d'abord placé à 7,9 s, il faisait +8 dB d'un coup (intro → groove) : déplacé à 10,4 s
    sur une barre où les deux côtés sont au même niveau (-13,1 / -12,0 dB) ; montée des étoiles trop présente (-4 dB) ;
    plume quasi inaudible (+9 dB) ; impacts du point remontés de 6 dB.

## Grille « ça fait IA ? »

1. **Forme fausse d'un objet ?** Lampe UV/LED : coque en arche, ouverture basse pour la main, afficheur sur le dessus
   (`zones-1.png` 5,75 s) : lisible dans le contexte (flacon à côté, onglerie) mais c'est l'objet le plus faible du
   dessin (voir « reste faible »). Flacon : bouchon haut, col, flacon carré, niveau du vernis, reflet : juste. Porte
   vitrée de boutique : huisserie double, battant vitré, barre de tirage, clochette sur tige devant le battant ;
   elle s'ouvre vers l'extérieur (perspective) et se referme au groom avec un petit rebond. Horloge murale : double
   cerclage, 12 graduations (cardinales plus longues), aiguilles en contour. iPhone, Messages, page d'avis : ceux des
   films Réputation, inchangés. Aucun personnage, aucune main, aucun visage : la cliente n'existe que par la clochette.
2. **Symétrie trop parfaite, dégradés, néon, particules ?** Aucun dégradé ni lueur ni particule. Une seule couleur
   vive, le solaire, réservée au point (et au bouton de la vraie capture, qui est l'app). Composition asymétrique
   (textes en drapeau à gauche, objets décalés).
3. **Plus de trois éléments ? Étiquettes ? Redites ?** Phrase + objet + point dans chaque plan ; la mention du bas est
   la mention continue des films 3 à 6. Pas d'étiquette. Pas de redite : chaque phrase du texte commun une seule fois.
   Seule redite assumée : les étoiles de la page d'avis puis le compteur (c'est la même cliente qui devient le 14e avis).
4. **Typographie.** Apostrophes typographiques (l’encaissement) ; espaces fines insécables avant « : » (« voisine : »,
   « vernis sec : ») ; insécable avant « € » ; « 5,0 », « 4,8 », « 19,99 » ; aucun tiret « — » (vérifié : `grep`
   sur index.html, aucun). Adresse en minuscules (vokio.fr/avis). Une seule capitale mono par écran : le libellé de la
   vraie capture (c'est l'app), l'adresse de fin est en minuscules.
5. **Coupé, orphelin, débordement ?** Aucun mot seul en fin de bloc ; bulle du SMS sur 5 lignes sans « : » orphelin ;
   tout l'essentiel dans x 100-940, y 270-1248 (`zones-1..3.png`), sauf le bas de l'iPhone (assumé comme les films 4-6)
   et la mention (top 1840, comme les films 1-6). Textes ≥ 36 px (fiches 40 px, SMS 36 px, mention 36 px) ; exception
   héritée : les libellés de la vraie capture de l'app, à l'échelle 0,78 comme dans les films 4-6.
6. **Mouvement mécanique, flottement, image vide ?** Le point suit une vraie balistique (gravité 5 600 px/s² dans tout
   le film, durée de chaque saut déduite de sa hauteur, x à vitesse constante et y en parabole), anticipation 80 ms,
   étirement ≤ 12 % en vol, écrasement ≤ 28 % amorti à l'impact, contact collé, rebonds amortis (restitution 0,42),
   roulement freiné ; les seules translations « droites » sont des roulements qui accélèrent ou freinent. Aucune
   image vide : `flashs.py` « aucun » sur le MP4 livré ; au plus deux images (11,0-11,07 s) où seuls le point et la
   phrase sont là, pendant son saut vers l'horloge.
7. **Cohérence.** 5,0 / 13 avis ; voisine 4,8 / 212 ; saisie à 10:42 (« C’est noté : le SMS partira aujourd’hui à
   12:42. » : vraie capture) ; horloge 10:42 → 12:42 (deux tours de grande aiguille, 60° de petite) ; iPhone à 12:42 ;
   SMS exact du brief, expéditeur « Vokio » ; 13 → 14 à l'impact du point puis 41 « en 2 mois » ; « Dès 19,99 € par
   mois » ; « vokio.fr/avis » ; wordmark = règles `.vk-word` du site recopiées telles quelles (point à left 63,5 %,
   translateX(-50 %), top .13em, .11em, #EFA424 = `--solaire` du site).
8. **Son.** Chaque geste visible a son son (journal `son/journal-sons.json`) : chaque appui du point (impact feutré dont
   hauteur et niveau suivent l'appui), plume pendant que le trait se dessine, souffle de l'échange, clochette à
   l'ouverture (hors champ, c'est elle qui raconte la sortie) et à la fermeture, battant, touches, clic, 24 tics
   d'horloge calés sur les graduations, notification quand le point devient la bulle, toucher, montée des étoiles,
   éclosion, tics du compteur, signature la · sol · ré avec le ré au contact du ı. Aucun son orphelin (le déplacement
   de caméra n'en a pas). Synchro mesurée (`synchro.txt`) : -1 à +5 ms, ré ±10 ms. Micro-coupures (`musique.py`
   `trous`) : aucune. Sonie du MP4 livré : **-14,3 LUFS, crête vraie -1,5 dBTP**, LRA 9,6. Aucun appel payant.

## Ce qui reste faible (honnêtement)

**Note : 7/10.**

- **La lampe LED** : juste dans ses proportions mais sans le détail qui la rend évidente hors contexte (fente de
  ventilation, rebord du socle amovible). En plan large de 1 s, elle se lit « arche » avant « lampe ». C'est le
  premier objet à reprendre (ou à retirer : le flacon seul suffit peut-être).
- **Le rythme** : 22 s pour sept phrases et une physique qu'il faut voir, c'est serré. Le SMS reste lisible 2,15 s
  (les films Réputation en donnaient 3) ; « C’est noté… » 0,3 s avant la sortie ; le salon enchaîne dessin, caméra,
  porte et phrase en 3 s. À 26-28 s ce style respirerait beaucoup mieux.
- Le point passe devant « l’encaissement » pendant 2 images en allant se poser en fin de « son numéro ».
- La page d'avis dans l'iPhone est la reconstruction (sans logo) des films Réputation : héritée telle quelle, pas
  dessinée dans notre DA.
- Le son n'a pas été ÉCOUTÉ (je n'ai pas d'oreilles) : niveaux, synchro et coupures sont mesurés, le timbre des
  impacts synthétisés et de la clochette reste à juger par Florian au casque.

## Après audit (audit indépendant du 12/12, `/root/vokio-uploads/videos/style-metiers/audit-point-solaire/RAPPORT.md`)

Décisions de la coordination appliquées : film porté à **29,67 s (890 images)** ; chaque phrase lisible 0,35 s par mot
+ 0,5 s ; SMS ≥ 4,5 s ; « C’est noté » ≥ 1,5 s et lisible ; prix et adresse ≥ 3 s, son jusqu'au bout ; mention au
pluriel ; UN appui sur la 5e étoile, cascade rapide ; aucun fragment aux transitions ; sortie de la cliente lisible ;
lampe de séchage lisible ; page d'avis de l'iPhone inchangée (gabarit validé des films Réputation).

| n° | Défaut de l'audit | État | Ce qui a été fait / preuve |
|---|---|---|---|
| 1 | « Elles oublient de le dire. » lisible 0,7 s | **corrigé** | entière à 7,75 s, tenue jusqu'à 10,16 s : 2,41 s (tableau ci-dessous) ; `salon-tabouret-porte.png` |
| 2 | SMS lisible 2,35 s | **corrigé** | 4,50 s entre la bulle entière (16,92 s) et le toucher du lien (21,42 s) |
| 3 | glyphe « ɔ » (bout du plateau) resté dans le champ | **corrigé** | coin manucure décalé, caméra -920 px : en fin de mouvement le plateau est à x -80 ; il ne passe au bord qu'en mouvement (7,9-8,0 s) |
| 4 | « C’est noté » 0,65 s, 31 px | **corrigé** | la carte s'efface, puis la ligne de la VRAIE capture (recadrée au pixel, `assets/captures/note-ligne.png`) vient seule à ≈ 36 px, sans zoom (règle : une carte ne zoome pas) ; lisible 1,55 s ; les textes d'exemple de la carte vidée (n° 15) ne se voient plus ; `transition-07-note.png` |
| 5 | prix 1,2 s, adresse 0,9 s | **corrigé** | 3,11 s et 3,01 s ; signature puis accord de la musique jusqu'à la dernière image (fondu des 0,8 dernières s) |
| 6 | « Devinez… » 1,0 s, « La voisine… » 1,25 s | **corrigé** | 2,02 s et 2,97 s : « Devinez qui on choisit. » arrive en 3e ligne SOUS la 1re phrase (plus d'échange de titres) |
| 7 | deux titres superposés à 4,17-4,27 s | **corrigé** | idem : les deux phrases ne partagent plus la même place ; `transition-03-echange.png` |
| 8 | échange des lignes : « 1Ↄ », deux ★ empilés, séparateur qui clignote | **corrigé** | plus de séparateur ni de cadre qui coupe ; pendant le croisement la ligne Garance s'efface (0,05 s), le point descend, elle réapparaît sous lui à sa place ; aucune lettre coupée image par image (`transition-03-echange.png`) |
| 9 | cinq appuis visibles sur les étoiles, sans son d'appui | **corrigé** | UN appui sur la 5e étoile (doigt posé là), les cinq se remplissent en 0,12 s de gauche à droite, toucher + une note claire calés sur l'appui (+4 ms) ; `transition-10-etoile.png` |
| 10 | « Établissement fictif » au singulier | **corrigé** | « Établissements fictifs · captures réelles de app.vokio.fr » pendant tout le film |
| 11 | sortie de la cliente illisible | **corrigé** | le tabouret à roulettes de la cliente recule (elle se lève, bruit de roulettes), le point la suit, la porte s'ouvre DANS LE CHAMP avec la clochette, se referme au groom avec la clochette avant qu'il n'arrive ; il s'arrête devant ; `salon-tabouret-porte.png` |
| 12 | fragments aux apparitions (masques, traits) | **corrigé** | phrases : entrée d'un bloc, en fondu, mots toujours entiers (plus de masque) ; lignes des fiches : fondu ; wordmark : fondu entier (plus de « Vc ») ; sorties des dessins : fondu d'un bloc (plus de bouts de trait orphelins) ; chaque plan est effacé avant que le suivant ne se dessine ; 12 bandes `transition-*.png` regardées image par image |
| 13 | trait du battant aminci en perspective, battant qui déborde | **corrigé** | battant pivoté en 2D à trait constant (`vector-effect: non-scaling-stroke`), jamais plus large que son cadre |
| 14 | point devant « l’encaissement », sur « 12:42 » | **en partie** | devant « l’encaissement » : plus le cas (la phrase n'est pas encore là quand il arrive) ; il passe encore 2 images sur la barre d'état de l'iPhone qui monte, et 2 images devant le « 212 » pendant l'échange (il descend avec sa ligne pendant que l'autre monte) |
| 15 | formulaire vidé (« 06 12 34 56 78 », « Julie ») | **corrigé** | voir n° 4 |
| 16 | 14 sons de touches pour 10 chiffres | **corrigé** | une touche par chiffre (10), rien sur les espaces que l'app ajoute seule |
| 17 | « beaucoup pour » seul sur sa ligne | **corrigé** | seule l'espace avant « : » est insécable : « beaucoup pour Ongles / Garance : » |
| 18 | libellés de la capture en 28 px, deux capitales mono | **non corrigé** | ce sont les pixels de la vraie app, comme dans les films 4-6 |
| 19 | page d'avis proche de l'interface Google | **non corrigé** | décision de la coordination (7) : gabarit des films Réputation validé par Florian, inchangé |
| 20 | point qui roule sans son | **corrigé** | frottement très bas pendant tout le roulement au sol |
| 21 | 41 avis loin des 212 | **non corrigé** | chiffre d'exemple du brief, assumé |
| (6) | lampe peu lisible | **corrigé** | lampe de séchage redessinée : ouverture BASSE pour la main, repose-main bombé dedans, minuteur « 60 » sur le dessus |

**Durées de lecture mesurées** (de « entièrement visible » au début de la sortie ; minimum = 0,35 s par mot + 0,5 s) :

| Texte | mots | minimum (s) | à l'écran (s) |
|---|---|---|---|
| 5,0 étoiles. 13 avis. | 4 | 1,90 | 2,00 |
| La voisine : 4,8 et 212 avis. | 6 | 2,60 | 2,97 |
| Devinez qui on choisit. | 4 | 1,90 | 2,02 |
| Vos clientes sont ravies. | 4 | 1,90 | 3,91 |
| Elles oublient de le dire. | 5 | 2,25 | 2,41 |
| À l’encaissement, son numéro. | 4 | 1,90 | 3,50 |
| C’est noté : le SMS partira aujourd’hui à 12:42. | 9 | ≥ 1,5 (décision) | 1,55 |
| Deux heures plus tard, vernis sec : | 6 | 2,60 | 7,60 |
| SMS | 19 | ≥ 4,5 (décision) | 4,50 |
| en 2 mois | 3 | 1,55 | 1,55 |
| Dès 19,99 € par mois | 5 | ≥ 3 (décision) | 3,11 |
| vokio.fr/avis | 1 | ≥ 3 (décision) | 3,01 |

**Durée** : 29,67 s. La fourchette 27-29 s n'est pas atteignable avec ces minimums cumulés (textes + SMS 4,5 s +
« C’est noté » 1,5 s + fin 3 s + entrées et sorties sans chevauchement) sans couper de texte : 0,67 s au-dessus.

**Contrôles refaits sur le MP4 livré** : `flashs.py` aucun (890 images) ; sonie **-13,9 LUFS, crête vraie -1,5 dBTP**,
LRA 9,3 ; micro-coupures : aucune ; son jusqu'au bout (dernière seconde avant le fondu à -27 dBFS) ; synchro
(`synchro.txt`) -1 à +5 ms, ré au contact ±10 ms, roulettes +40 ms (attaque douce du bruit, voulue) ; zones
`zones-1..3.png` (37 instants) ; 12 transitions + salon image par image ; planche livrée refaite (mêmes chemins).
Musique : lit-1 d'un seul tenant (plus de saut), son grand accord sur 13 → 14.

**Ce qui reste faible** : le tabouret est petit et au bord gauche, son recul se lit surtout en mouvement et au son ;
la ligne « C’est noté » est lisible mais tient juste 1,55 s ; deux passages de 2 images du point devant un chiffre ou
la barre d'état (n° 14). **Note après corrections : 8/10.**
