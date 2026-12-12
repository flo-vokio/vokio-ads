# D · Vitrine de nuit · auto-audit (12/12/2026)

> **v2 après audit indépendant : voir la section « Après audit » en fin de fichier.** Les sections suivantes décrivent la
> v1 (22 s) ; les chiffres à jour (30,0 s, 900 images, MD5, sonie) sont dans « Après audit ».

Livrables : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-onglerie.mp4` (22,0 s, 660 images, 1080 × 1920,
30 i/s, H.264 + AAC, MD5 a31448fd2c6fc237b7bb970eb38292a6) et `vitrine-nuit-planche.png` (8 images clés : 0 · 2,9 ·
5,15 · 6,4 · 8,95 · 12,6 · 18,2 · 21,9 s).

## Contrôles outillés (rendu final)
| Contrôle | Résultat | Preuve |
|---|---|---|
| Rendu bridé | `flock /tmp/hf-rendu.lock systemd-run --scope -p MemoryMax=2G -p CPUQuota=200%`, `free -m` avant (≥ 4,6 Go dispo), 1 min 45 par rendu, 6 rendus au total | `/dev/shm/vn-rendu.log` |
| Images vides / flashs | `flashs.py` : **aucun** (660 images), sur chacun des 5 rendus | sortie de l'outil |
| Zones Reels + TikTok | tous les textes, la carte de saisie, le SMS et la carte de fin dans x 100-940, y 270-1248 ; seuls dépassent le bas de l'iPhone (assumé, comme la série) et la mention | `images/zones-1.png`, `images/zones-2.png` (30 instants) |
| Transitions ±2 images | 25 transitions regardées image par image | `images/transitions.png` |
| Sonie / crête | **-14,0 LUFS**, crête vraie **-1,4 dBTP**, LRA 7,2 (ebur128 sur le MP4 livré) | |
| Micro-coupures | aucune (creux ≥ 0,25 s sous -28 dB suivi d'une reprise de +18 dB), mix et musique | script en ligne, plancher du mix -33 dB |
| Saisie Inès / 19:30 | étalonnage du banc : bande remplacée **identique au pixel** (99 dB) à la vraie capture ; formulaire entier 59-75 dB | `assets/captures/banc/journal.json` |
| Contraste de la mention | 3,65:1 sur le trottoir (pixel mesuré), 5,16:1 sur l'ivoire (seuil AA grands textes : 3:1) | |

## Grille « ça fait IA ? »
1. **Formes fausses ?** iPhone = gabarit des films Réputation (15/16 Pro × 1,9, Messages d'iOS) ; flacons = verre carré,
   liquide, bouchon noir haut ; lampe LED = dôme de plastique blanc **vu de dos** (fente d'aération, socle), sa lumière
   ne se voit que diffusée par le dépoli ; suspension = abat-jour laiton + ampoule nue ; nuancier = planche de capsules
   ovales + rang de flacons ; lampadaire = fût, lanterne, flaque au sol ; porte = battant qui pivote sur ses gonds, poignée
   laiton, clochette sur ressort. **Faible** : vue de dos, la lampe se reconnaît surtout grâce au contexte (bips, lueur
   violette avant) ; les objets sont des aplats vectoriels, propres mais « illustrés » (`images/zones-1.png` 5,8-6,8 s).
2. **Symétrie, dégradés, néons, particules ?** Aucune particule. Chaque lueur a sa source (tableau du PLAN) : appliques
   de l'enseigne, suspensions, lampe(s) LED derrière le dépoli, caisson de la voisine, lampadaire, écran de l'iPhone.
   Pas de néon : la voisine est « plus vivante » par le NOMBRE de sources (3 lampes, 3 suspensions). Vérifié et corrigé :
   des silhouettes de tables se devinaient à travers le dépoli (1re version) → dépoli opaque. **Faible** : les 3 lueurs
   de Lys sont régulièrement espacées (alignement de postes plausible, mais un peu « posé »).
3. **Plus de 3 éléments ? Étiquettes ? Redites ?** Au plus : légende + décor/objet principal + mention. Aucune étiquette,
   aucun chrome factice (la seule interface est la vraie saisie et le vrai écran Messages). Corrigé : la légende « Vos
   clientes sont ravies. » passait SUR l'enseigne pendant la poussée (4,4 → 5,3 s) → entrée recalée à 5,45 s, quand
   l'enseigne a quitté le cadre (`images/verif-corrections.png`) ; puis c'est la suspension qui passait sur la légende vers
   5,8 s → la caméra finit de monter (5,85 s) avant de traverser la vitre : la suspension reste au-dessus des textes.
4. **Typographie** : « La voisine : » et « vernis sec : » avec espace fine insécable (U+202F) ; « À l’encaissement, » et
   « Aujourd’hui » avec ’ ; « Dès 19,99 € par mois » avec espace insécable ; 5,0 / 4,8 (virgule) ; aucun « — » (grep :
   0). Bulle du SMS : l'app envoie « Garance : » avec une espace simple (lib/avis.ts, alphabet GSM) ; à l'écran, la
   ligne commençait par « : » (détail bizarre) → espace insécable affichée, texte identique (`images/sms-12s6.png`).
5. **Texte coupé, orphelin, débordement ?** Aucun en position de repos (planches). Mention lisible. **Faible** : dans
   Instrument Serif, « 41 » et « 13 » ont un 1 très fin qui peut se lire « l » en vignette (c'est la police du site).
6. **Mouvement mécanique, flottant, image vide ?** Aucun linéaire : caméra en cubic/quint in-out, ressorts amortis
   (clochette 2,3 Hz, rebond du loquet), mots en power3.out. L'iPhone monte depuis le bas du cadre comme dans la série
   (tenu hors champ). Aucune image vide (flashs : aucun). Corrigés : meneau qui passait en barre noire pendant les
   traversées de vitre (déplacé, trajectoires recalées), double disque ampoule + point à 19,17 s (départ du point retardé
   sous l'ivoire), paroi de la voisine qui débordait dans la boutique de Garance (intérieurs découpés par leurs ouvertures).
   **Faible** : 5,4-5,7 s et ~10,0 s, la caméra traverse le dépoli : le cadre n'est qu'un verre sablé chaud, 0,3 s un
   peu vide (pas une image vide : une matière unie, `images/zones-1.png` 5,5 s, `zones-2.png` 10,0 s).
7. **Cohérence** : Garance 5,0 / 13 avis ; Lys 4,8 / 212 avis ; 13 → 41 « en 2 mois » (28 avis, ~14 % de ~200 clientes,
   plausible). Décembre : nuit à 17:30, encaissement → « C’est noté : le SMS partira aujourd’hui à 19:30. » (2 h, avant
   20 h, lib/avis.ts), la boutique ferme entre les deux (plafonnier 10,72 s, enseigne 10,84 s), iPhone à 19:30. SMS mot
   pour mot celui du brief, expéditeur « Vokio », lien https://vokio.fr/a/k7Qm2 touché, 5 étoiles solaires. Prénom tapé
   « Inès » (plus « Claire »). La page d'avis est dessinée SANS rien de Google (page web neutre, étoiles solaires).
   Personne n'est jamais montré : corrigé à la fin, où l'on voyait 0,1 s la lampe allumée devant une chaise vide en
   entrant dans la boutique (lampes éteintes à l'entrée finale).
8. **Son** : 69 bruitages calés sur `minutage.js` (la même source que l'image) : 2 souffles de panoramique, 3 bips de
   minuteur filtrés « à travers la vitrine » + déclic d'extinction, souffle de vitre, 18 touches, clic, clochette (4
   frappes amorties) + pêne + rebond de clochette, 2 interrupteurs (fermeture), glissé + notification + toucher + montée
   des étoiles + glissé de sortie, 28 tics du compteur (un par avis), interrupteur et bip du 2e poste, montée de lumière,
   scintillement du point. Rumeur de rue (bruit rose filtré) seulement dehors. Musique « lit-1 » (Rhodes, contrebasse,
   balais), saut sur la grille 18,75 s → accord final (adouci de 5 dB). Aucun appel payant. La clochette sonne 0,5 s avant
   qu'on la voie (la caméra est encore dedans, la porte est derrière elle) : voulu. Non mesuré à l'instrument : la
   synchro image/son (justes par construction, même fichier d'instants).

## Fin : pourquoi l'ivoire
Règle de marque + cohérence avec les 6 films Réputation, et surtout un sens dans le monde : la caméra entre dans la
lumière chaude de la boutique, elle remplit le cadre, l'ampoule de la suspension devient le point solaire du « ı »
(position mesurée sur le DOM du wordmark, copie du site). La nuit = le problème, la lumière = la réponse.

## Note honnête : 7/10
Ce qui tient : l'idée (la nuit, le dépoli qui cache les clientes, la lumière comme récit), la cohérence des faits, la
vraie saisie avec Inès et 19:30, l'enchaînement continu, la fin ampoule → point solaire.
Les deux points les plus faibles :
1. **La carte de saisie flotte** devant l'intérieur flou (convention des films Réputation) : c'est le seul élément sans
   support physique dans un monde où tout a une source. Le vrai téléphone de la praticienne aurait demandé la barre
   d'en-tête mobile de l'app, que nous n'avons pas en capture (et qu'il faudrait refilmer, donc toucher l'espace de démo).
2. **Le dessin reste de l'illustration vectorielle 2,5D** : murs en aplats, table et chaise simples, lampe vue de dos.
   La lumière est juste, la matière l'est moins ; à plein écran on sent « motion design », pas « prise de vue ». Il
   faudrait des textures (bois, crépi, verre sablé) et une lumière de bord sur les objets pour atteindre la pub qu'on paie.


## Après audit (v2, 12/12/2026)
Audit : `/root/vokio-uploads/videos/style-metiers/audit-vitrine-nuit/RAPPORT.md` (exécution v1 notée 5/10). Décisions du
coordinateur : durée libre jusqu'à 28-30 s (0,35 s par mot + 0,5 s, SMS ≥ 4,5 s), pas de mouvement sans information,
un seul halo crédible par source, voisine asymétrique, lampe de trois quarts, carte sur support ou opaque, wordmark
jamais « Vol • », « 41 avis » / « en 2 mois. », étoiles en UN appui puis cascade, chaque transition vérifiée image par image.

**Film v2** : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-onglerie.mp4`, **30,0 s**, 900 images, MD5
1594e38bb2ee803782c821e4cc9ecf0e ; -13,9 LUFS, crête vraie -1,4 dBTP, LRA 9,5 ; `flashs.py` : aucun. Planche refaite
(0 · 3,5 · 6,2 · 9,5 · 14,3 · 19,0 · 26,2 · 29,8 s). Preuves : `images/transitions-1.png` à `-8.png` (les 62 instants de
`minutage.js`, ±2 images chacun, regardés un par un), `images/zones-1.png`, `zones-2.png` (30 instants), `images/verif-v2.png`.

| # | Défaut | Correction v2 | Preuve |
|---|---|---|---|
| 1 | « 4,8 et 212 avis. » lisible < 0,5 s | bloc entré à 2,2 s (2e ligne 0,12 s après, révélation 0,45 s), tenu jusqu'à 4,85 s : ≈ 2,6 s lisible | zones-1 3,5 s ; transitions-1 |
| 2 | « Devinez qui on choisit. » ≈ 0,45 s | 5,25 → 6,95 s (+0,35 de sortie), pendant le retour vers Garance et les bips de la lampe | zones-1 5,8 / 6,3 s |
| 3 | autres phrases trop courtes | « Vos clientes… / Elles oublient… » 7,7 → 10,85 s ; « À l’encaissement… » 11,3 → 13,55 s ; « Deux heures plus tard… » 16,05 → 18,75 s ; **SMS lisible 17,15 → 21,7 s (4,55 s)** ; « 41 avis / en 2 mois. » 23,85 → 26,95 s ; carte de fin complète de 28,65 à 30 s | zones-1, zones-2 |
| 4 | « C’est noté… 19:30 » 0,7 s, 28 px, ligne qui déborde | la carte grandit d'abord (13,3 s), la confirmation s'affiche à 13,55 s, la caméra s'approche de la ligne (zoom ×1,42 centré sur elle, ≈ 38 px) et la tient jusqu'à 15,2 s (1,65 s) | zones-1 14,3 s ; transitions-4 |
| 5 | orbes violets à cœur blanc, 3 orbes symétriques chez Lys | dépoli = tache diffuse SANS cœur (sprite sans point saturé), plus large que haute, bord haut plus franc (l'ouverture de la lampe sur la table) ; Lys : lumière d'ambiance de boutique + 2 postes inégaux (taille, intensité, profondeur, l'un plus bleuté), 3 suspensions décalées des postes ; grain du verre sablé | zones-1 0 / 3,5 s |
| 6 | lampe illisible vue de dos | lampe de trois quarts avant : arche de LED, plaque, afficheur « 60 » sur le dessus, flanc visible ; **repose-main** (coussin + serviette pliée) devant l'ouverture ; la cliente était assise côté vitrine (sa place = la caméra), la chaise de la praticienne est reculée | zones-1 8,8 / 10,5 s |
| 7 | carte flottante, fondus qui laissent voir la lampe | la saisie est l'écran d'une **tablette sur pied posée sur le comptoir, à côté d'un TPE** (pied, socle, plateau de noyer, lumière de l'écran sur le bois) ; l'ensemble entre et sort par le bas, opaque, sans aucun fondu ; arrière-plan flou | zones-1 11,8-13,4 s ; verif-v2 11,27 / 11,35 s |
| 8 | « Ongles Garan… » tronqué | toutes les poussées et reculs sur l'axe x 540 (centre de l'enseigne), lettrage ramené à 72 px : l'enseigne sort du cadre par le haut, entière (aller 7,0-7,4 s, retour 15,8-16 s) ; fin : la caméra monte d'abord puis redescend sur l'ampoule | verif-v2 7,2 / 7,4 / 27,3 s |
| 9 | traversées du dépoli vides + fantôme | plus de fondu enchaîné : passage net au plan du verre ; reste 3 à 5 images de verre sablé (grain visible) à l'aller, 2 au retour | transitions-2 (229-233), transitions-4 |
| 10 | « Vol • » | le mot apparaît d'un bloc, entier ; l'ampoule devenue disque se pose sur le « ı » quand il finit d'apparaître (28,1 s) | transitions-8 ; zones-2 28,1 s |
| 11 | « 4l avis » | interlettrage des chiffres neutre (+0,02 em au lieu de -0,03 em) sur 5,0, 13, 41, 4,8, 212 | zones-2 25,5 s |
| 12 | « 41 avis. / en 2 mois » | « 41 avis » / « en 2 mois. » (version proposée par le coordinateur) | zones-2 26,5 s |

Détails traités aussi : 13 (mention effacée 0,3 s AVANT l'iPhone) ; 15 (la bulle arrive 0,45 s après le départ de
l'iPhone) ; 16 (« Publier » remonté dans la zone sûre, y ≈ 1 210, et touché à 23,15 s avec son) ; étoiles : **un seul
appui sur la 5e, puis cascade de 0,06 s** (son : un toucher + la montée) ; 17 (souffle aussi sur la traversée de sortie) ;
18 (tache chaude sans source sur la porte supprimée) ; 19 (révélations raccourcies à 0,45 s, 2 à 3 images de mot coupé).
Chevauchements trouvés à MA vérification image par image et corrigés : « Devinez » qui entrait avant la fin de la sortie
de « La voisine » (5,05 → 5,25 s), « À l’encaissement » sur « Vos clientes… » (11,25 → 11,3 s, sortie avancée à 10,85 s),
tablette zoomée qui restait visible à 19 s (sortie plus longue), clips HTML encore bornés à 22 s (tout disparaissait après).

**Son v2** : 72 bruitages (minutage commun), musique « lit-1 » jouée sans saut : Rhodes seul dans la rue, balais à
l'intérieur, chute de la piste à 25,0 s quand le compteur atteint 41, accord final sous la carte. Aucun appel payant.

**Ce qui reste faible (honnête)**
- 7,5-7,7 s : 3 à 5 images de verre sablé uni avant l'intérieur (inévitable si l'on traverse un dépoli ; passer par le
  haut clair aurait recoupé l'enseigne et fait passer la suspension sur la légende).
- L'iPhone reste 3 s immobile pendant la lecture du SMS (17,15-21,7 s) : c'est le temps de lecture demandé.
- La tablette montre la carte de saisie mobile en plein écran (l'app sur tablette aurait une autre mise en page) ;
  choix assumé : c'est la vraie capture, posée sur un vrai support.
- Le dessin reste vectoriel (aplats) ; la lumière est juste, la matière l'est moins.
**Note v2 : 7/10** (exécution remontée ; le plafond tient au dessin en aplats).

### v3 (retour du coordinateur sur la planche v2)
Film : MD5 bc2e2d5ccc5faa8c0ab8b13e82e6af1c, 30,0 s, 900 images, -13,9 LUFS, crête -1,4 dBTP, flashs : aucun.
1. **Texte d'exemple « Julie » : plus jamais lisible.** `outils/saisie_ines.py` monte sur les 15 vraies captures de la
   frappe du numéro un champ prénom vide SANS exemple (bande rendue par le banc, étalonnage 99 dB sur l'état vide,
   45 dB sur les états où le bouton est actif : seule l'ombre du bouton diffère, aucune couture visible). L'état
   envoyé (banc entier) garde « 06 39 98 41 78 », « Inès » et « C’est noté : le SMS partira aujourd’hui à 19:30. ».
   Le seul texte d'exemple restant est celui du numéro, à l'état initial (11,2-11,7 s), avant la frappe.
2. **Plus rien hors de x 100-940 pendant « C’est noté »** : la carte de saisie est élargie (x 116-936, échelle 0,781,
   texte ≈ 28 px) et le zoom ramené à ×1,02 (au-delà de ×1,024, la carte sortirait de la zone). Seul le cadre noir de
   la tablette dépasse à droite (objet, pas contenu).
3. **« 5,0 » d'un bloc** (approche -0,03 em comme la v1) ; « 13 » et « 41 » à -0,008 em : « 41 avis » se lit sans « l ».
Preuves : `images/verif-v3.png` (15 instants, zone tracée, de 11,3 à 15,3 s + 0 s + 25,5 s), gros plans
`images/gros-plan-0.png`, `gros-plan-14.5.png`, `gros-plan-26.0.png`.
