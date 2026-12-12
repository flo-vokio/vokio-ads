/* « Vitrine de nuit » · minutage UNIQUE (secondes), lu par index.html ET par outils/son.py (qui lit le JSON entre les
   deux marqueurs). Changer un instant ici déplace l'image et le son ensemble.
   v2 après audit (12/12) : chaque phrase tenue ≥ 0,35 s par mot + 0,5 s, SMS lisible ≥ 4,5 s, traversées du dépoli
   raccourcies, aucun mouvement de caméra sans information. */
window.MINUTAGE = /*JSON*/{
 "duree": 30.0,
 "accroche": {"sortie": 1.95},
 "voisine": {"pan": 1.85, "pan_fin": 2.5, "l1": 2.2, "sortie1": 4.85, "l2": 5.25, "sortie2": 6.95},
 "retour": {"pan": 5.05, "pan_fin": 5.85, "pousse": 6.75, "pousse_fin": 8.25, "monte_fin": 7.75, "legende": 7.7,
            "bips": [6.05, 6.2, 6.35], "lampe_off": 6.4, "vitre": 7.73},
 "interieur": {"legende2": 8.3, "sortie": 10.85},
 "comptoir": {"entre": 11.2, "legende": 11.3, "numero": 11.7, "pas": 0.06, "prenom": 12.6, "pas_prenom": 0.08,
              "pleine": 13.0, "presse": 13.15, "grandit": 13.3, "note": 13.55, "legende_sortie": 13.55, "zoom": 13.7,
              "sortie": 15.2},
 "sortie": {"recul": 15.3, "recul_fin": 16.2, "porte": 15.3, "clochette": 15.35, "vitre": 15.65, "loquet": 15.9,
            "legende": 16.05, "plafonnier": 16.45, "enseigne": 16.55},
 "tel": {"flou": 16.6, "tel": 16.7, "bulle": 17.15, "legende_sortie": 18.75, "toucher": 21.7, "page": 22.0,
         "etoile5": 22.4, "cascade": 0.06, "publier": 23.15, "sortie": 23.55, "net": 23.7},
 "resultat": {"allume": 23.6, "legende": 23.85, "compte": 24.15, "compte_fin": 25.05, "de": 13, "a": 41,
              "mois": 25.0, "lampe2": 24.5, "sortie": 26.95},
 "fin": {"pousse": 27.0, "pousse_fin": 27.8, "eclat": 27.25, "mot": 27.85, "ivoire": 28.1, "sous": 28.25,
         "prix": 28.45, "site": 28.65}
}/*FIN*/;
