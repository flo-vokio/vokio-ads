#!/usr/bin/env python3
"""Constats visuels de l'auto-audit (grille « ça fait IA ? »), notés après avoir regardé les planches de chaque film
(images/<métier>/transitions-*.png, zones.png, planche). Écrit metiers/<métier>.constats.json, lu par outils/rapport.py.

    python3 outils/constats.py
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
COMMUN = [
    ("Objet à la forme fausse ?", "Non. Le métier est signé par un pictogramme dessiné en encre noire dans les deux épingles ({picto}), "
     "lisible à 34-72 px (gros plan vérifié), par un son de métier dès l'accroche ({son_acc}) et par un bruitage de sortie propre "
     "({son_sortie}). Aucun objet en perspective, aucune main. iPhone, Messages, toucher et page d'avis = gabarit des films "
     "Réputation (inchangé) ; horloge = géométrie de Carte sur table, angles exacts 10:42 → 12:42."),
    ("Symétrie, dégradés, néon, particules ?", "Non. Un plan propre au métier ({lieu}) ; fonds de parcelles tirés au hasard (graine "
     "fixe) dans chaque îlot, trame FIXE à l'écran ; deux encres en aplats et trames ; les seuls dégradés sont ceux des vraies interfaces."),
    ("Plus de trois éléments ? Étiquettes inutiles ? Texte en double ?", "Au plus trois : titre + plan ; titre + carte de saisie + plan ; "
     "titre + horloge + plan ; titre + iPhone + plan. Le concurrent est toujours ENTIER dans l'image ou tout à fait hors champ (cadrage "
     "choisi par règle, `cadrer()`), et sous l'iPhone il est hors champ ou caché entier derrière lui. Étiquettes : deux noms, toujours "
     "dans x 100-940, et le nom de la rue (seul usage du mono à l'écran)."),
    ("Typographie ?", "Espace insécable U+00A0 avant « : », apostrophes typographiques (« {apos} »), virgule décimale, « 19,99 € » "
     "insécable, aucun tiret « — ». SMS mot pour mot de BRIEF-METIERS.md."),
    ("Texte coupé, orphelin, débordement, chevauchement, fragment aux transitions ?", "Aucun sur les 21 transitions vues image par "
     "image (images/{m}/transitions-1..3.png, ±3 images) ; titres en bascule nette quand la caméra est posée ; la carte de saisie arrive "
     "opaque avec le premier chiffre (plus d'image semi-transparente ni d'indication « 06 12 34 56 78 »), puis s'ouvre d'un coup à chaque "
     "étape ; l'iPhone sort entièrement avant la coupe ; noms jamais rognés. {transitions}"),
    ("Mouvement mécanique, objet qui flotte, image figée ?", "Caméra en ressort posé en 0,6 s, AVANT le changement de titre ; passants "
     "et client en sine.inOut ; compteur power2.inOut ; vol de l'épingle 0,45 s en arc ; fin vivante (le bloc remonte doucement, prix "
     "puis adresse). Images figées mesurées ci-dessus."),
    ("Cohérence ?", "{coherence}"),
    ("Son ?", "Musique existante (lit-1), fondu sur les 0,3 dernières secondes seulement (mesure du son de la dernière demi-seconde "
     "ci-dessus). Son du métier dès l'accroche ({son_acc}) ; sorties ({son_sortie}) ; un son par geste (épingles, caméras, passants, "
     "touches, clic, horloge, iPhone, notification, toucher, étoile, compteur, envol et pose du point, mot). Émergences mesurées. "
     "Non écouté : à vérifier au casque, surtout les synthèses ({synth})."),
]
FILMS = {
    "onglerie": dict(picto="flacon de vernis", son_acc="minuteur de lampe UV : trois bips", son_sortie="clochette de porte aiguë",
                     lieu="quartier résidentiel, Rue Neuve, place à fontaine", apos="À l’encaissement", transitions="", synth="minuteur, clochette",
                     coherence="5,0 et 13 avis → 41 en 2 mois (note 5,0) ; voisine 4,8 et 212 ; saisie 10:42 → SMS 12:42 ; SMS exact ; aires ∝ avis.",
                     faible="Le flacon de vernis est petit dans l'épingle d'Ongles Garance en plan large (34 px). Son non écouté.", note=7.5),
    "institut": dict(picto="fleur de lotus", son_acc="bol chantant", son_sortie="carillon de porte doux",
                     lieu="quartier à jardin public : bosquets, bassin ovale, allée, Rue des Ormes", apos="À l’encaissement", transitions="",
                     synth="bol chantant, carillon",
                     coherence="5,0 et 20 avis → 48 en 2 mois (5,0) ; voisine 4,7 et 186 ; saisie 10:42 → SMS 12:42 ; SMS exact (Mélanie, r4Vt8) ; aires ∝ avis.",
                     faible="Le lotus, petit, peut se lire comme une flamme ; le bol chantant est une synthèse. Son non écouté.", note=7),
    "coiffure": dict(picto="ciseaux", son_acc="sèche-cheveux qui se tait (prise en cache lue à l'envers)", son_sortie="deux coups de ciseaux (prise en cache)",
                     lieu="centre à halle de marché, Rue du Mail", apos="Le salon d’en face", transitions="", synth="aucune pour la coiffure",
                     coherence="4,8 et 44 avis → 79 en 2 mois, note 4,8 → 4,9 ((4,8 × 44 + 5 × 35) / 79 = 4,89) ; salon d'en face 4,6 et 318 ; SMS exact (Sarah, p2Hx6).",
                     faible="Le salon d'en face, tout proche, reste entier dans l'image sous la saisie (règle « entier ou hors champ » : entier) ; il pèse dans le cadre.", note=7),
    "barbier": dict(picto="poteau de barbier dont les rayures défilent", son_acc="tondeuse qui ronronne puis s'arrête", son_sortie="tondeuse qui s'arrête",
                    lieu="vieux centre à kiosque, rue en biais, Rue du Portail", apos="À l’encaissement", transitions="", synth="tondeuse",
                    coherence="4,8 et 27 avis → 58 en 2 mois, note 4,8 → 4,9 ((4,8 × 27 + 5 × 31) / 58 = 4,91) ; voisin 4,7 et 241 ; « Vos clients sont ravis. » ; SMS exact (Yanis, m9Kc3).",
                    faible="La tondeuse est une synthèse (pas de prise en cache) : à écouter. Le même son sert à l'accroche et aux sorties.", note=7),
    "garage": dict(picto="clé plate", son_acc="moteur au ralenti", son_sortie="moteur qui démarre et s'éloigne",
                   lieu="zone d'activité : avenue, rond-point, parcelles, hangars de tailles différentes, parkings inégaux ; voitures vues de dessus (pare-brise, lunette)",
                   apos="Le garage d’à côté", transitions="Les voitures roulent sur l'avenue et passent parfois sur « AV. DES ARTISANS » (comme sur un vrai plan).",
                   synth="moteur",
                   coherence="4,8 et 30 avis → 52 en 2 mois, note 4,8 → 4,9 ((4,8 × 30 + 5 × 22) / 52 = 4,88) ; garage d'à côté 4,5 et 264 ; « À la remise des clés » ; « merci pour votre confiance » ; SMS exact (Karim, t5Wd7).",
                   faible="Moteur synthétisé (aucune prise en cache, aucun appel payant) : peut sonner faux, à écouter.", note=7.5),
}
for m, f in FILMS.items():
    g = [(q, r.format(m=m, **f)) for q, r in COMMUN]
    (ICI / "metiers" / f"{m}.constats.json").write_text(json.dumps(dict(grille=g, faible=f["faible"], note=f["note"]), ensure_ascii=False, indent=1))
print("ok")
