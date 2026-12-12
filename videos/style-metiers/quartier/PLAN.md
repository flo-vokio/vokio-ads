# C · Le quartier · style et plans (ébauche onglerie, 12/12/2026)

> Après l'audit indépendant, le film passe à 30,0 s : les instants à jour sont dans `minutage.js` (source unique de
> l'image et du son), les corrections dans la section « Après audit » de CONTROLE.md. Les tableaux ci-dessous décrivent
> la première version de 22,0 s.

L'héritier de « Carte sur table » (risographie « Deux encres ») ramené à Vokio : un plan de quartier FICTIF vu de dessus,
imprimé en deux encres, sur lequel le poids des avis se voit. Même histoire et même texte que les trois autres ébauches
(`../BRIEF.md`).

## 1. Style

**Encres (deux, et rien d'autre dans le dessin)**
| Rôle | Valeur | Usage |
|---|---|---|
| papier | `#FBF9F2` (ivoire Vokio) + `grain.png` de Carte sur table en multiply 0,30 | fond de tout le film, fin comprise |
| encre 1 · noir | `#262019` | textes, îlots (trame), contours, aiguilles, passants |
| encre 2 · solaire | `#EFA424` | les épingles, le jardin (trame), le chemin d'Inès (pointillé), la grande aiguille, l'ombre de repérage des grands titres, le point du ı |

Choix du papier : l'ivoire Vokio plutôt que le #F2F1EC de Carte sur table, pour que la fin (aux couleurs Vokio) soit le même
papier que le film : aucune coupure de fond à la carte de fin. Le grain l'assombrit déjà vers un papier d'impression.
Choix du solaire : #EFA424 (et pas #E5701F) parce que c'est le point du wordmark : l'épingle d'Ongles Garance DEVIENT le point
du ı à la fin. Le solaire ne porte jamais de texte (contraste trop faible sur ivoire) : il porte des aplats et des trames.

Exceptions assumées (le vrai) : la carte de saisie de app.vokio.fr (vraies captures), l'iPhone et Messages d'iOS, la page
d'avis ; la mention « Établissement fictif » en #6F695F (règle des films Réputation).

**Repérage** : tout le calque solaire de la carte est décalé de (+4, +3,5) unités du plan par rapport au noir (il suit la
caméra : c'est UNE feuille imprimée qu'on filme). Les contours d'îlots sont doublés, décalés de (-3, -2,5) comme les cartes de
Carte sur table. Les grands titres portent une ombre solaire nette (5 px, 4 px) qui se pose par une passe d'impression.

**Règles d'impression reprises de Carte sur table** : masquer avec `display`, jamais `visibility` ; pas de multiply d'une encre
sur elle-même (solaire sur solaire interdit : le chemin d'Inès ne croise aucune épingle) ; pas de fondu d'opacité sur une
encre (une encre apparaît d'un coup, décalée, puis glisse à sa place en 0,26 s : `passe`) ; traits dessinés par
`pathLength=1000` + `stroke-dashoffset`.

**Typographie** : Instrument Serif pour tous les titres (accroche 150 px, légendes 96 px, seconde ligne en italique pour
« en 2 mois. »), Geist 38 px pour les deux noms d'établissements (halo papier de 12 px, comme une étiquette de carte ; Ongles Garance au-dessus de son épingle, Nail Studio Lys dessous), Geist
36 px pour la mention ; Geist Mono une seule fois (vokio.fr/avis, fin). Espace fine insécable (U+202F) avant « : ».
Apostrophe typographique (’).

**Le plan (fictif)** : grille de rues déformée (sommets décalés au hasard, graine fixe : pas de symétrie), une rue principale
plus large, une avenue en biais qui coupe les îlots, une place (fontaine + arbres en cercles), un jardin en trame solaire. Îlots
= trame de points noirs tournée de 28° (pas 15, rayon 4) + contour noir décalé. Aucune interface, aucun logo, aucune épingle en
goutte : une épingle = un disque solaire plein dont l'AIRE est proportionnelle au nombre d'avis (rayon 30 × √(avis / 13)
unités), centré sur un point noir (l'adresse).
Ongles Garance (13 avis) : rayon 30 ; Nail Studio Lys (212 avis) : rayon 121 (4 fois plus large, 16 fois l'aire) ; Ongles
Garance à 41 avis : rayon 53.

**Mise en page 9:16** : titres de y 285 à ~560 sur papier ; le plan occupe une bande pleine largeur de y 640 à 1800 (bord
haut net, comme une planche) ; tout ce qui compte (épingles, noms, passants) entre y 660 et 1240, x 100 à 940 ; mention à
y 1840 sur papier.

**Mouvement** : caméra continue sur le plan (centre et échelle) par ressorts en forme close (somme d'un ressort amorti par
changement, `k = 38, d = 12,5`, légèrement sous-amorti : pas de translation linéaire). Passants et cliente : avancent sur
l'axe des rues avec une vitesse qui démarre et s'arrête en douceur (`sine.inOut`). Épingles : passe d'impression. Titres :
bascule instantanée (coupe franche, grammaire de Carte sur table), ombre solaire qui se pose. iPhone et formulaire : réglages
des films Réputation (power3.out à l'entrée, power2.in à la sortie).

**Son** : musique `reputation/ticket/son/lit-1.wav` (Rhodes, contrebasse, balais, 96 BPM, fa majeur, déjà payée) avec un
saut sur la grille : film 0 à 10,225 s = piste 1,036 à 11,261 s (intro puis groove, qui entre pile sur « Vos clientes sont
ravies. »), puis film 10,225 s = piste 21,261 s (temps 34, la « tension » : batterie coupée, contrebasse qui monte, sous
l'horloge qui tourne), la « résolution » arrive à 13,975 s (SMS reçu) et l'accord final finit le film. Bruitages : cache du
labo (gratuit) + synthèse. Sonie -14 LUFS, crête ≤ -1 dBTP.

## 2. Plans (au dixième de seconde ; 30 i/s ; 22,0 s = 660 images)

Grille musicale du film : temps à 0,225 + 0,625 n (avant 10,225 s), puis 0,625 m - 11,025.

| Instant | Plan | Ce qu'on voit (3 éléments au plus) | Son |
|---|---|---|---|
| 0,00 | 1 · Accroche | « 5,0 étoiles. » / « 13 avis. » (150 px) · le plan serré sur Ongles Garance (échelle 1,45), petite épingle solaire qui s'imprime (passe 0,00 → 0,26) · « Ongles Garance » | goutte d'encre (épingle) |
| 0,0 → 2,0 | | la caméra recule à peine (1,45 → 1,38) : le plan respire | Rhodes seul |
| 1,95 → 3,4 | 2 · La voisine | la caméra recule et glisse vers l'est (échelle 0,74) : les deux adresses dans le champ | papier qui glisse |
| 2,10 | | « La voisine : » / « 4,8 et 212 avis. » (bascule) | |
| 2,725 | | Nail Studio Lys s'imprime : grand disque solaire (rayon 121), nom à 2,85 | coup mat + goutte d'encre |
| 3,975 | 3 · Devinez | « Devinez qui » / « on choisit. » | |
| 3,7 → 5,1 | | quatre passants (points noirs) arrivent par les rues et entrent chez Lys, l'un après l'autre | un petit tic à chaque entrée |
| 5,225 | 4 · Ravies | « Vos clientes » / « sont ravies. » ; la caméra revient vers Ongles Garance et la place (échelle 1,1) | le groove entre |
| 5,6 | | la porte : un point noir sort de l'épingle d'Ongles Garance | clochette de porte |
| 5,7 → 7,5 | | elle descend la rue principale vers la place ; son chemin se dessine derrière elle en pointillé solaire | plume sur papier, très bas |
| 6,475 | | « Elles oublient » / « de le dire. » | |
| 7,725 | 5 · L'encaissement | coupe : papier seul ; « À l’encaissement, » / « son numéro. » ; vraie saisie de app.vokio.fr (carte 0,78, entrée 7,85) | papier qui glisse |
| 8,15 → 8,865 | | 06 39 98 41 78, un chiffre toutes les 0,055 s | une touche par chiffre |
| 8,98 → 9,205 | | « Inès », une lettre toutes les 0,075 s (états fabriqués sur le banc étalonné, `outils/saisie_ines.py`) | une touche par lettre |
| 9,35 / 9,6 / 9,75 | | champ quitté / bouton enfoncé / « C’est noté : le SMS partira aujourd’hui à 12:42. » (carte qui s'allonge) | clic à 9,6 |
| 10,225 | 6 · Deux heures | coupe ; « Deux heures plus tard, » / « vernis sec : » ; horloge deux encres à 10:42 (passe solaire 10,35) | tension (saut de musique), goutte d'encre |
| 10,45 → 11,25 | | la grande aiguille fait deux tours, la petite avance de 60° : 12:42 | tics qui accélèrent puis ralentissent |
| 11,45 | 7 · Le SMS | le vrai iPhone monte (0,75 s) PAR-DESSUS l'horloge, qui disparaît une fois couverte (12,2) ; mention effacée | téléphone qui glisse |
| 12,1 | | « SMS / Aujourd’hui 12:42 », la bulle : « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance : https://vokio.fr/a/k7Qm2 » | notification |
| 13,975 | | (lecture) | la résolution, toute la formation |
| 14,6 | | toucher sur le lien | toucher |
| 14,9 | | Safari : page d'avis d'Ongles Garance, compte « Inès Morel » | |
| 15,2 → 15,88 | | le doigt glisse sur les 5 étoiles, une toutes les 0,17 s ; « Publier » bleu à 15,98 | une montée douce |
| 16,7 | | l'iPhone redescend (0,45 s) ; la coupe suivante tombe pendant sa sortie | souffle |
| 17,1 | 8 · Deux mois | coupe ; « 5,0 étoiles. » / « 13 avis. » (même place que l'accroche) ; le plan large, les deux épingles | papier qui glisse |
| 17,3 → 18,55 | | le compteur monte 13 → 41 (lent, vite, lent) ; l'épingle d'Ongles Garance grossit avec lui (aire ∝ avis) ; « en 2 mois. » à 17,35 | un tic par avis |
| 17,75 → 18,8 | | cinq passants arrivent chez Ongles Garance ; la caméra glisse vers elle (échelle 0,74 → 0,78) | glissé à chaque entrée |
| 18,975 | 9 · Fin | coupe : tout disparaît sauf l'épingle d'Ongles Garance, qui vole et rétrécit jusqu'au point du ı (0,55 s) | souffle |
| 19,525 | | le point se pose : point du ı | goutte d'encre |
| 19,55 | | « Vokıo » (copie du site) s'imprime autour du point | scintillement |
| 19,8 / 20,1 / 20,45 | | « Réputation » / « Dès 19,99 € par mois » / « vokio.fr/avis » | |
| 22,0 | | fin (accord final tenu, fondu d'une seconde) | |

Mention « Établissement fictif » : de l'image 0 à la fin, effacée en 0,3 s à l'entrée de l'iPhone (11,45 s), revenue à 17,1 s.

Cohérence : encaissement à 10:42 (heure de la vraie capture), SMS à 12:42 (« aujourd’hui à 12:42 » dans l'app, horloge
10:42 → 12:42, iPhone à 12:42) ; 13 avis → 41 en 2 mois = 3,5 avis par semaine ; la voisine reste à 4,8 et 212.
Écart assumé avec la demande « l'épingle grossit jusqu'à peser autant que la voisine » : à 41 avis, l'aire honnête (∝ avis)
reste 5 fois plus petite que celle de Lys ; 212 avis en deux mois ne serait pas plausible. Le gain se montre autrement : les
passants qui allaient tous chez Lys entrent désormais aussi chez Ongles Garance.

## 3. Écarts entre ce plan et le film (après les images fixes et les premiers rendus)
- Épingles : « réserve » (le noir ne s'imprime pas sous une épingle, disque papier dans le calque noir) + anneau noir
  décalé ; plus de point noir au centre (il faisait une tache). Ongles Garance au repos dès l'image 0 (pas de passe).
- Plans larges : caméra calculée pour qu'Ongles Garance soit à x 275 et que « Nail Studio Lys » finisse avant x 940.
- Plan ondulé (sinus lent sur les sommets) et ruelles : la 1re grille faisait damier.
- Musique nivelée vers -17 dB efficaces (outils/son.py).

## 4. Série par métier (12/12/2026, soir) : mode d'emploi

Demande de Florian : revoir les timings (« des fois trop rapide, des fois trop lent »), puis un film par métier
(`../BRIEF-METIERS.md`). La version onglerie de 30 s est gardée dans
`/root/vokio-uploads/videos/style-metiers/quartier/archives/onglerie-v2/` ; `index.html` et `minutage.js` de ce dossier
restent cette version (archive). La série se fabrique ainsi :

| Fichier | Rôle |
|---|---|
| `metiers/<métier>.json` | la fiche : noms, chiffres, textes, SMS exact, prénom, plan (`quartier`, `centre`, `zone`), côté de la rue, marqueur (`rond` ou `voiture`), son de sortie (`porte` ou `moteur`) |
| `modele.html` | la composition commune (trois plans fictifs, plan présent tout le film, saisie, horloge, iPhone, chute, fin) |
| `outils/saisie.py <Prénom>` | la planche de saisie au prénom (banc étalonné sur les vraies captures, « Julie » jamais visible) |
| `outils/decliner.py <métier>` | minutage CALCULÉ par la grille de rythme → `metiers/<métier>.minutage.json` + `metiers/minutage-<métier>.md`, dossier de rendu `/dev/shm/quartier-<métier>` |
| `outils/produire.py <métier>` | tout le reste : événements, son (`outils/son.py`), rendu bridé, flashs, MP4 livré, mesures (`outils/controle.py`), planches |
| `outils/constats.py`, `outils/rapport.py <métier>` | l'auto-audit `metiers/CONTROLE-<métier>.md` (mesures réelles + grille « ça fait IA ? ») |

Un nouveau métier = une fiche JSON (+ `saisie.py` si nouveau prénom), puis `produire.py`. Environ 6 min de machine.
