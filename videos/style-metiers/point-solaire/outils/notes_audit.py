"""Notes de l'audit visuel, film par film (lues par outils/controle_md.py). Écrites APRÈS avoir regardé les images :
planche, zones (une image toutes les 0,5 s), bandes de transitions image par image."""

COMMUN = """1. **Objets faux ?** {objets} L'iPhone, Messages et la page d'avis sont le gabarit des films Réputation, inchangé.
   Aucun personnage, aucune main : le point fait le doigt (lien, 5e étoile).
2. **Symétrie, dégradés, lueurs, particules ?** Aucun. Une seule couleur vive, le solaire, pour le point.
3. **Plus de trois éléments ? redites ?** Phrase + dessin + point dans chaque plan ; « Devinez qui on choisit. » arrive
   en 3e ligne (jamais deux titres l'un sur l'autre : la phrase suivante n'entre qu'une fois la précédente sortie,
   vérifié image par image, `transition-*.png`).
4. **Typographie.** Apostrophes courbes, espace fine avant « : », « {note} », « 19,99 € », aucun tiret « — ».
5. **Coupures, orphelins, débordements ?** Aucun mot seul en fin de bloc ; textes ≥ 36 px ; tout dans la zone sûre
   sauf le bas de l'iPhone et la mention (comme les films Réputation) ; zones-1/2.
6. **Mouvement mécanique, image vide, fragment ?** Balistique du point (gravité constante, durées déduites), aucun
   masque qui coupe une lettre (entrées en fondu d'un bloc), dessins effacés en fondu d'un bloc avant le plan suivant,
   aucune image flash (`flashs.py`). {mouvement}
7. **Cohérence.** {coherence}
8. **Son.** Un son par geste : impacts du point (hauteur et niveau selon l'appui), plume du trait, {sons} touches (une
   par chiffre, une par lettre du prénom), clic, tics d'horloge, notification, toucher du lien, toucher de l'étoile + une
   note, tics du compteur, signature la · sol · ré au contact du ı ; musique lit-1 d'un seul tenant, grand accord sur
   l'arrivée du point au compteur ; son jusqu'à la dernière image. Sonie et crête mesurées ci-dessus."""

NOTES = {
    "onglerie": dict(
        grille=COMMUN.format(
            objets="Tabouret à roulettes, table de manucure, lampe de séchage (ouverture basse, repose-main, minuteur « 60 »), flacon de vernis : vus seuls, en grand, chacun se reconnaît.",
            note="5,0", mouvement="Le tabouret recule de 70 px avec un balancement amorti (la cliente se lève).",
            coherence="5,0 / 13 avis ; voisine 4,8 / 212 ; saisie 10:42, « C’est noté … 12:42 », horloge 10:42 → 12:42, iPhone 12:42 ; SMS exact ; 13 → 41 « en 2 mois. », note 5,0.",
            sons="roulettes du tabouret, clochette (ouverture et fermeture), battant,"),
        faible="Le tabouret reste petit, au bord gauche : son recul se lit surtout au son des roulettes. Le point passe deux images devant le texte de la bulle quand il saute sur le lien.",
        note=8),
    "institut": dict(
        grille=COMMUN.format(
            objets="Bout de la table de soin (matelas, têtière, serviette pliée), desserte à roulettes, pile de serviettes, flacon pompe, bougie : la têtière et la bougie font l'institut ; la table de soin, coupée par le bord de l'image, se lit grâce à sa têtière.",
            note="5,0", mouvement="La flamme se couche et s'éteint, un filet de fumée monte puis se dissipe (le soin est fini).",
            coherence="5,0 / 20 avis ; voisine 4,7 / 186 ; saisie 10:42 → SMS 12:42 ; SMS exact (Mélanie, Institut Soline) ; 20 → 48 « en 2 mois. », note 5,0.",
            sons="bougie soufflée, clochette, battant,"),
        faible="La bougie est petite (56 px) : le geste « soufflée » se voit mais demande de l'attention ; la « pénombre » du brief n'est pas rendue (le style reste en ivoire, choix de marque).",
        note=7),
    "coiffure": dict(
        grille=COMMUN.format(
            objets="Fauteuil de coiffure à pompe (dossier, assise, accoudoir, vérin, pédale, socle), console murale, grand miroir à reflets, cape pliée, miroir à main posé contre la glace. Le sèche-cheveux n'est pas dessiné (pas assez juste en ligne claire de profil) : on l'entend souffler puis se taire.",
            note="4,8", mouvement="Le fauteuil vide pivote d'un demi-tour (vu de profil, il s'inverse en 0,6 s).",
            coherence="4,8 / 44 avis ; salon d’en face 4,6 / 318 ; saisie 10:42 → SMS 12:42 ; SMS exact (Sarah, Capucine Coiffure) ; 44 → 79, note 4,8 → 4,9 (nouveaux avis à 5 étoiles, calcul vérifié).",
            sons="sèche-cheveux qui souffle puis se tait, fauteuil qui pivote, clochette, battant,"),
        faible="Le demi-tour du fauteuil passe par une image presque vide (le fauteuil vu « de face » n'est qu'un trait) : c'est juste en 2D mais un peu abstrait.",
        note=8),
    "barbier": dict(
        grille=COMMUN.format(
            objets="Fauteuil de barbier (appui-tête, accoudoir, repose-pieds, pied), console, serviette pliée, rasoir pliant fermé, poteau d'enseigne dont les rayures montent sans fin.",
            note="4,8", mouvement="Le fauteuil vide pivote d'un demi-tour ; le poteau tourne en continu.",
            coherence="4,8 / 27 avis ; voisin 4,7 / 241 ; saisie 10:42 → SMS 12:42 ; SMS exact (Yanis, Barbier Hélix) ; 27 → 58, note 4,8 → 4,9.",
            sons="tondeuse qui ronronne puis s'arrête, fauteuil qui pivote, clochette, battant,"),
        faible="Le rasoir pliant fermé est petit : sans le poteau et le fauteuil, on pourrait le prendre pour un peigne ou une savonnette.",
        note=8),
    "garage": dict(
        grille=COMMUN.format(
            objets="Comptoir d'accueil, planchette à pince (bon de réparation), trousseau avec étiquette cartonnée, pile de pneus. Pas de pont élévateur ni de voiture dessinés (pas crédibles à cette échelle) : la voiture qui démarre et s'éloigne s'entend.",
            note="4,8", mouvement="On prend les clés : elles quittent le comptoir vers le haut et disparaissent.",
            coherence="4,8 / 30 avis ; garage d’à côté 4,5 / 264 ; « À la remise des clés, son numéro. » ; saisie 10:42 → SMS 12:42 ; SMS exact, « merci pour votre confiance » (métier d'intervention) ; 30 → 52, note 4,8 → 4,9.",
            sons="trousseau qu'on prend, porte sans clochette (accueil de garage), battant, moteur qui démarre et s'éloigne,"),
        faible="L'atelier lui-même n'est pas montré (on est à l'accueil) : le métier se lit aux clés, au bon et aux pneus, moins fortement que les autres décors.",
        note=7),
}
