# Style Vokio · série par métier, 4 styles × 5 métiers (12/12/2026, soir)

Retour de Florian après avoir vu les 4 ébauches onglerie :
« Des fois il y a des éléments un peu lents. Par exemple le temps pour cliquer sur le lien quand il y a le SMS, il est un
peu lent. J'aime bien un peu tous les styles. Par contre il faut que tu revoies les timings. Des fois c'est un peu trop
rapide, des fois un peu trop lent. Il faut vraiment que tu fasses attention à ça. Le style où on est vraiment dans le salon
est vraiment pas trop mal. On va faire une vidéo par métier avec tous les styles. 5 métiers principaux pour le moment. »

Donc : chaque style produit 5 films (onglerie refait au nouveau rythme + 4 métiers). Tout le BRIEF.md reste valable
(DA, règles, zones, iPhone, son sans appel payant, rendu bridé, auto-audit), SAUF la durée, remplacée par la grille ci-dessous.

## 1. Grille de rythme (la priorité n° 1 de Florian)
Le défaut de la version précédente : une règle unique (0,35 s/mot + 0,5 s, SMS ≥ 4,5 s) a rendu certains moments
mous (le doigt qui attend sur le SMS) pendant que d'autres restaient trop vifs. Règle nouvelle : **le spectateur ne
doit jamais attendre, ni courir.**
- Une phrase seule : visible et immobile **0,25 s par mot + 0,6 s**, au minimum 1,2 s, au maximum 2,4 s. L'image
  peut continuer de vivre derrière, mais la phrase ne bouge pas pendant ce temps.
- Accroche : lisible dès l'image 0 et tenue ≥ 1,6 s.
- **SMS** : la bulle arrive (son de notification) ; le doigt part vers le lien **dès 1,2 s** après l'arrivée de la
  bulle et touche le lien vers **2,2 à 2,5 s** ; le texte reste visible pendant l'approche du doigt (on lit en
  même temps). Aucune attente du doigt immobile. Scène iPhone entière (arrivée → étoiles → sortie) : 5 à 6 s.
- Étoiles : un appui sur la 5e, cascade 0,15-0,25 s, tenue 0,6 s, puis on sort.
- « C’est noté » : 1,2 s lisible.
- Mouvements de caméra / transitions : 0,4 à 0,8 s, jamais un mouvement qui n'apporte rien. Aucune image tenue
  immobile plus de 1,5 s sans un changement (texte, son, objet).
- Compteur : montée 1,5 à 2 s (accélère puis ralentit), chiffre final + « en 2 mois. » tenus 1,6 s.
- Fin (wordmark, prix, adresse) : 2,5 s lisibles, son jusqu'au bout.
- Durée totale visée : **24 à 27 s** selon le style.
Avant le rendu, écrire `minutage-<metier>.md` (tableau : instant, ce qui entre, durée lisible, règle respectée). Après
rendu, mesurer réellement les durées lisibles sur le MP4 (images extraites) et les reporter dans CONTROLE.md.

## 2. Les 5 métiers (chiffres = médianes réelles de la liste de prospection d'Aubagne, 3 600 commerces)
Noms fictifs : vérifier qu'ils n'existent pas dans
`/root/vokio-deploy/prospection-reputation-261126/sortie/prospects.json` (champ `nom`) ; en cas de collision, en choisir
un autre et le signaler. Numéros tapés dans la tranche fictive ARCEP 06 39 98 xx xx.
Hypothèse affichée à la fin : les nouveaux avis sont des 5 étoiles (le film le montre), donc la note finale vaut
round((note × N + 5 × ajout) / M, 1).

| | onglerie | institut | coiffure | barbier | garage |
|---|---|---|---|---|---|
| Établissement | Ongles Garance | Institut Soline | Capucine Coiffure | Barbier Hélix | Garage Ferrand |
| Accroche | 5,0 étoiles. 13 avis. | 5,0 étoiles. 20 avis. | 4,8 étoiles. 44 avis. | 4,8 étoiles. 27 avis. | 4,8 étoiles. 30 avis. |
| Concurrent (fictif) | La voisine : 4,8 et 212 avis. (Nail Studio Lys) | La voisine : 4,7 et 186 avis. (Spa Azurine) | Le salon d'en face : 4,6 et 318 avis. (Salon Opaline) | Le voisin : 4,7 et 241 avis. (Le Comptoir du Barbier) | Le garage d'à côté : 4,5 et 264 avis. (Garage de la Garrigue) |
| Phrase 3 | Vos clientes sont ravies. Elles oublient de le dire. | idem (clientes) | idem (clientes) | Vos clients sont ravis. Ils oublient de le dire. | idem (clients) |
| Phrase 4 | À l'encaissement, son numéro. | À l'encaissement, son numéro. | À l'encaissement, son numéro. | À l'encaissement, son numéro. | À la remise des clés, son numéro. |
| Phrase 5 | Deux heures plus tard, vernis sec : | Deux heures plus tard, encore toute détendue : | Deux heures plus tard, toujours impeccable : | Deux heures plus tard, la barbe encore nette : | Deux heures plus tard, de retour chez lui : |
| Client(e) | Inès | Mélanie | Sarah | Yanis | Karim |
| SMS (exact) | Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance : https://vokio.fr/a/k7Qm2 | Bonjour Mélanie, merci pour votre visite. Votre avis compte beaucoup pour Institut Soline : https://vokio.fr/a/r4Vt8 | Bonjour Sarah, merci pour votre visite. Votre avis compte beaucoup pour Capucine Coiffure : https://vokio.fr/a/p2Hx6 | Bonjour Yanis, merci pour votre visite. Votre avis compte beaucoup pour Barbier Hélix : https://vokio.fr/a/m9Kc3 | Bonjour Karim, merci pour votre confiance. Votre avis compte beaucoup pour Garage Ferrand : https://vokio.fr/a/t5Wd7 |
| Compteur | 13 → 41, note 5,0 | 20 → 48, note 5,0 | 44 → 79, note 4,8 → 4,9 | 27 → 58, note 4,8 → 4,9 | 30 → 52, note 4,8 → 4,9 |

Le garage est un métier « d'intervention » dans l'app : SMS « merci pour votre confiance » (c'est le vrai texte de
lib/avis.ts pour ce métier). Heure du SMS = heure de saisie + 2 h, avant 20:00 (sinon c'est le lendemain 10:00, ce qu'on
évite ici). Le texte « C’est noté : le SMS partira aujourd’hui à HH:MM. » correspond.

## 3. Ce que chaque métier montre (détails vrais, reconnaissables, sans geste professionnel ni personnage)
- **Institut** : cabine dans la pénombre, table de soin avec serviette pliée, flacon pompe, bougie ou lampe tamisée,
  rideau ou porte de cabine. Sortie : la serviette repliée, la bougie qu'on souffle, la porte.
- **Coiffure** : poste de coiffage (miroir, fauteuil à pompe), sèche-cheveux qui se tait, **le miroir à main** (le geste
  de montrer la nuque : on peut montrer le miroir posé, jamais une main), cape pliée. Sortie : le fauteuil qui pivote vide.
- **Barbier** : fauteuil de barbier, poteau tournant de l'enseigne (vraie source de lumière qui bouge en style nuit),
  serviette chaude, tondeuse qui s'arrête (son), rasoir pliant posé. Sortie : la serviette, la porte.
- **Garage** : atelier, pont élévateur vide qui redescend, établi, clés avec étiquette cartonnée posées sur le comptoir,
  bon de réparation sur planchette, rideau métallique. Son : moteur qui démarre et s'éloigne. Sortie : les clés qui
  partent du comptoir, la voiture qui sort (seulement si elle est crédible ; sinon le son suffit).
- **Onglerie** : comme la version validée de ton style.
Règle : un objet qui n'est pas crédible dans ton style est retiré, pas gardé approximatif. Vérifie chaque objet hors
contexte (grand, seul) avant de le garder.

## 4. Organisation
- Factorise : une fiche par métier (`metiers/<metier>.json` ou équivalent) + une composition commune, pour que le
  métier suivant coûte peu. Garde la version onglerie précédente intacte (copie `archives/onglerie-v2/` du MP4).
- Sorties : `/root/vokio-uploads/videos/style-metiers/<style>/<metier>.mp4` + `<metier>-planche.png`.
- Rendus un par un (flock), `free -m` avant chaque rendu.
- Auto-audit complet par film (grille du BRIEF.md + mesure des durées lisibles réelles), CONTROLE.md par métier.
- Commit local par métier, pas de push, rien sur le Drive, rien en production.
