# D · Vitrine de nuit · auto-audit (12/12/2026)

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
