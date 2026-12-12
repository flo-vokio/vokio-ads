# Style A · « Nature morte » · onglerie (12/12/2026)

Le comptoir d'Ongles Garance vu exactement de dessus (flat lay). Les objets du métier sont en papier découpé ; le texte,
l'app et l'iPhone sont « vrais » et tournent à 30 i/s. Aucune main dessinée : chaque objet est posé ou repris par une
main hors champ, et c'est son mouvement (dépassement, rebond amorti, ombre qui se resserre) qui le dit.

## Guide de style

**Lumière et ombres.** Une seule lumière, en haut à gauche : toutes les ombres tombent vers le bas et un peu à droite.
Objet posé : ombre courte et nette (décalage 3 à 6 px, flou 4 à 8 px, 22 % de noir chaud #262019). Objet tenu en l'air :
ombre longue et diffuse (décalage 26 à 34 px, flou 28 à 36 px, 12 %) et objet agrandi de 4 à 6 % (il est plus près de
l'objectif). Entre les couches d'un même objet (verre / vernis / reflet / bouchon) : une ombre d'épaisseur de papier
(1,5 px, flou 1,5 px), c'est la signature du papier découpé.

**Matière.** Aplats sans dégradé, une seule texture de papier (fibres + grain) tirée une fois par `outils/textures.py`
(graine fixe 7 pour le papier, 5 pour le comptoir), posée en multiplication sur chaque pièce : elle bouge AVEC l'objet,
jamais par-dessus. Bords nets (coupe aux ciseaux), aucun contour dessiné.

**Couleurs (DA Plein Jour).** Comptoir #F4F1E8 (ivoire de l'app) grainé ; cartes et papier #FFFDF8 ; noir chaud #262019
(bouchon, repose-main, écran de la lampe) ; vernis solaire #E5701F ; étoiles #EFA424 ; lime gris rosé #D9C9C0 ; gris
texte #6F695F. Aucune lueur néon : la seule lumière colorée est la flaque blanc chaud de la lampe, qui s'éteint.

**Échelle réelle.** 1 mm ≈ 3,4 px au comptoir (plans 1 à 3 et 5) : flacon 30 × 78 mm (bouchon long de 40 mm) → 102 ×
265 px ; fiche 240 × 105 mm ; ticket 58 mm de large → 197 px... trop étroit pour un texte ≥ 36 px : le ticket est
rapproché de l'objectif (plan 5 seul, échelle 5,6 px/mm, ticket 325 px de large). Plan 4 (le poste) cadré à 3,0 px/mm : lampe 230 × 187 mm → 690 × 560 px, repose-main 260 × 100 mm → 780 × 300 px. Les proportions internes de chaque objet sont celles du vrai.

**Texte.** Instrument Serif, légendes de 76 px en haut (y 285), première ligne droite, seconde en italique, entrée mot
par mot par cache (celle des films 4 à 6), à 30 i/s. Sur les fiches : nom en Geist 36 px #6F695F, chiffres en Instrument
Serif 96 px. Apostrophes ’, espace fine insécable avant « : », espace insécable avant « € ». Mono en capitales : le seul
usage est celui de l'app (libellés du formulaire, vraie capture).

**Cadence « à pas ».** Les objets de papier avancent à 15 i/s (chaque image tenue deux
fois à 30 i/s, l'équivalent du « sur deux » de l'animation image par image) ; texte, app et iPhone restent à 30 i/s.
(Le brief proposait 12 i/s : à 30 i/s, 12 i/s tient les images 3, 2, 3, 2 fois, une saccade irrégulière qui se lit comme
un défaut ; 15 i/s est régulier.) Les instants des objets sont posés sur la grille de 1/15 s : le son tombe sur l'image où
l'objet touche le comptoir. À vérifier image par image ; si le mélange se lit comme un défaut, tout repasse à 30 i/s.
(Après essai : les panoramiques de la caméra sont repassés à 30 i/s ; à pas, un déplacement de 1 600 px faisait des
sauts de 300 px d'une image à l'autre. Voir CONTROLE.md.)

**Geste « posé par une main ».** Entrée depuis un bord, objet agrandi de 5 %, ombre longue ; trajet en 0,40 s
(back.out, dépassement de 2 à 3 % de la distance) ; l'échelle redescend à 1 sur la fin (power2.in), petit écrasement
0,99 → 1 au contact ; l'ombre se resserre en même temps (power2.out). Reprise : l'objet se soulève sur place (0,15 s,
ombre qui s'allonge, +4 %), puis part vers un bord (0,30 s, power3.in). Jamais de translation linéaire.

**Zones de sécurité.** Tout ce qui compte dans x 100-940, y 270-1248. Mention « Établissement fictif » en Geist 36 px
#6F695F à top 1840, présente en continu, effacée pendant l'iPhone.

## Les plans (secondes, état final après corrections ; « p » = à pas 15 i/s, « c » = continu 30 i/s)

Source unique : `outils/fabriquer.py` (dictionnaire M) → `minutage.json`, relu par `outils/son.py`.

| Instant | Plan | Ce qu'on voit | Son |
|---|---|---|---|
| 0,0 | 1 Accroche | Comptoir ; fiche A « Ongles Garance », 5 étoiles, « 5,0 étoiles. » / « 13 avis. » (y 395-760), déjà posée : accroche lisible à l'image 0 | musique dès 0 (lit-1 à partir du temps 11, entrée adoucie 0,25 s) |
| 0,20-0,60 p | | Flacon de vernis solaire posé en bas à droite (contact 0,60) | glissement + toc à 0,60 |
| 1,20-1,67 p | 2 Voisine | Le flacon est repris (soulevé 0,13 s, part à droite) | glissement |
| 1,67-2,07 p | | Fiche B « Nail Studio Lys », 4,8 étoiles, « La voisine : » / « 4,8 et 212 avis. » posée sous A (contact 2,07) | papier + contact à 2,07 |
| 3,10 c | 3 Choix | « Devinez qui on choisit. » (le groove entre à 3,1 s) | |
| 3,87-4,33 p | | Fiche B soulevée puis emportée vers le haut à droite : c'est elle qu'on choisit | papier |
| 4,35 c | | légende sortie | |
| 4,47-5,17 c | panoramique | Le comptoir glisse jusqu'au poste (caméra continue, power3.inOut) | souffle à peine audible |
| 5,15 c | 4 Poste | Lampe LED, minuteur « 01 », repose-main creusé ; « Vos clientes sont ravies. » | |
| 6,07 | | Bip : « 00 » puis « 60 » à 6,47, l'intérieur éclairé de la lampe s'éteint | bip-bip 6,07 |
| 6,33-6,87 p | | Le creux du repose-main se regonfle (la cliente a retiré sa main) | bulle douce |
| 6,45 c | | « Elles oublient de le dire. » | |
| 7,27-7,97 c | panoramique | Le comptoir glisse jusqu'à la caisse ; ticket « Ongles Garance / Pose gel / 10:42 35,00 € » | souffle |
| 8,00 c | 5 Caisse | « À l’encaissement, » / « son numéro. » | |
| 8,07-8,47 p | | Carte de l'app (vraie capture) posée au-dessus du ticket (contact 8,47) | papier + contact |
| 8,60-9,38 c | | 06 39 98 41 78 tapé (14 états, 0,06 s) | 14 touches |
| 9,50-9,74 c | | « Inès » (4 états montés sur la vraie capture, banc étalonné à 75 dB) | 4 touches |
| 9,73-10,13 p | | Le ticket est tiré de sous la carte : la cliente part avec | ticket qui glisse |
| 9,90 / 10,10 / 10,25 c | | Rempli, bouton enfoncé, « C’est noté : le SMS partira aujourd’hui à 12:42. » | clic 10,10 |
| 10,87-11,33 p | | La carte est reprise ; légende sortie à 10,90 | papier |
| 11,20 c | 6 SMS | « Deux heures plus tard, » / « vernis sec : » | |
| 11,40-11,95 c | | L'iPhone (vrai, Messages d'iOS) posé à plat, de biais puis droit, ombre qui se resserre | verre qui glisse + contact |
| 12,10 c | | SMS reçu à 12:42, texte exact | notification |
| 14,40 / 14,70 c | | Toucher du lien, Safari s'ouvre (page d'avis, « Ongles Garance », « Inès Morel ») | toucher |
| 15,15-15,83 c | | 5 étoiles (0,17 s chacune), « Publier » passe au bleu | montée |
| 16,45-16,99 c | | L'iPhone est repris et sort par le bas ; légende sortie | |
| 16,85 c | 7 Résultat | « En 2 mois : » | |
| 17,00-17,40 p | | La fiche A revient (contact 17,40), « 13 avis. » | papier + contact |
| 17,50-18,70 c | | 13 → 41 avis, un par image au plus (sine.inOut), accord final de la musique à 18,75 | 28 tics, le dernier plus présent |
| 19,00 / 19,07-19,53 | | Légende sortie, fiche reprise vers le haut | papier |
| 19,45 c | 8 Fin | Halo solaire, « Vokıo » (copie du site), « Réputation » 20,2, « Dès 19,99 € par mois » 20,6, « vokio.fr/avis » 20,95 | scintillement 20,45 |
| 22,00 | | fin (660 images) | fondu 1 s |

Éléments simultanés (hors mention et comptoir) : au plus 3 (fiche A + flacon ; A + B ; légende + A + B ; légende + lampe
+ repose-main ; légende + carte + ticket ; légende + iPhone ; légende + fiche ; mot + prix + adresse).

## Cohérence des chiffres
Fiche A : 5,0 / 13 avis → 41 avis en 2 mois (28 avis pour ~140 clientes, 1 sur 5 : plausible). Fiche B : 4,8 / 212.
Ticket 10:42 → SMS reçu à 12:42 (« deux heures plus tard », délai de l'offre Essentiel) → « C’est noté : … aujourd’hui à
12:42. » (vraie capture). SMS : « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance :
https://vokio.fr/a/k7Qm2 », expéditeur « Vokio ». Prix : « Dès 19,99 € par mois ».
