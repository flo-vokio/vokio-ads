# Contre-audit indépendant après corrections (série par métier)

Tu n'as fabriqué ni audité ces films. Un premier audit a été fait (son RAPPORT.md est indiqué dans ta mission), le
fabricant dit avoir tout corrigé et a re-rendu les cinq films. Ton rôle : vérifier sur les MP4 actuels, avec tes propres
mesures, (1) que chaque défaut « bloquant » et « à corriger » du rapport est réellement corrigé, (2) qu'aucune régression
n'est apparue (texte coupé ou superposé, fragment aux transitions, image vide, zone Reels/TikTok x 100-940 / y 270-1248,
« Julie », chiffres, SMS exact, prix, mention, son jusqu'au bout), (3) le rythme : appui sur le lien du SMS 1,6 à 1,8 s
après l'arrivée de la bulle sans écran figé, aucune image immobile > 1,5 s, aucune phrase partie avant d'être lue,
durée 24-27 s. Méthode et contraintes machine : `/opt/vokio-ads/videos/style-metiers/AUDIT.md` (ffmpeg en flux, sous
systemd-run MemoryMax=2G, images regardées avec Read, transitions image par image).
Rapport `CONTRE-AUDIT.md` dans le dossier d'audit indiqué : tableau défaut → corrigé / pas corrigé / partiel (preuve),
puis nouvelles trouvailles classées (bloquant / à corriger / détail), puis verdict par film « prêt à montrer à Florian »
oui/non. Tu n'édites aucun fichier des films. Tout en français, y compris les descriptions de commandes.
Réponse finale : verdict par film et liste courte de ce qui reste.
