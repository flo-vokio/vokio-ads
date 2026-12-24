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
