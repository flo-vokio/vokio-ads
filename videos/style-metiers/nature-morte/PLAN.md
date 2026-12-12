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

## Les plans (version après audit, 29,0 s ; « p » = à pas 15 i/s, « c » = continu 30 i/s)

Source unique : `outils/fabriquer.py` (dictionnaire M) → `minutage.json`, relu par `outils/son.py`. Temps de lecture
visés : ≈ 0,35 s par mot + 0,5 s ; SMS ≥ 4,5 s ; « C’est noté » ≥ 1,5 s ; prix et adresse ≥ 3 s.
La première version (22 s, lampe LED) est décrite dans l'historique git ; l'audit l'a remplacée.

| Instant | Plan | Ce qu'on voit | Son |
|---|---|---|---|
| 0,0 | 1 Accroche | Fiche A « 5,0 étoiles. / 13 avis. » déjà posée ; décor fixe en bas (lime, deux cotons) | musique (lit-1 dès le temps 12) |
| 1,20-1,60 p | 2 Voisine | Fiche B « La voisine : / 4,8 et 212 avis. » posée sous A | papier + contact 1,60 |
| 3,95 c | 3 Choix | « Devinez qui on choisit. » (lisible ~4,2 → 6,0) | |
| 5,00-5,67 p | | Fiche B soulevée puis emportée vers la droite en 8 positions | papier |
| 6,07-6,77 c | panoramique | vers le poste | souffle |
| 6,75 c | 4 Poste | Nuancier de capsules ouvert ; « Vos clientes sont ravies. » | |
| 7,07 p | | La capsule solaire (sa couleur) sort de l'éventail | glissement |
| 7,53-7,93 p | | Le flacon de cette couleur est posé à côté | glissement + toc de verre |
| 8,70 c | | « Elles oublient de le dire. » (lisible jusqu'à 10,95) | |
| 9,47-10,27 p | | La capsule rentre, l'éventail se referme : la pose est finie | papier + petit contact |
| 11,07-11,77 c | panoramique | vers la caisse (cotons, lime et ticket défilent) | souffle |
| 11,75 c | 5 Caisse | « À l’encaissement, / son numéro. » ; ticket « Ongles Garance / 10:42 35,00 € » | |
| 11,80-12,20 p | | Carte de l'app posée | papier + contact |
| 12,30-13,64 c | | numéro (14 états) puis « Inès » (4 états) | touches |
| 13,47-13,87 p | | le ticket part (la cliente s'en va) | ticket |
| 13,65 / 13,85 / 14,00 c | | rempli, bouton enfoncé, « C’est noté : … aujourd’hui à 12:42. » (1,5 s) | clic |
| 15,53-16,20 p | | carte reprise (chevauche de 0,2 s l'arrivée de l'iPhone : aucune image vide) | papier |
| 15,85 c | 6 SMS | « Deux heures plus tard, / vernis sec : » | |
| 16,00-16,55 c | | iPhone posé à plat | verre + contact |
| 16,65 c | | SMS à 12:42 (lisible 4,5 s) | notification |
| 21,15 / 21,45 c | | toucher du lien, Safari | toucher |
| 21,90 c | | UN appui sur la 5e étoile, les cinq se remplissent en cascade (0,05 s), « Publier » au bleu | toucher + montée |
| 22,75-23,29 c | | iPhone repris | verre |
| 23,07-23,47 p | 7 Résultat | Fiche A revient ; « En 2 mois : » (23,2) | papier + contact |
| 23,75-24,95 c | | 13 → 41 avis, un nombre par image au plus | 28 tics |
| 25,07-25,73 p | | Fiche emportée vers le bas | papier |
| 25,55 c | 8 Fin | Wordmark entier avec son point (fondu + montée), accord final de la musique | scintillement |
| 25,8 / 25,95 / 26,2 c | | « Réputation », « Dès 19,99 € par mois », « vokio.fr/avis » (3 s jusqu'à la fin) | |
| 29,0 | | fin (870 images) | fondu 0,5 s |

## Cohérence des chiffres
Fiche A : 5,0 / 13 avis → 41 avis en 2 mois (28 avis pour ~140 clientes, 1 sur 5 : plausible). Fiche B : 4,8 / 212.
Ticket 10:42 → SMS reçu à 12:42 (« deux heures plus tard », délai de l'offre Essentiel) → « C’est noté : … aujourd’hui à
12:42. » (vraie capture). SMS : « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance :
https://vokio.fr/a/k7Qm2 », expéditeur « Vokio ». Prix : « Dès 19,99 € par mois ».
