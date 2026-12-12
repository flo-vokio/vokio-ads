# Capucine Coiffure (coiffure) · auto-audit · série « C · Le quartier » (12/12/2026)

Film : `/root/vokio-uploads/videos/style-metiers/quartier/coiffure.mp4` (758 images, 25,27 s, 1080×1920, 30 i/s) ; planche `/root/vokio-uploads/videos/style-metiers/quartier/coiffure-planche.png`.
Minutage calculé avant rendu : `metiers/minutage-coiffure.md`. Preuves : `images/coiffure/` (zones.png, transitions-1..3.png,
chaque transition image par image à ±3 images).

## Durées lisibles MESURÉES sur le MP4 (`outils/controle.py`, image par image)

| Moment | Mesuré | Règle (BRIEF-METIERS) | Respectée |
|---|---|---|---|
| « 4,8 étoiles. / 44 avis. » | 1,60 s immobile | ≥ 1,60 s | oui |
| « Le salon d’en face : / 4,6 et 318 avis. » | 2,40 s immobile | ≥ 2,40 s | oui |
| « Devinez qui / on choisit. » | 1,60 s immobile | ≥ 1,60 s | oui |
| « Vos clientes / sont ravies. » | 1,60 s immobile | ≥ 1,60 s | oui |
| « Elles oublient / de le dire. » | 1,87 s immobile | ≥ 1,85 s | oui |
| « À l’encaissement, / son numéro. » | 3,10 s immobile | ≥ 1,60 s | oui |
| « Deux heures plus tard, / toujours impeccable : » | 6,40 s immobile | ≥ 2,10 s | oui |
| chiffre final « 79 avis. » (immobile) | 1,60 s immobile | ≥ 1,60 s | oui |
| « C’est noté » | 1,20 s | 1,2 s | oui |
| SMS : toucher après l'arrivée de la bulle | 2,30 s (bulle 14,03 s, toucher 16,33 s) | 2,2 à 2,5 s | oui |
| Étoiles pleines tenues avant la sortie | 0,67 s | 0,6 s | oui |
| Scène iPhone entière | 5,21 s | 5 à 6 s | oui |
| « en 2 mois. » (avec le chiffre final) | 1,60 s | ≥ 1,6 s | oui |
| Fin : prix + adresse | 2,57 s | ≥ 2,5 s | oui |
| Durée totale | 25,27 s | 24 à 27 s | oui |

## Mesures techniques

- `flashs.py` : coiffure.mp4 758 images, flashs : aucun
- Sonie du MP4 : I:         -13.8 LUFS · Peak:       -1.4 dBFS (visé -14 LUFS, crête ≤ -1 dBTP)
- Émergence des bruitages (crête contre niveau efficace de la musique, `outils/emergence.py`) :

```
clic     n= 1  émergence min  +5.0 dB  moyenne  +5.0 dB
compte   n=35  émergence min  +2.9 dB  moyenne  +5.4 dB
coup     n= 1  émergence min  +9.4 dB  moyenne  +9.4 dB
encre    n= 4  émergence min  +4.0 dB  moyenne  +6.0 dB
entree   n= 9  émergence min  +6.8 dB  moyenne  +8.0 dB
logo     n= 1  émergence min  +6.4 dB  moyenne  +6.4 dB
montee   n= 1  émergence min  +3.0 dB  moyenne  +3.0 dB
notif    n= 1  émergence min  +4.0 dB  moyenne  +4.0 dB
papier   n= 4  émergence min  +2.5 dB  moyenne  +3.4 dB
porte    n= 3  émergence min  +1.4 dB  moyenne  +4.2 dB
souffle  n= 2  émergence min  +4.0 dB  moyenne  +7.8 dB
tic      n= 8  émergence min  +4.6 dB  moyenne  +5.2 dB
touche   n=19  émergence min  +3.3 dB  moyenne  +5.8 dB
toucher  n= 2  émergence min  +3.0 dB  moyenne  +3.0 dB
verre    n= 1  émergence min  +7.8 dB  moyenne  +7.8 dB
```

## Grille « ça fait IA ? »

1. **Objet à la forme fausse ?** Non. Aucun objet de métier dessiné (ils ne seraient pas crédibles vus de dessus dans ce style : retirés, pas approximés) ; le métier passe par les noms, les textes, le lieu (centre ancien serré, Rue du Mail, le salon d'en face de l'autre côté de la rue) et le son (clochette de porte). iPhone, Messages, toucher et page d'avis = gabarit des films Réputation (inchangé) ; horloge = géométrie de l'horloge de Carte sur table, angles exacts 10:42 → 12:42.
2. **Symétrie, dégradés, néon, particules ?** Non. Plan dessiné par règles simples (rues hiérarchisées, carrefours en T, îlots plus petits du centre ancien, une place), trame FIXE à l'écran ; deux encres en aplats et trames ; les seuls dégradés sont ceux des vraies interfaces. Les passants vont quelque part.
3. **Plus de trois éléments ? Étiquettes inutiles ? Texte en double ?** Au plus trois : titre + plan ; titre + carte de saisie + plan ; titre + horloge + plan ; titre + iPhone + plan (le plan reste en bande sous la saisie, l'horloge et le SMS : le style tient tout le film). Étiquettes : les deux noms et le nom de la rue (Geist Mono, seul usage de l'écran) ; aucun chiffre répété dans une étiquette.
4. **Typographie ?** Espace insécable U+00A0 avant « : » (+ 0,07 em), apostrophes typographiques (« Le salon d’en face »), virgule décimale, « 19,99 € » insécable, aucun tiret « — ». SMS mot pour mot de BRIEF-METIERS.md (insécable avant « : »).
5. **Texte coupé, orphelin, débordement, chevauchement, fragment aux transitions ?** Aucun : les 21 transitions vues image par image (images/coiffure/transitions-1..3.png, ±3 images) ; titres en bascule nette, jamais deux titres superposés ; la carte de saisie s'ouvre d'un coup (champ du numéro seul, puis prénom, puis bouton, puis confirmation : « Julie » n'apparaît jamais) ; le nom de la rue est coupé net au départ de la caméra large et revient une fois la caméra revenue (jamais rogné). 
6. **Mouvement mécanique, objet qui flotte, image vide ?** Caméra en ressorts (posée en 0,6 s environ), passants et client en sine.inOut sur les trottoirs, compteur power2.inOut, vol du point 0,3 s. `flashs.py` : aucun. Aucune image tenue immobile plus de 1,5 s sans changement (la plus longue : le titre de la saisie, pendant laquelle chiffres et lettres changent toutes les 0,05 à 0,07 s).
7. **Cohérence ?** 4,8 et 44 avis → 79 en 2 mois ; note affichée 4,8 → 4,9 pendant le compteur ((4,8 × 44 + 5 × 35) / 79 = 4,89) ; salon d'en face 4,6 et 318 ; saisie 10:42 → SMS 12:42 ; SMS exact (Sarah, Capucine Coiffure, p2Hx6) ; aires ∝ avis.
8. **Son ?** Musique existante (lit-1), décalée pour que sa « résolution » tombe sur l'appui des étoiles et l'accord final sur la dernière image. Un son par geste : épingle (encre), caméras (papier), concurrent (coup + encre), chaque entrée de passant, sorties (clochette de porte), touches, clic, horloge (encre + 8 tics), iPhone (verre), notification, toucher du lien, appui sur l'étoile + montée, compteur (un tic par avis), envol et pose du point, scintillement du mot. Émergences mesurées ci-dessus. Non écouté : à vérifier au casque.

## Ce qui reste faible

Le disque du salon d'en face (318 avis) reste visible et énorme sous la saisie et l'horloge : honnête, mais il pèse. Aucun objet de coiffure (miroir, fauteuil) : retirés, pas crédibles vus de dessus.

**Note : 7 / 10.**
