# Nature morte · institut · auto-audit (12/12/2026, BRIEF-METIERS.md)

Film : `/root/vokio-uploads/videos/style-metiers/nature-morte/institut.mp4` (27,2 s) · planche `/root/vokio-uploads/videos/style-metiers/nature-morte/institut-planche.png` · preuves `/root/vokio-uploads/videos/style-metiers/nature-morte/controle-institut/`
(zones-1/2.png, transitions.png, lisible.md, gestes.txt, sonie.txt, flashs.txt, images-vides.txt). Le film a été rendu
depuis la dernière version de la source : `films/institut/index.html` est identique à la sortie actuelle de `outils/serie.py`. Minutage prévu : `minutage-institut.md`.

## Après audit (13/12, `audit-nature-morte-metiers/RAPPORT.md` et décisions du coordinateur)
| Point | État | Ce qui a été fait |
|---|---|---|
| § 0 cadence à pas (entrées qui se téléportent, carte de l'app à 15 i/s) | corrigé | poses, reprises, panoramiques, ticket, carte de l'app et iPhone à 30 i/s (power3.out 0,55 s, sans dépassement) ; à pas seulement les petits gestes (soulèvement, écrasement au contact, capsule, fumée, tondeuse, coche), jamais pendant qu'une légende s'anime (les gestes A et B tombent une fois la ligne posée) |
| C1 décor qui « fait le tour » | corrigé | plus aucun décor au poste ; décor fixe aux fiches et à la caisse seulement, jamais deux fois dans un même panoramique |
| C2 panoramiques 0,3 s | corrigé | 0,5 s, power3.inOut |
| C3 doigt figé puis posé sans effet | corrigé | le disque n'apparaît qu'en mouvement (+ 0,8 s après la bulle, réglage commun de la série), lente poussée de 0,85 s vers le lien, s'enfonce à + 1,7 s (son du toucher au même instant) ; la page s'ouvre 0,1 s après l'appui ; mesuré à l'appui visible |
| C4 image figée > 1,5 s | corrigé | gestes A et B recalés, la fiche voisine entre à 1,45 s, les étoiles saluent le dernier avis, le halo de la fin respire ; plus longue image figée mesurée ci-dessus |
| C5 / D1 collisions de légendes | corrigé | chaque légende est sortie avant que la suivante entre ou que la caméra bouge (écart 0,32 s) |
| C6 « C’est noté » 26 px | corrigé | la ligne de la VRAIE capture (recadrée au pixel, comme le style B) vient sous la carte à ≈ 36 px, sans zoomer la carte |
| C8 fiche qui traverse le wordmark | corrigé | la fiche sort vers le bas d'abord, le wordmark arrive quand elle a quitté l'écran |
| C9 / décision 6 « Devinez qui on choisit. » ambigu | corrigé | la fiche du concurrent est soulevée et vient se poser PAR-DESSUS la nôtre (on ne voit plus que notre en-tête) |
| D3 légendes à x 100 | corrigé | x 120 |
| D6 tous « Morel » | corrigé | Morel, Roux, Lefèvre, Benali, Haddad |
| D7 « 06 12 34 56 78 » à l'arrivée de la carte | corrigé | carte vide sans texte d'exemple (banc étalonné) |
| D4 pluriel, D5 page d'avis | laissé | décisions déjà prises (pluriel validé ; page d'avis = gabarit des films Réputation) |

Propre à ce film : C7 serviette-masque : remplacée par une serviette pliée (deux épaisseurs, coin replié montrant l'envers, un seul liseré) ; I1 fumée invisible : deux filets de 9 et 13 px qui montent 0,8 s.

## Durées lisibles MESURÉES sur le MP4 (outils/mesure_lisible.py)
| Moment | Mesuré (s) | Règle | OK |
|---|---|---|---|
| Accroche (fiche A) lisible dès l'image 0, seule jusqu'à l'arrivée de la fiche voisine | 1,57 | ≥ 1,6 s | oui |
| Fiche du concurrent immobile | 2,40 | ≥ 0,25 × mots + 0,6 | oui |
| Légende devinez immobile (à partir de 4.03 s) | 1,83 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende ravies (1re ligne) immobile (à partir de 7.13 s) | 3,57 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende oublient (2e ligne) immobile (à partir de 8.60 s) | 2,10 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende caisse immobile (à partir de 11.70 s) | 3,43 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende légende du SMS immobile (à partir de 16.13 s) | 3,50 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| Légende « En 2 mois : » immobile (à partir de 20.43 s) | 3,37 | 0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins | oui |
| « C’est noté » (ligne de la vraie capture à ≈ 36 px) immobile à partir de 13.83 s | 1,43 | 1,2 s | oui |
| SMS : bulle à 16.0 s ; le doigt entre en mouvement à 16.867 s | 0,87 | vers + 0,8 s (jamais affiché figé avant) | oui |
| SMS : appui visible à 17.7 s | 1,70 | + 1,6 à 1,8 s | oui |
| SMS : la page s'ouvre à 17.8 s (après l'appui) | 0,10 | < 0,15 s | oui |
| Scène iPhone entière (arrivée → sortie du cadre) | 4,74 | 5 à 6 s | oui |
| Chiffre final + « En 2 mois : » tenus | 1,70 | 1,6 s | oui |
| Montée du compteur | 1,57 | 1,5 à 2 s | oui |
| Fin (wordmark, prix, adresse) immobile jusqu'à la dernière image (à partir de 24.57 s) | 2,63 | 2,5 s | oui |
| Plus longue image figée (à partir de 0.00 s) | 1,50 | ≤ 1,5 s | oui |

## Grille « ça fait IA ? »
1. **Formes** : bougie en pot vue de dessus (flamme qui respire, soufflée au B, deux filets de fumée épais qui montent et se dissipent), trois pierres chaudes posées ; décor : serviette PLIÉE sauge (coin replié, un liseré), brin d'eucalyptus. Chaque objet a été regardé seul et en grand (`outils/apercu_objets.py`, planche `../objets-seuls.png`) avant d'être gardé ; aucun ne forme de visage. iPhone, Messages, page d'avis : gabarit des films Réputation, inchangé.
2. **Dégradés, néons, particules** : aucun ; seul dégradé, le halo solaire de la fin.
3. **Trois éléments au plus** : légende + deux objets au poste, légende + carte + ticket à la caisse, légende + iPhone, légende + fiche. Le décor du bas reste fixe, sous la zone du message, et ne demande pas l'attention.
4. **Typographie** : espace fine avant « : », apostrophes ’, aucun « — ». Mono en capitales : seulement les libellés de l'app (vraie capture).
5. **Texte coupé, débordement** : lignes des fiches ajustées à leur largeur ; tout le message reste dans x 100-940, y 270-1248 (`zones-1/2.png`), sauf le bas de l'iPhone et la mention, comme dans les films Réputation.
6. **Transitions regardées image par image** (`transitions.png`, une image sur deux, 9 fenêtres) : sortie de la fiche voisine (5 positions vers la droite), deux panoramiques, gestes A et B du poste, caisse → iPhone, appui sur la 5e étoile (cascade 0,2 s), iPhone → fiche, fiche → fin. Aucun chevauchement de légendes, aucun saut d'une image.
   **Mouvement** : poses et reprises à pas avec dépassement et ombre qui se resserre, caméra en power3.inOut. Flashs : aucun. Zone du message vide : aucune.
7. **Cohérence** :
   - Accroche 5,0 étoiles. 20 avis., concurrent Spa Azurine 4,7 et 186 avis.
   - Prénom tapé « Mélanie ». Le champ prénom est vide, sans texte d'exemple, pendant la frappe du numéro ; l'état envoyé garde le numéro et le prénom.
   - Ticket à 10:42, « C’est noté : … aujourd’hui à 12:42. », SMS reçu à 12:42.
   - SMS exact : « Bonjour Mélanie, merci pour votre visite. Votre avis compte beaucoup pour Institut Soline : https://vokio.fr/a/r4Vt8 »
   - Compteur 20 → 48, note finale 5,0 : les nouveaux avis sont des 5 étoiles, et la note bascule quand l'arrondi change.
   - Prix « Dès 19,99 € par mois », vokio.fr/avis, mention « Établissements fictifs ». Les noms de l'établissement et du concurrent sont absents de la liste de prospection (3 600 noms vérifiés).
8. **Son** : musique lit-1 (déjà payée), saut en arrière de 2 mesures pour que l'accord final précède le wordmark ; bruitages du cache ou synthétisés, **0 crédit**. Musique baissée de 5 dB sous chaque geste ; 75 gestes, 0 sous le seuil (`gestes.txt`). Sonie : Input Integrated:    -14.1 LUFS ; Input True Peak:      -1.2 dBTP.

## Note : 7/10
Ce qui reste faible :
- galets + bougie + eucalyptus : un cliché spa, juste mais attendu
- pas de cabine ni de table de soin (non crédibles vues de dessus en papier)
