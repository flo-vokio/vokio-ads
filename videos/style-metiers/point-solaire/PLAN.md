# B · Le point solaire · onglerie (ébauche du 12/12/2026)

Héritier du film vitrine « Le point sur le i » : le point orange du ı de « Vokıo » est le personnage. Il porte l'action
de la première à la dernière image et revient se poser sur le ı du wordmark. Décor en ligne claire.

## Guide de style

**Fond et encre.** Ivoire #FBF9F2 partout, encre #262019, gris #6F695F pour le secondaire. **Une seule couleur vive :
le solaire #EFA424, réservée au point.** Les seules autres couleurs sont celles des objets VRAIS (capture de l'app,
iPhone, page d'avis), qui viennent telles quelles des films Réputation.

**Ligne claire.** Un trait unique : 4 px, encre pleine, extrémités et jonctions arrondies, aucune hachure, aucun
dégradé, aucune ombre, aucun remplissage hors ivoire. Les objets se dessinent (`pathLength` 1, `stroke-dashoffset`
1 → 0, power2.out) dans l'ordre où une main les tracerait (contour d'abord, détails ensuite), et se défont en sens
inverse, plus vite (sorties plus courtes que les entrées). Peu d'objets, justes : lampe LED en arche, flacon de vernis,
table, porte vitrée et sa clochette, horloge murale. Si un objet n'est pas crédible au premier regard, il sort.

**Typographie.** Instrument Serif pour les phrases (92 à 180 px), la seconde ligne en italique quand il y en a deux ;
Geist pour les chiffres des fiches (≥ 40 px) ; Geist Mono une seule fois par écran au plus (adresse de fin).
Entrées par masque de ligne (le mot monte de sa ligne de base), sorties vers le haut en fondu court.

**Le point.** Disque plein de 44 px (le diamètre du point du ı d'un wordmark de 400 px : il ne change jamais de taille).
Physique de petit objet : sauts balistiques (x à vitesse constante, y en parabole, gravité visible), anticipation
(écrasement 70 ms avant l'envol), étirement léger dans le sens de la vitesse en vol (≤ 12 %), écrasement à l'impact
(≤ 28 %) amorti en 0,3 s, le contact reste collé à la surface, rebonds amortis (hauteur × 0,35 à chaque rebond),
roulement qui ralentit. Jamais de translation linéaire, jamais de flottement sans appui. Toute sa trajectoire est une
fonction pure du temps (`etat(t)`) : seek dans n'importe quel ordre.

**Son.** Musique prise dans l'existant (Rhodes, contrebasse, balais : `reputation/ticket/son/lit-1.wav`, fa majeur),
raccourcie sur la grille. Chaque geste du point a son son, synthétisé (numpy) : impact feutré dont le niveau suit la
vitesse d'arrivée, petit « tink » de verre contre la porte, tic par graduation de l'horloge, éclosion à la sortie de
l'étoile. Bruitages des objets : clochette de porte (synthèse), touches, clic, notification, étoiles (outils Réputation).
Fin : signature Vokio la · sol · ré, le ré sur le contact du point avec le ı. -14 LUFS, crête ≤ -1 dBTP.

**Mise en page.** Tout ce qui compte dans x 100-940, y 270-1248. Trois éléments au plus (phrase, objet, point).
Mention « Établissement fictif · captures réelles de app.vokio.fr », 36 px #6F695F, top 1840, de l'image 0 à la fin,
effacée pendant l'iPhone.

## Liste des plans · VERSION AVANT AUDIT (22,0 s). La version livrée (29,67 s) suit les instants de minutage.js et
## le tableau « Après audit » de CONTROLE.md ; ce tableau garde la logique des plans, plus les secondes exactes

### Ancien tableau (22,0 s, 660 images à 30 i/s) (minutage.js, journal : `node outils/journal.js`)

Première version de ce tableau écrite avant le code ; recalée après les images fixes et l'audit (chevauchements de
textes entre plans, trajectoires qui traversaient des lettres, horloge trop lente à s'effacer). Les instants du point
sont CALCULÉS (gravité 5 600 px/s², durée de chaque saut déduite de sa hauteur) : ils tombent rarement sur un dixième rond.

| t (s) | Image | Point | Son |
|---|---|---|---|
| **A · accroche** | | | Rhodes seul (intro de lit-1) |
| 0,0 | « 5,0 étoiles » / « 13 avis. » (Instrument Serif 168 px, interligne 1,28), lisible à l'image 0 | il EST le point final de « étoiles » | |
| 0,8-1,13 | | se laisse tomber sur la ligne de « avis. », à droite du point noir ; 2 rebonds | impact feutré + 2 plus faibles |
| 1,54-1,84 | | bondit entre les deux lignes, par-dessus « avis », sans toucher une lettre, se pose sur le « 13 » ; 2 rebonds | impacts |
| 2,1-2,45 | l'accroche sort | attend que son appui ait disparu | |
| **B · la voisine** | | | |
| 2,2 | « La voisine : 4,8 » / « et 212 avis. » (92 px) | | |
| 2,45-3,1 | la fiche se dessine (cadre, séparateur), les deux lignes s'écrivent | saut (2,42) et pose sur le « 13 » de Garance (2,94) | plume, impact |
| 3,32-3,80 | | saut puis chute lourde sur le « 212 » (écrasement 0,2), le 212 cède de 4 % et revient | impact sourd |
| 4,12-4,55 | | rebond, puis remonte sur son « 13 » | impacts |
| 3,95 / 4,05 | sortie de la 1re phrase / « Devinez qui on choisit. » | | |
| 4,68-5,1 | les lignes s'échangent (ressort amorti) : Lys en tête | descend avec Garance | souffle léger |
| 5,12-5,55 | phrase et fiche sortent, le trait se défait | petit saut vers la table (5,2-5,43) | |
| **C · le salon** | | | |
| 5,25-6,0 | ligne claire : sol, table de manucure, lampe LED en arche, flacon de vernis | rebonds sur la table | plume, impacts |
| 5,3 | « Vos clientes sont ravies. » | | |
| 6,05 | la porte (hors champ) se dessine | | |
| 6,3-7,15 | la caméra glisse vers la porte (power2.inOut) | | |
| 6,42 | la porte s'ouvre, hors champ : on entend la clochette (la cliente sort, jamais montrée) | | clochette |
| 6,48-6,68 | | roule vers le bord de la table, tombe | |
| 6,9-7,18 | la porte se referme au groom, petit rebond du battant | rebondit au sol (6,99), roule après elle | clochette + battant (7,18) |
| 7,2 | « Elles oublient de le dire. » (italique) | | |
| 7,2-7,91 | | freine et s'arrête devant la porte refermée | |
| 8,2-8,5 | tout se défait | bondit (8,32) | |
| **D · l'encaissement** | | | |
| 8,52 | « À l’encaissement, » / « son numéro » ; la vraie saisie de app.vokio.fr | se pose en fin de « son numéro » (9,0) : il devient le point final | impact |
| 8,85-9,5 | numéro tapé (14 états, 0,05 s) | | touches |
| 9,65-9,89 | prénom « Inès » (I, In, Inè, Inès ; états montés par outils/ines.py) | | touches |
| 10,16 / 10,3 | « Demander un avis » pressé / « C’est noté : le SMS partira aujourd’hui à 12:42. » | | clic |
| 10,62 | sortie | | (saut de musique à 10,398, sur une barre) |
| **E · deux heures, le SMS** | | | |
| 10,98-11,5 | l'horloge murale se dessine, 10:42 | se laisse tomber au bout de la grande aiguille (11,46) | plume, impact |
| 11,0 | « Deux heures plus tard, » / « vernis sec : » | | |
| 11,66-12,56 | deux heures : la grande aiguille fait deux tours, la petite avance de 60° | emporté au bout de l'aiguille | 24 tics, un par graduation, qui suivent la vitesse |
| 12,57-12,77 | l'horloge se défait | saute vers le haut (12,68) | |
| 12,66-13,41 | le VRAI iPhone monte (Messages, 12:42) | retombe dans l'écran à la queue de la bulle (13,30) | souffle |
| 13,30 | la bulle du SMS naît de lui : il devient la notification | disparaît | notification |
| 13,3-15,45 | SMS lisible 2,15 s | | |
| 15,45 / 15,75 | toucher du lien / Safari ouvre la page d'avis | | toucher |
| 16,03-16,71 | le doigt glisse sur les 5 étoiles | | montée des étoiles |
| 16,85 | | éclot de la 5e étoile | éclosion |
| 16,85-17,4 | la phrase sort, l'iPhone redescend | saut vers le compteur (17,03) | |
| **F · le compteur** | | | |
| 17,0 | fiche « Ongles Garance · ★ 5,0 · 13 avis » | | plume |
| 17,62 | | se pose sur le 13 : 13 → 14 | impact + GRAND ACCORD de la musique |
| 17,74-18,52 | le compteur monte jusqu'à 41 | rebonds amortis sur le chiffre | un tic par avis |
| 18,0 | « en 2 mois » (italique) | | |
| 19,08-19,5 | phrase et fiche sortent | s'envole (19,15) | la de la signature (19,09) |
| **G · la fin** | | | |
| 19,45-20,0 | « Vokıo » (copie du site), révélé de gauche à droite | arc jusqu'au ı ; contact 19,70 ; deux petits bonds ; repos 20,03 | ré au contact, musique -6 dB |
| 20,39 | le point du wordmark prend le relais du point (invisible : même place, même taille, ≤ 1 px) | | |
| 20,35 / 20,7 / 21,0 | « Réputation » / « Dès 19,99 € par mois » / « vokio.fr/avis » | | queue de la signature, fondu final |

Cohérence : saisie à 10:42 dans l'app (vraie capture : « aujourd’hui à 12:42 »), horloge 10:42 → 12:42, iPhone à
12:42 : « deux heures plus tard » est exact. 13 avis → 41 « en 2 mois » : 28 avis en 2 mois, un peu plus de 3 par
semaine pour un salon qui voit 40 à 60 clientes par semaine, plausible.

## Refaire

    /root/.pwtest/bin/python outils/ines.py          # états « Inès » de la saisie (docker cp en lecture seule)
    /root/.pwtest/bin/python outils/mesurer.py       # ancres.js, après tout changement de mise en page des textes
    node outils/journal.js > son/journal.json        # instants calculés (image = son)
    python3 outils/son.py                            # son/mix.wav (-14 LUFS, ≤ -1,5 dBTP)
    flock /tmp/hf-rendu.lock systemd-run --scope -p MemoryMax=2G -p CPUQuota=200% -- /opt/vokio-ads/bin/hf render . --fps 30 -o /dev/shm/point-solaire-muet.mp4
    python3 outils/son.py --livrer /dev/shm/point-solaire-muet.mp4 /root/vokio-uploads/videos/style-metiers/point-solaire-onglerie.mp4
    python3 outils/planche.py <mp4> /root/vokio-uploads/videos/style-metiers/point-solaire-planche.png
    python3 outils/bande.py <mp4> <png> DEBUT FIN [PAS] [x,y,l,h] [colonnes]   # un mouvement image par image

## Série par métier (12/12 soir, BRIEF-METIERS.md)

La composition de l'onglerie v2 est archivée (`archives/onglerie-v2/`, MP4 dans
`/root/vokio-uploads/videos/style-metiers/point-solaire/archives/onglerie-v2/`). La série est factorisée :
`metiers/<métier>.json` (textes, chiffres, SMS) + `outils/decors.py` (décor en ligne claire, signe du départ de la
cliente) + `gabarit.html` + `minutage.js` (nouvelle grille de rythme, commune) → `outils/construire.py <métier>` →
`films/<métier>/` (GÉNÉRÉ). Chaîne complète : `python3 outils/produire.py <métier>` (construire, son, rendu bridé,
livraison, planche, mesures sur le MP4), puis `outils/transitions.py`, `outils/controle_md.py`. Minutage prévu :
`films/<métier>/minutage-<métier>.md` ; audit : `films/<métier>/CONTROLE-<métier>.md`.
