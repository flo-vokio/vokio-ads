# Garage Ferrand (garage) · auto-audit · série « C · Le quartier » (12/12/2026)

Film : `/root/vokio-uploads/videos/style-metiers/quartier/garage.mp4` (784 images, 26,13 s, 1080×1920, 30 i/s) ; planche `/root/vokio-uploads/videos/style-metiers/quartier/garage-planche.png`.
Minutage calculé avant rendu : `metiers/minutage-garage.md`. Preuves : `images/garage/` (zones.png, transitions-1..3.png,
chaque transition image par image à ±3 images).

## Durées lisibles MESURÉES sur le MP4 (`outils/controle.py`, image par image)

| Moment | Mesuré | Règle (BRIEF-METIERS, répartition de l'audit du 13/12) | Respectée |
|---|---|---|---|
| « 4,8 étoiles. / 30 avis. » | 2,00 s immobile | ≥ 2,00 s | oui |
| « Le garage d’à côté : / 4,5 et 264 avis. » | 2,40 s immobile | ≥ 2,40 s | oui |
| « Devinez qui / on choisit. » | 2,20 s immobile | ≥ 2,20 s | oui |
| « Vos clients / sont ravis. » | 1,90 s immobile | ≥ 1,90 s | oui |
| « Ils oublient / de le dire. » | 1,50 s immobile | ≥ 1,50 s | oui |
| « À la remise des clés, / son numéro. » | 2,90 s immobile | ≥ 2,35 s | oui |
| « Deux heures plus tard, / de retour chez lui : » | 5,77 s immobile | ≥ 2,40 s | oui |
| chiffre final « 52 avis. » (immobile) | 2,20 s immobile | ≥ 2,20 s | oui |
| « C’est noté » | 1,20 s | 1,2 s | oui |
| SMS : toucher après l'arrivée de la bulle | 1,63 s (bulle 14,73 s, toucher 16,37 s) | 1,6 à 1,8 s (règle de série du 13/12) | oui |
| SMS : plus longue image figée entre la bulle et le toucher | 0,00 s | aucune attente (< 0,5 s) | oui |
| Étoiles pleines tenues avant la sortie | 0,67 s | 0,6 s | oui |
| Scène iPhone entière | 4,55 s | 5 à 6 s | NON |
| « en 2 mois. » (avec le chiffre final) | 2,20 s | ≥ 1,6 s | oui |
| Fin : prix (puis adresse) lisibles | 2,57 s | ≥ 2,5 s | oui |
| Son sur la dernière demi-seconde (par 0,1 s) | -19,30, -20,00, -22,40, -28,30, -37,30 dB | son jusqu'à la dernière image | oui |
| Images entièrement figées ≥ 0,5 s | 0,73 s à 8,63 s; 0,60 s à 11,70 s; 0,63 s à 17,53 s; 0,90 s à 21,80 s | ≤ 1,5 s | oui |
| Durée totale | 26,13 s | 24 à 27 s | oui |

## Mesures techniques

- `flashs.py` : garage.mp4 784 images, flashs : aucun
- Sonie du MP4 : I:         -13.8 LUFS · Peak:       -1.5 dBFS (visé -14 LUFS, crête ≤ -1 dBTP)
- Émergence des bruitages (crête contre niveau efficace de la musique, `outils/emergence.py`) :

```
clic     n= 1  émergence min  +5.0 dB  moyenne  +5.0 dB
compte   n=22  émergence min  -1.1 dB  moyenne  +5.3 dB
coup     n= 1  émergence min  +5.1 dB  moyenne  +5.1 dB
encre    n= 4  émergence min  +4.0 dB  moyenne  +4.6 dB
entree   n= 9  émergence min  +6.9 dB  moyenne  +9.5 dB
logo     n= 1  émergence min  +5.4 dB  moyenne  +5.4 dB
montee   n= 1  émergence min  +2.8 dB  moyenne  +2.8 dB
moteur   n= 4  émergence min  -0.6 dB  moyenne  +1.7 dB
notif    n= 1  émergence min  +4.7 dB  moyenne  +4.7 dB
papier   n= 4  émergence min  +1.7 dB  moyenne  +2.1 dB
souffle  n= 2  émergence min  +4.0 dB  moyenne  +8.0 dB
tic      n= 8  émergence min  +4.6 dB  moyenne  +7.1 dB
touche   n=19  émergence min  +3.7 dB  moyenne  +4.6 dB
toucher  n= 2  émergence min  +3.0 dB  moyenne  +3.0 dB
verre    n= 1  émergence min  +8.0 dB  moyenne  +8.0 dB
```

## Grille « ça fait IA ? »

1. **Objet à la forme fausse ?** Non. Le métier est signé par un pictogramme dessiné en encre noire dans les deux épingles (clé plate), lisible à 34-72 px (gros plan vérifié), par un son de métier dès l'accroche (moteur au ralenti) et par un bruitage de sortie propre (moteur qui démarre et s'éloigne). Aucun objet en perspective, aucune main. iPhone, Messages, toucher et page d'avis = gabarit des films Réputation (inchangé) ; horloge = géométrie de Carte sur table, angles exacts 10:42 → 12:42.
2. **Symétrie, dégradés, néon, particules ?** Non. Un plan propre au métier (zone d'activité : avenue, rond-point, parcelles, hangars de tailles différentes, parkings inégaux ; voitures vues de dessus (pare-brise, lunette)) ; fonds de parcelles tirés au hasard (graine fixe) dans chaque îlot, trame FIXE à l'écran ; deux encres en aplats et trames ; les seuls dégradés sont ceux des vraies interfaces.
3. **Plus de trois éléments ? Étiquettes inutiles ? Texte en double ?** Au plus trois : titre + plan ; titre + carte de saisie + plan ; titre + horloge + plan ; titre + iPhone + plan. Le concurrent est toujours ENTIER dans l'image ou tout à fait hors champ (cadrage choisi par règle, `cadrer()`), et sous l'iPhone il est hors champ ou caché entier derrière lui. Étiquettes : deux noms, toujours dans x 100-940, et le nom de la rue (seul usage du mono à l'écran).
4. **Typographie ?** Espace insécable U+00A0 avant « : », apostrophes typographiques (« Le garage d’à côté »), virgule décimale, « 19,99 € » insécable, aucun tiret « — ». SMS mot pour mot de BRIEF-METIERS.md.
5. **Texte coupé, orphelin, débordement, chevauchement, fragment aux transitions ?** Aucun sur les 21 transitions vues image par image (images/garage/transitions-1..3.png, ±3 images) ; titres en bascule nette quand la caméra est posée ; la carte de saisie arrive opaque avec le premier chiffre (plus d'image semi-transparente ni d'indication « 06 12 34 56 78 »), puis s'ouvre d'un coup à chaque étape ; l'iPhone sort entièrement avant la coupe ; noms jamais rognés. Les voitures roulent sur l'avenue et passent parfois sur « AV. DES ARTISANS » (comme sur un vrai plan).
6. **Mouvement mécanique, objet qui flotte, image figée ?** Caméra en ressort posé en 0,6 s, AVANT le changement de titre ; passants et client en sine.inOut ; compteur power2.inOut ; vol de l'épingle 0,45 s en arc ; fin vivante (le bloc remonte doucement, prix puis adresse). Images figées mesurées ci-dessus.
7. **Cohérence ?** 4,8 et 30 avis → 52 en 2 mois, note 4,8 → 4,9 ((4,8 × 30 + 5 × 22) / 52 = 4,88) ; garage d'à côté 4,5 et 264 ; « À la remise des clés » ; « merci pour votre confiance » ; SMS exact (Karim, t5Wd7).
8. **Son ?** Musique existante (lit-1), fondu sur les 0,3 dernières secondes seulement (mesure du son de la dernière demi-seconde ci-dessus). Son du métier dès l'accroche (moteur au ralenti) ; sorties (moteur qui démarre et s'éloigne) ; un son par geste (épingles, caméras, passants, touches, clic, horloge, iPhone, notification, toucher, étoile, compteur, envol et pose du point, mot). Émergences mesurées. Non écouté : à vérifier au casque, surtout les synthèses (moteur).

## Après audit (audit indépendant du 13/12, `/root/vokio-uploads/videos/style-metiers/audit-quartier-metiers/RAPPORT.md`)

| Point de l'audit | Correction | État |
|---|---|---|
| C1 (bloquant) métier invisible hors textes | pictogramme du métier en encre noire dans les deux épingles (flacon de vernis, lotus, ciseaux, poteau de barbier qui tourne, clé plate) ; son du métier dès l'accroche ; bruitage de sortie propre au métier ; un plan différent par métier (fontaine, jardin public, halle de marché, vieux centre à kiosque et rue en biais, zone d'activité) ; fonds de parcelles dans les îlots | corrigé |
| C2 SMS figé, doigt presque invisible | le doigt (disque gris net, plus grand au départ, qui se resserre) part à bulle + 0,8 s ; appui à bulle + 1,7 s (règle de série du 13/12 : 1,6 à 1,8 s) ; lente poussée de l'iPhone vers la bulle ; image figée mesurée entre la bulle et l'appui : 0 s | corrigé |
| C3 coupe de l'iPhone en plein mouvement | l'iPhone sort entièrement (0,45 s) puis 0,05 s avant la coupe ; vu image par image | corrigé |
| C4 concurrent rogné au bord | cadrages choisis par règle (`cadrer()`) : le concurrent est entier dans l'image ou tout à fait hors champ, et sous l'iPhone hors champ ou caché entier derrière lui ; noms toujours dans x 100-940 | corrigé |
| C5 vol de l'épingle 0,2 s | 0,45 s en arc, le mot s'imprime à l'arrivée, puis « Réputation » | corrigé |
| C6 son coupé avant l'image | musique décalée pour finir sur une partie encore sonore de la piste, fondu sur les 0,3 dernières secondes seulement ; niveau mesuré sur la dernière demi-seconde ci-dessus | corrigé |
| C7 carte de saisie transparente, indication « 06 12 34 56 78 » | la carte arrive opaque avec le premier chiffre (plus de fondu, plus d'indication) | corrigé |
| C8 caméras trop longues, sur les changements de titre | ressort posé en 0,6 s environ, le mouvement se fait AVANT le changement de titre (le titre bascule caméra posée) | corrigé |
| C9 fin figée 2,5 s | fin vivante : le bloc remonte doucement, prix puis adresse à +0,25 s, son jusqu'au bout | corrigé |
| Répartition des durées (§ 4) | accroche 2,0 s ; Devinez 2,2 s, gag fini avant la caméra ; ravies 1,9 s ; oublient 1,5 s ; chute 2,2 s ; vol 0,45 s (mesures ci-dessus) | corrigé |
| Scène iPhone 5-6 s | avec l'appui avancé à 1,7 s (règle de série du 13/12), la scène fait 4,55 s ; je n'ai pas rallongé artificiellement | écart assumé, à trancher |
| C10 mention au pluriel, C11 la voisine absente de la chute | inchangés (signalés, pas des défauts) | voulu |
| Garage : « Garage de la Garrigue » hors zone, lots identiques, voitures-tirets | nom recalé dans x 100-940 ; hangars, nombres de bâtiments et parkings tirés au hasard par lot ; voitures avec pare-brise et lunette arrière | corrigé |
| Institut : trait pointillé visible à droite de l'iPhone | le client et sa destination sont cadrés sous l'iPhone pendant l'attente | corrigé |

## Après contre-audit (`audit-quartier-metiers/CONTRE-AUDIT.md`), vérifié à l'image sur le MP4 livré

Planches aux instants du contre-audit : `images/garage/verif-N1.png` … `verif-N8.png` (`outils/verifier.py`).

| Point | Correction | Vérification |
|---|---|---|
| N1 gag avant la question, puis plan immobile | les passants partent hors champ 0,3 s avant « Devinez qui on choisit. » et entrent chez le concurrent PENDANT la question, le dernier 0,3 s avant le départ de la caméra ; pendant « La voisine », deux passants traversent sur la rue parallèle (le plan vit, ils ne passent sur aucune épingle) | verif-N1 : aucun passant visible avant la question, entrées pendant ; images figées mesurées ci-dessus |
| N2 traits de parcelles qui pendent | parcelles dessinées SOUS les cours (la cour les recouvre) ; aucune parcelle ne part de sous une épingle (rayon final + 45) | verif-N2 : plus aucun trait sous les épingles ni dans les cours |
| N3 le doigt disparaît au toucher | le disque d'iOS arrive 0,02 s AVANT l'appui à 70 % d'opacité ; l'ombre d'approche s'efface ensuite en 0,1 s | verif-N3 : doigt visible et net sur les six images autour de l'appui |
| N4 concurrent tangent au bord, hors zone pendant la saisie | cadrages par règle : « ravies » concurrent entier dans x 100-940 et au-dessus de 1248 (ou hors champ) ; saisie : concurrent HORS CHAMP (sinon un autre coin du quartier sous la carte) ; étiquettes jamais hors de la bande du plan | verif-N4 : barbier et coiffure conformes |
| N6 vol du point brusque et droit | départ et arrivée adoucis (power2.inOut), vrai arc vers la droite | verif-N6 |
| N7 ciseaux inaudibles | trois coups de ciseaux avec courte résonance, +12 dB (émergence mesurée +10,5 dB minimum) | mesure (non écouté) |
| N8 voiture sur le nom de l'avenue et sur l'épingle | voitures sur une voie écartée du nom, roulant SOUS les épingles | verif-N8 (garage) |
| N5 scène iPhone 4,55 s | acceptée par le coordinateur (Florian trouvait le SMS lent) | sans objet |

## Ce qui reste faible

Moteur synthétisé (aucune prise en cache, aucun appel payant) : peut sonner faux, à écouter.

**Note : 7.5 / 10.**
