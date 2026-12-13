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
            objets="Table de soin vue par sa tête, entière (matelas, têtière en fer à cheval, pieds), desserte à roulettes, serviettes pliées, flacon pompe, bougie.",
            note="5,0", mouvement="La flamme se couche et s'éteint, un filet de fumée monte puis se dissipe (le soin est fini).",
            coherence="5,0 / 20 avis ; voisine 4,7 / 186 ; saisie 10:42 → SMS 12:42 ; SMS exact (Mélanie, Institut Soline) ; 20 → 48 « en 2 mois. », note 5,0.",
            sons="bougie soufflée, clochette, battant,"),
        faible="La bougie est petite (40 px) : le geste « soufflée » se voit mais demande de l'attention ; la table vue de bout se lit surtout grâce à la têtière ; la « pénombre » du brief n'est pas rendue (choix de marque : ivoire).",
        note=7.5),
    "coiffure": dict(
        grille=COMMUN.format(
            objets="Fauteuil de coiffure (appui-tête, grand socle rond, vérin à pompe, repose-pieds), console, grand miroir à reflets, miroir à main accroché, sèche-cheveux posé, cape pliée.",
            note="4,8", mouvement="Le fauteuil vide pivote d'un demi-tour (vu de profil, il s'inverse en 0,6 s).",
            coherence="4,8 / 44 avis ; salon d’en face 4,6 / 318 ; saisie 10:42 → SMS 12:42 ; SMS exact (Sarah, Capucine Coiffure) ; 44 → 79, note 4,8 → 4,9 (nouveaux avis à 5 étoiles, calcul vérifié).",
            sons="sèche-cheveux qui souffle puis se tait, fauteuil qui pivote, clochette, battant,"),
        faible="Le demi-tour du fauteuil passe par une image presque vide (aplatissement 2D). Le sèche-cheveux debout sur sa poignée est petit.",
        note=7.5),
    "barbier": dict(
        grille=COMMUN.format(
            objets="Fauteuil de barbier (appui-tête, accoudoir, repose-pieds, pied), console, serviette pliée, tondeuse posée qui vibre puis s'arrête, poteau d'enseigne dont les rayures montent sans fin.",
            note="4,8", mouvement="Le fauteuil vide pivote d'un demi-tour ; le poteau tourne en continu.",
            coherence="4,8 / 27 avis ; voisin 4,7 / 241 ; saisie 10:42 → SMS 12:42 ; SMS exact (Yanis, Barbier Hélix) ; 27 → 58, note 4,8 → 4,9.",
            sons="tondeuse qui ronronne puis s'arrête, fauteuil qui pivote, clochette, battant,"),
        faible="La tondeuse reste un petit objet (150 px) ; c'est sa vibration et son son qui la font lire.",
        note=8),
    "garage": dict(
        grille=COMMUN.format(
            objets="Atelier : établi avec étau, servante à outils, planche à clés, planchette et clé plate au mur, pneus à bande de roulement, pont élévateur vide, porte sectionnelle relevée. La voiture n'est pas dessinée : elle démarre et s'éloigne au son.",
            note="4,8", mouvement="On prend les clés : elles quittent le comptoir vers le haut et disparaissent.",
            coherence="4,8 / 30 avis ; garage d’à côté 4,5 / 264 ; « À la remise des clés, son numéro. » ; saisie 10:42 → SMS 12:42 ; SMS exact, « merci pour votre confiance » (métier d'intervention) ; 30 → 52, note 4,8 → 4,9.",
            sons="trousseau qu'on prend, moteur qui démarre et s'éloigne pendant que le point court vers la porte,"),
        faible="Beaucoup d'objets petits (clés, clé plate) ; le pont élévateur vide se lit grâce à son boîtier et à ses bras, mieux de près que sur téléphone. La porte sectionnelle ouverte n'a pas de geste (pas de porte qui se ferme).",
        note=7),
}


# ── Après l'audit indépendant de la série (13/12, `audit-point-solaire-metiers/RAPPORT.md`) ──
APRES_COMMUN = """| défaut (tous les films) | état | ce qui a été fait |
|---|---|---|
| échange des lignes : ligne qui s'efface en descendant, point qui flotte sur le chiffre du concurrent, bande qui rogne « ★ » | **corrigé** | la ligne de l'établissement reste opaque et passe DEVANT l'autre comme une carte (bord dessiné, ombre légère, 0,5 s) ; le point est posé dessus et descend avec elle ; plus aucun fondu ni bande (`controles/transition-01-echange.png`) |
| temps mort après « C’est noté » (1,37 s figée), phrase « À l’encaissement » tenue 3,4-3,6 s | **corrigé** | saisie resserrée (≈ 0,35 s gagnées) ; pendant « C’est noté », le point quitte la phrase et se pose sur le bord de la carte : plus longue image immobile du film ≤ 1,2 s (mesurée) |
| « La voisine… » seule 1,0 s avant « Devinez » | **corrigé** | seule et lisible 1,6 s avant l'entrée de « Devinez qui on choisit. » |
| signe du départ vu 0,35 s avant la caméra | **corrigé** | la caméra part 0,75 s après le signe ; « Elles oublient de le dire. » arrive avec le signe |
| fin du plan salon molle | **corrigé** | le point roule plus vite vers la porte ; sortie du plan 0,25 s après son arrêt |
| le point cache « détails » sur la page d'avis | **corrigé** | après le toucher du lien, il saute AVANT l'ouverture de la page et attend au-dessus des étoiles, puis touche la 5e |
| l'iPhone ne bouge pas entre la bulle et le toucher | **corrigé** | léger rapprochement de caméra 1 → 1,04 autour de la bulle (le point suit le même rapprochement) ; toucher mesuré 1,67 s après l'arrivée de la bulle |
| « C’est noté » ≈ 34 px | **corrigé** | ligne de la vraie capture à l'échelle 1,08 (≈ 37 px), dans la zone sûre |
| mention « de app.vokio.fr » | **corrigé** | « Établissements fictifs · captures réelles d’app.vokio.fr » |
| scène iPhone 4,9 s | **corrigé** | 5,0 s (page d'avis lue 0,78 s avant l'étoile) |
| pastille du prix « comme un bouton », page d'avis Google reconstruite, libellés de la capture < 36 px | **non corrigé** | DA du site et gabarit des films Réputation validés par Florian (décision de la coordination) ; pixels de la vraie app |
| pivot du fauteuil par aplatissement | **non corrigé** | gardé (2 images sur téléphone) ; un pivot en trois dessins demanderait trois fauteuils justes de plus |"""

APRES = {
    "onglerie": "Décor inchangé (jugé le plus juste des cinq).",
    "institut": "**Table de soin** : redessinée vue par sa tête, ENTIÈRE dans le cadre (matelas, pieds, entretoise) avec la têtière en fer à cheval, sans ambiguïté de poignée ; la desserte (serviettes, flacon pompe, bougie) est séparée d'elle par un vide. **Corrigé.**",
    "coiffure": "**Miroir à main** : accroché au mur à un clou, à gauche de la glace (plus debout sur son manche). **Fauteuil** : grand socle rond, vérin à pompe court et pédale, repose-pieds, appui-tête ; l'accoudoir s'arrête au dossier (plus aucun trait qui traverse). **Sèche-cheveux** : dessiné sur la console (corps, grille, embout, poignée, fil) ; il vibre tant qu'on l'entend et s'arrête au départ de la cliente. **Corrigé.**",
    "barbier": "**Rasoir illisible** remplacé par la **tondeuse** posée (corps, bouton, tête à peigne, fil) : elle vibre tant qu'on l'entend et s'arrête au départ du client, l'arrêt sonore devient un geste visible. **Corrigé.**",
    "garage": "**Bloquant corrigé : on est dans l'atelier.** Établi avec étau, servante à outils à tiroirs, planche à clés au mur, planchette ACCROCHÉE à un clou et clé plate suspendue, pneus empilés à bande de roulement rainurée (plus des « serviettes »), pont élévateur deux colonnes vide (poutre, boîtier de commande, bras baissés), porte sectionnelle relevée à la place de la porte vitrée. **Clés** : le trousseau est tiré hors champ par la gauche (accélère, se balance) au lieu de s'envoler. Le moteur démarre pendant que le point court vers la porte : plus d'image figée pendant le démarrage.",
}
