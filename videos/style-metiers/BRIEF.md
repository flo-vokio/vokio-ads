# Style Vokio · ébauches « mise en situation par métier » (12/12/2026)

## La demande de Florian (ses mots, résumés)
Réutiliser nos chaînes de production des comptes TikTok « Tout s'explique » (motion design « Spectre », matière plein
cadre, lueurs) et « Carte sur table » (risographie « Deux encres », cartes et chiffres) pour trouver **un style à nous, un
style Vokio**. Pour chaque métier principal : une petite **mise en situation animée** de la façon dont **Vokio Réputation**
sert ce professionnel (plus tard la même chose pour l'assistante vocale). Plusieurs ébauches, plusieurs styles. « Sérieux,
poussé. » **Audit de sa propre vidéo à chaque fois, détails bizarres. Il ne faut pas que ça fasse IA ; si ça fait trop IA,
simplifier.**

## Ce qu'on fabrique ici
Quatre ébauches, **même métier (onglerie), même histoire, même texte**, quatre styles. Florian compare des STYLES : le
texte et le déroulé sont communs (ci-dessous), seule l'écriture visuelle et sonore change. 9:16, 1080×1920, 30 i/s,
18 à 22 s, sans voix off (texte à l'écran + musique + bruitages).

## Pourquoi l'onglerie, et le fond de l'histoire (données réelles, liste de prospection Aubagne, 3 600 commerces)
- Onglerie : note médiane **5,0**, nombre d'avis médian **13**, 77 % ont moins de 30 avis. Institut : 5,0 / 20 avis / 68 %.
- Le problème du métier n'est donc PAS la note, c'est **le nombre d'avis** : une onglerie parfaite mais avec 13 avis pèse
  peu face à une voisine à 4,8 avec 212 avis. (Restaurants, boulangeries : l'inverse, la note. Pas notre sujet ici.)
- Détail vrai du métier, à exploiter : la cliente sort **le vernis à peine sec**, elle ne touche pas à son téléphone ;
  la lampe UV/LED et son minuteur (30 / 60 s), les flacons, la lime, le repose-main, le présentoir de couleurs (nuancier
  de capsules). Pas de geste de métier montré (règle : on ne simule pas une compétence).

## Le texte commun (à l'écran, dans cet ordre ; ponctuation et chiffres à garder)
1. Accroche, lisible dès l'image 0 : **« 5,0 étoiles. 13 avis. »** (ce sont les chiffres de l'établissement fictif)
2. **« La voisine : 4,8 et 212 avis. »** puis **« Devinez qui on choisit. »**
3. **« Vos clientes sont ravies. Elles oublient de le dire. »**
4. **« À l'encaissement, son numéro. »** (montrer la vraie saisie de l'app : planche `reputation/assets/captures/`)
5. **« Deux heures plus tard, vernis sec : »** puis le SMS dans un VRAI iPhone, texte exact :
   « Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance : https://vokio.fr/a/k7Qm2 »
   expéditeur « Vokio » ; toucher le lien ; 5 étoiles.
6. Résultat : le compteur d'avis monte (13 → 14 → … → 41 par exemple, en restant plausible : « en 2 mois »).
7. Fin : wordmark « Vokıo » (point solaire, copie du site) + « Réputation » + **« Dès 19,99 € par mois »** +
   **« vokio.fr/avis »** + mention **« Établissement fictif »** (36 px, #6F695F, bas d'écran, présente en continu comme dans
   les films Réputation 3 à 6, effacée pendant l'iPhone).
Établissement fictif : **Ongles Garance** (aucun homonyme dans notre liste). Cliente : Inès. Voisine : « Nail Studio Lys »
(fictive aussi). Aucun vrai nom, aucune vraie fiche Google, aucune interface Google imitée (fiches dessinées dans NOTRE DA).

## Règles non négociables (Vokio)
- DA du site (Plein Jour) comme base de marque : ivoire #FBF9F2, noir #262019, solaire #EFA424 / #E5701F, Instrument
  Serif (titres), Geist (texte) ; polices dans `/opt/vokio-ads/videos/reputation/assets/fonts/`. Le style peut s'en
  écarter (c'est l'objet de l'essai) mais la fin reste aux couleurs Vokio et le wordmark est la copie exacte du site.
- **Trois éléments simultanés au maximum**, une info à la fois, aucun chrome factice (faux boutons, compteurs flottants).
- Mono en capitales : un seul usage par écran au plus. **Jamais de tiret « — »** dans un texte.
- **SMS = vrai iPhone + écran Messages iOS fidèle** : réutiliser `/opt/vokio-ads/videos/reputation/outils/iphone_avis.py`
  et les films `contents/`, `addition/` (iPhone, bulle, doigt, étoiles déjà au point).
- Zones de sécurité Reels/TikTok : tout l'essentiel dans **x 100 à 940, y 270 à 1248** (contrôle `outils/planche_zones.py`).
- Textes ≥ 36 px. Accroche lisible à l'image 0.
- **Pas de personnage dessiné, pas de visage, pas de main dessinée** (c'est ce qui fait « IA » le plus vite). La cliente
  est suggérée (clochette de porte, tabouret qui se libère, manteau, ticket). Pas de vidéo générative, pas d'image générée.
- Prix et mentions = site : « Dès 19,99 € par mois », SMS deux heures après, rien la nuit, essai 14 jours.
- Mouvements : ressorts et ease réalistes, jamais de translation linéaire à vitesse constante sur un objet physique.
  Valeurs absolues dans la timeline (seek dans n'importe quel ordre). Aucune image vide (`outils/flashs.py` : « aucun »).
- Son : musique PRISE DANS L'EXISTANT (aucune génération payante) : `reputation/addition/son/musique.wav`,
  `reputation/ticket/son/lit-1.wav`, `reputation/son/contents-*.wav`, `/opt/studio-video/projets/tout-s-explique/musique/`
  (enquete-18.mp3, pulse-18.mp3) ; bruitages synthétisés (numpy) ou banques existantes (`tout-s-explique/son/`,
  `reputation/outils/bruitages.py`). Sonie -14 LUFS environ, crête ≤ -1 dBTP. Un son sur chaque geste visible important.
- Machine : VPS de 8 Go qui porte la prod. Tout rendu ou ffmpeg lourd :
  `flock /tmp/hf-rendu.lock systemd-run --scope -p MemoryMax=2G -p CPUQuota=200% -- /opt/vokio-ads/bin/hf render <dossier> --fps 30 -o /dev/shm/<nom>-muet.mp4`
  `free -m` avant (≥ 2,5 Go dispo). Jamais toutes les images en RAM. `hf snapshot` toujours avec `--describe false`.
- Ne rien écrire en production (base, n8n, site, app). Ne rien déposer sur le Drive. Commit local dans /opt/vokio-ads
  (ton dossier seulement), pas de push. Tout en français, y compris les descriptions de commandes.

## Livrables par style (dossier `/opt/vokio-ads/videos/style-metiers/<style>/`)
- `index.html` (composition HyperFrames) + assets + `son/`.
- `/root/vokio-uploads/videos/style-metiers/<style>-onglerie.mp4` (avec son) et une planche contact
  `/root/vokio-uploads/videos/style-metiers/<style>-planche.png` (8 images clés).
- `CONTROLE.md` : l'auto-audit ci-dessous, avec preuves (chemins d'images, sorties d'outils).

## Auto-audit obligatoire (avant de dire « fini »)
Regarder soi-même les images (Read sur les PNG) : image 0, chaque transition à ±2 images, chaque texte, la fin.
Grille « ça fait IA ? », à cocher une par une avec une preuve :
1. Un objet a-t-il une forme fausse (lampe UV qui ne ressemble à aucune lampe réelle, flacon impossible, iPhone faux) ?
2. Symétrie trop parfaite, dégradés génériques, lueurs « néon » partout, particules décoratives sans raison ?
3. Plus de trois éléments à la fois ? Étiquettes inutiles ? Texte qui dit deux fois la même chose ?
4. Accents, apostrophes typographiques (’), espaces fines avant « : », « € », chiffres français (5,0) ?
5. Texte coupé, orphelin (un mot seul en fin de bloc), débordement, chevauchement ?
6. Mouvement mécanique (linéaire), objet qui flotte sans raison physique, image vide ou fantôme à une transition ?
7. Cohérence : chiffres (13 avis, 5,0, voisine 4,8 / 212), heure (vernis sec deux heures plus tard), SMS exact, prix.
8. Son : chaque geste visible a son son, pas de son orphelin, pas de coupure, crête et sonie mesurées.
Puis corriger, re-rendre, re-vérifier. Noter honnêtement dans CONTROLE.md ce qui reste faible (note sur 10 et pourquoi).
