#!/usr/bin/env python3
"""Constats visuels de l'auto-audit (grille « ça fait IA ? »), notés après avoir regardé les planches de chaque film
(images/<métier>/transitions-*.png, zones.png, planche). Écrit metiers/<métier>.constats.json, lu par outils/rapport.py.

    python3 outils/constats.py
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
COMMUN = [
    ("Objet à la forme fausse ?", "Non. Aucun objet de métier dessiné (ils ne seraient pas crédibles vus de dessus dans ce style : retirés, pas "
     "approximés) ; le métier passe par les noms, les textes, le lieu ({lieu}) et le son ({son}). iPhone, Messages, toucher et page d'avis = "
     "gabarit des films Réputation (inchangé) ; horloge = géométrie de l'horloge de Carte sur table, angles exacts 10:42 → 12:42."),
    ("Symétrie, dégradés, néon, particules ?", "Non. Plan dessiné par règles simples (rues hiérarchisées, carrefours en T, {details}), "
     "trame FIXE à l'écran ; deux encres en aplats et trames ; les seuls dégradés sont ceux des vraies interfaces. Les passants vont quelque part."),
    ("Plus de trois éléments ? Étiquettes inutiles ? Texte en double ?", "Au plus trois : titre + plan ; titre + carte de saisie + plan ; titre "
     "+ horloge + plan ; titre + iPhone + plan (le plan reste en bande sous la saisie, l'horloge et le SMS : le style tient tout le film). "
     "Étiquettes : les deux noms et le nom de la rue (Geist Mono, seul usage de l'écran) ; aucun chiffre répété dans une étiquette."),
    ("Typographie ?", "Espace insécable U+00A0 avant « : » (+ 0,07 em), apostrophes typographiques (« {apos} »), virgule décimale, "
     "« 19,99 € » insécable, aucun tiret « — ». SMS mot pour mot de BRIEF-METIERS.md (insécable avant « : »)."),
    ("Texte coupé, orphelin, débordement, chevauchement, fragment aux transitions ?", "Aucun : les 21 transitions vues image par image "
     "(images/{m}/transitions-1..3.png, ±3 images) ; titres en bascule nette, jamais deux titres superposés ; la carte de saisie s'ouvre d'un "
     "coup (champ du numéro seul, puis prénom, puis bouton, puis confirmation : « Julie » n'apparaît jamais) ; le nom de la rue est coupé net "
     "au départ de la caméra large et revient une fois la caméra revenue (jamais rogné). {transitions}"),
    ("Mouvement mécanique, objet qui flotte, image vide ?", "Caméra en ressorts (posée en 0,6 s environ), passants et client en sine.inOut "
     "sur les trottoirs, compteur power2.inOut, vol du point 0,3 s. `flashs.py` : aucun. Aucune image tenue immobile plus de 1,5 s sans "
     "changement (la plus longue : le titre de la saisie, pendant laquelle chiffres et lettres changent toutes les 0,05 à 0,07 s)."),
    ("Cohérence ?", "{coherence}"),
    ("Son ?", "Musique existante (lit-1), décalée pour que sa « résolution » tombe sur l'appui des étoiles et l'accord final sur la dernière "
     "image. Un son par geste : épingle (encre), caméras (papier), concurrent (coup + encre), chaque entrée de passant, sorties ({son}), "
     "touches, clic, horloge (encre + 8 tics), iPhone (verre), notification, toucher du lien, appui sur l'étoile + montée, compteur (un tic "
     "par avis), envol et pose du point, scintillement du mot. Émergences mesurées ci-dessus. Non écouté : à vérifier au casque."),
]
FILMS = {
    "onglerie": dict(lieu="quartier résidentiel, Rue Neuve, une place", son="clochette de porte", details="une rue principale nommée, une place, cours intérieures",
                     apos="À l’encaissement", transitions="", note=7.5,
                     coherence="5,0 et 13 avis → 41 en 2 mois (note 5,0 : les nouveaux avis sont des 5 étoiles, (5,0 × 13 + 5 × 28) / 41 = 5,0) ; "
                     "voisine 4,8 et 212 ; saisie 10:42, « aujourd’hui à 12:42 », horloge 10:42 → 12:42, iPhone 12:42 ; SMS exact ; aires ∝ avis.",
                     faible="Le métier ne se voit que par les noms et les textes (aucun objet d'onglerie dans le plan, choix du style). Le doigt qui approche "
                     "du lien est une ombre douce, discrète en petit format. Son non écouté."),
    "institut": dict(lieu="quartier résidentiel, Rue des Ormes, l'institut côté sud", son="clochette de porte", details="une rue principale nommée, une place, cours intérieures",
                     apos="À l’encaissement", transitions="", note=7,
                     coherence="5,0 et 20 avis → 48 en 2 mois (note (5,0 × 20 + 5 × 28) / 48 = 5,0) ; voisine 4,7 et 186 ; saisie 10:42, « aujourd’hui à 12:42 », "
                     "horloge, iPhone 12:42 ; SMS exact (Mélanie, Institut Soline, r4Vt8) ; aires ∝ avis.",
                     faible="Rien ne dit « institut » à l'image en dehors des noms et du texte (« encore toute détendue ») : la cabine, la bougie, la serviette "
                     "ne sont pas crédibles en plan vu de dessus, elles sont retirées. Même plan que l'onglerie (autre rue, autre côté) : un spectateur des deux "
                     "films reconnaîtra le quartier."),
    "coiffure": dict(lieu="centre ancien serré, Rue du Mail, le salon d'en face de l'autre côté de la rue", son="clochette de porte",
                     details="îlots plus petits du centre ancien, une place", apos="Le salon d’en face", transitions="", note=7,
                     coherence="4,8 et 44 avis → 79 en 2 mois ; note affichée 4,8 → 4,9 pendant le compteur ((4,8 × 44 + 5 × 35) / 79 = 4,89) ; "
                     "salon d'en face 4,6 et 318 ; saisie 10:42 → SMS 12:42 ; SMS exact (Sarah, Capucine Coiffure, p2Hx6) ; aires ∝ avis.",
                     faible="Le disque du salon d'en face (318 avis) reste visible et énorme sous la saisie et l'horloge : honnête, mais il pèse. Aucun objet "
                     "de coiffure (miroir, fauteuil) : retirés, pas crédibles vus de dessus."),
    "barbier": dict(lieu="centre ancien serré, Rue du Portail, le voisin du même côté", son="clochette de porte", details="îlots plus petits du centre ancien, une place",
                    apos="À l’encaissement", transitions="", note=7,
                    coherence="4,8 et 27 avis → 58 en 2 mois ; note 4,8 → 4,9 ((4,8 × 27 + 5 × 31) / 58 = 4,91) ; voisin 4,7 et 241 ; « Vos clients sont ravis. "
                    "Ils oublient de le dire. » ; SMS exact (Yanis, Barbier Hélix, m9Kc3) ; aires ∝ avis.",
                    faible="Même plan de centre ancien que la coiffure. Le poteau tournant, la serviette chaude, la tondeuse : retirés (pas crédibles en plan ; "
                    "une tondeuse sans image serait un son orphelin). Le nom « Le Comptoir du Barbier » est long sous son disque."),
    "garage": dict(lieu="zone d'activité : avenue large, rond-point, parcelles clôturées, hangars, parkings ; voitures au lieu de passants",
                   son="moteur synthétisé qui démarre et s'éloigne", details="parcelles, hangars en retrait, places de parking, un rond-point",
                   apos="Le garage d’à côté", transitions="Les voitures roulent sur l'avenue et passent par moments sur les lettres de « AV. DES ARTISANS » (comme sur un vrai plan ; ce n'est pas un titre).", note=6.5,
                   coherence="4,8 et 30 avis → 52 en 2 mois ; note 4,8 → 4,9 ((4,8 × 30 + 5 × 22) / 52 = 4,88) ; garage d'à côté 4,5 et 264 ; « À la remise des clés, "
                   "son numéro. » ; SMS exact avec « merci pour votre confiance » (métier d'intervention) ; Karim repart en voiture ; aires ∝ avis.",
                   faible="Le moteur est une synthèse (aucune prise de moteur en cache, aucun appel payant) : à écouter, il peut sonner faux. Les voitures "
                   "sont des rectangles arrondis vus de dessus, lisibles mais abstraits. La zone d'activité est plus vide (c'est vrai d'une zone, mais "
                   "moins riche à l'œil)."),
}
for m, f in FILMS.items():
    g = [(q, r.format(m=m, **f)) for q, r in COMMUN]
    (ICI / "metiers" / f"{m}.constats.json").write_text(json.dumps(dict(grille=g, faible=f["faible"], note=f["note"]), ensure_ascii=False, indent=1))
print("ok")
