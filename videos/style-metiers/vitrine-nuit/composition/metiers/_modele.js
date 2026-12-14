/* Modèle d'un métier en module pour « Vitrine de nuit » (BRIEF-METIERS-2, 14/12/2026).
   Copié par outils/fabriquer.py dans films/<métier>/metier.js, chargé AVANT le script principal de la composition.

   Le module ne fait que DÉCLARER des fonctions ; elles sont appelées par la composition à chaque image, avec ses
   outils exposés par window.VN (proxy : V.ctx est toujours le contexte courant ; lire V.xxx au moment du dessin).

   Repères du monde (unités = px à Z 1000, caméra FOC 1000, cadre 1080 × 1920) :
   - façade de notre boutique : plan Z 1000 ; vitrine x 70-760, porte x 790-1010, haut 840, bas 1540 ; verre sablé
     de y 1080 à 1540 ; enseigne y 690-802 ; trottoir/sol y 1540-1560 ;
   - intérieur : de Z 1000 à 1860 ; mur du fond plan Z 1860 (V.plan(1860, …) est déjà ouvert quand mur() est appelé),
     plafond y 700 (V.PLAF), sol y 1540 (V.SOLB) ; comptoir commun au fond à droite (x 830-1030, Z 1500) ;
     la caméra dedans regarde l'axe x 540, y ≈ 1290, depuis z ≈ 1080 : ce qui compte se joue entre x 100 et 980,
     Z 1300-1700, y 900-1540 ; objets au premier plan vers Z 1450-1560 ;
   - la voisine : plan Z 1700 pour son fond (voisin(t) est appelé DANS V.plan(1700, …)), sa vitrine x 1230-2010 ;
   - V.plan(Z, fn) : dessine fn() dans le plan parallèle à la façade à la profondeur Z (coordonnées du monde) ;
     V.poly([[x,y,z],…], couleur) : polygone 3D (sols, dessus de table) ; V.rr(x,y,w,h,r) : chemin arrondi ;
     V.halo(x,y,r,[R,G,B],a,dur,sy) : lumière additive (UNIQUEMENT là où il y a une vraie source) ;
     V.css(V.eclaire("#hex", k)) : couleur éclairée (k 0 = noir, 1 = pleine lumière) ; V.cl, V.inv, V.lisse,
     V.marche(t, début, durée) (interrupteur adouci), V.seg(t,a,b,V.sine), V.h(i, graine) (hasard FIXE, jamais Math.random).
   - Lm (lumières, calculées par la composition à l'instant t) : Lm.p1, Lm.p2 (suspensions), Lm.ouvert (boutique
     ouverte), Lm.ens (enseigne), Lm.vie (0 → 1 à interieur.vie : LA vie du métier pendant « Vos clients sont ravis »),
     plus ce que renvoie lumieres() ci-dessous.
   - V.MZ = minutage (V.MZ.interieur.vie, V.MZ.retour.evt : l'événement du métier vu de la rue…), V.FI = fiche.
   Règles : rien de dessiné ne représente une personne, un visage ou une main ; chaque lumière a une source dessinée ;
   fonctions PURES du temps (aucun état d'une image à l'autre) ; objets reconnaissables, vrais, en matière (bois,
   métal, verre, carrelage) ; trois éléments forts au plus dans le cadre ; tout l'essentiel dans x 100-980.
*/
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });   // window.VN n'existe qu'une fois la composition lancée
  window.VN_METIERS = window.VN_METIERS || {};
  window.VN_METIERS["modele"] = {
    murCouleur: "#2A2622",                  // couleur du mur du fond
    enseigne: { fond: "#141820", capitales: false },   // bandeau ; capitales espacées (Geist) ou italique (Instrument Serif)
    store: "#3A3A44",                       // toile du store banne replié
    affiche: ["TARIFS", 6],                 // affichage réglementaire contre la vitre : titre, nombre de lignes
    horaires: ["MAR – SAM", "9 h – 19 h"],  // vinyle sur la porte
    voisinFond: "#3A342E",                  // fond de la boutique voisine
    lumieres(t, c) { return {}; },          // lumières propres (c.m minutage, c.a allumage du résultat, c.ouvert, c.evt)
    sources(Lm) { return []; },             // taches sur le verre sablé : [X, Y, Z, [R,G,B], rayon, intensité]
    mur(t, Lm) { },                         // mur du fond (déjà dans V.plan(1860))
    objets(t, Lm) { },                      // les objets du métier (ouvrir ses propres V.plan(Z, …))
    // plafond(t, Lm) { },                  // facultatif : remplace les deux suspensions (néons, réglettes…)
    // facade(t, Lm) { },                   // facultatif : détails de façade propres au métier (plan Z 1000 déjà ouvert)
    // voisin(t) { },                       // facultatif : fond du voisin (plan Z 1700 déjà ouvert)
    // voisinAvant(t) { },                  // facultatif : objets du voisin près de sa vitre (ouvrir V.plan)
    // rue(t, Lm) { },                      // facultatif : devant la façade (Z < 1000), ex. voiture garée
  };
})();
