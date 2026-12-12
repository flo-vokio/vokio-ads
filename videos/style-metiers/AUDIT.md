# Audit indépendant d'une ébauche « style Vokio » (12/12/2026)

Tu n'as PAS fabriqué ce film. Ton rôle : trouver tout ce qui cloche avant que Florian (fondateur de Vokio) le voie. Il a
écrit : « fais à chaque fois un audit pour voir s'il n'y a pas des détails un peu bizarres. Faut pas que ça fasse IA. Si ça
fait trop IA, il faudra simplifier. » Sur des films précédents, un audit superficiel (2-3 images regardées) a laissé passer
des textes sous l'interface Reels, un prix faux, des images fantômes : regarde vraiment, image par image aux transitions.

Lis `/opt/vokio-ads/videos/style-metiers/BRIEF.md` (le cahier des charges commun). Ne lis PAS le CONTROLE.md du fabricant
avant d'avoir fini ta propre passe (pour ne pas être ancré), puis compare.

À faire (tout en lecture ; tu n'édites aucun fichier du film) :
1. Extraire des images avec ffmpeg en flux (jamais toute la vidéo en mémoire ; tout ffmpeg/numpy lourd sous
   `systemd-run --scope -p MemoryMax=2G -p CPUQuota=200% --`) dans ton dossier
   `/root/vokio-uploads/videos/style-metiers/audit-<style>/` : une image toutes les 0,5 s, puis chaque transition à ±3 images,
   l'image 0, la dernière. Regarde-les (Read). Gros plans (crop) sur chaque texte, l'iPhone, le wordmark de fin.
2. `python3 /opt/vokio-ads/videos/reputation/outils/flashs.py <mp4>` et `planche_zones.py` (lis son usage) ; sonie et crête
   (ffmpeg ebur128 / loudnorm print) ; cherche les coupures de son.
3. Grille : (a) tout ce qui « fait IA » ou fait bizarre pour un œil de prothésiste ongulaire : objet faux ou ambigu, lumière
   sans source, lueur générique, symétrie trop parfaite, mouvement linéaire, objet qui flotte ; (b) texte : coupé, rogné
   par un masque, orphelin, faute, espace avant « : », apostrophe droite, tiret « — », chiffres incohérents (5,0 / 13 avis /
   4,8 / 212 / heure du SMS = heure de saisie + 2 h, avant 20 h) ; (c) plus de 3 éléments simultanés, chrome factice ;
   (d) zones Reels/TikTok (essentiel dans x 100-940, y 270-1248) ; (e) image vide, fantôme, saut, glyphe parasite en bord
   de cadre ; (f) lisibilité : chaque phrase reste-t-elle assez longtemps (≈ 0,35 s par mot + 0,5 s) ; le SMS est-il lisible ;
   (g) cohérence au texte commun du brief et aux faits Vokio (SMS exact, « Dès 19,99 € par mois », vokio.fr/avis,
   « Établissement fictif ») ; (h) son : un geste visible sans son, un son sans geste.
4. Rapport `/root/vokio-uploads/videos/style-metiers/audit-<style>/RAPPORT.md` : liste des défauts classés
   (bloquant / à corriger / détail), chacun avec horodatage précis, preuve (chemin d'image) et correction proposée ;
   puis ton verdict « ça fait IA ? » en 3 lignes, ta note sur 10 du style (potentiel une fois corrigé) et la note de
   l'exécution actuelle. Sois exigeant et concret. Tout en français, y compris les descriptions de commandes.
Réponse finale : le chemin du rapport, les défauts bloquants et à corriger en liste courte, les deux notes.
