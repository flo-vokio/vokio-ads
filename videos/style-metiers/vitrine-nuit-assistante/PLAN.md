# D · Vitrine de nuit · ASSISTANTE · garage (24/12/2026)

Demande de Florian : « Tu peux faire une version assistante du style vitrine de nuit. » Même boutique, même grammaire
que les 10 films Réputation (`../vitrine-nuit/`), autre histoire : **ce que fait l'assistante vocale quand le garage
est fermé.** 9:16, 1080 × 1920, 30 i/s, 31,0 s (v9), son (pas de voix off ; une seule voix, diégétique : la vraie démo).

Livrable : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante/garage.mp4`.
Dossier autonome : rien n'est modifié dans `../vitrine-nuit/` (la composition y est COPIÉE ; ses outils de son, de
mesure et de vitesse y sont IMPORTÉS en lecture seule).

## 1. Scénario (5 temps)

1. **19:40, le garage est fermé** (rideau baissé, atelier éteint, enseigne allumée, horaires « 14 h – 19 h 30 » sur la
   porte). La tonalité d'appel sonne pendant qu'on glisse vers le voisin, fermé lui aussi (porte sectionnelle
   baissée) : **messagerie** (bip), le client raccroche. Même situation, deux issues.
2. Retour chez nous, la tonalité sonne encore une fois, déclic : **la vraie voix de la ligne de démo garage du site**
   (« Bonjour, je suis Sarah, l'assistante vocale du Garage du Rond-Point ! », coupée là). La caméra entre par la porte
   vitrée de l'accueil : seule lumière du garage fermé, la tablette du comptoir, écran tourné vers l'entrée, qui montre
   l'agenda (visible de la rue dès l'image 0).
3. **L'agenda** : la caméra entre dans l'écran de cette tablette (un seul écran), la journée du vendredi 18 décembre
   dans l'agenda de app.vokio.fr (vraie CSS de l'app) ; la voix finie, le rendez-vous de Karim se pose à 08:00 ;
   recadrage sur le bloc ; la caméra ressort de l'écran.
4. **Le SMS de confirmation** : recul jusqu'à la rue, « Il raccroche, c'est confirmé. » sur le monde flou, puis
   l'iPhone du client (Messages d'iOS, expéditeur Vokio, 19:41) : la bulle arrive, puis recadrage doux sur elle ; le
   texte du gabarit n8n mot pour mot.
5. **Le lendemain, 8:00** (encore la nuit en décembre) : sa voiture est garée devant, feux qui s'éteignent,
   verrouillage (deux clignotements), le rideau se lève, les réglettes s'allument ; poussée dans l'ampoule de
   l'atelier, qui devient le point solaire du wordmark : « Vokio / décroche. / 59 € par mois, sans engagement /
   vokio.fr/garage ».

Contrepoint de la série (le voisin) : chez Réputation il a plus d'avis, ici **il tombe sur sa messagerie** ; même plan,
même panoramique. La boutique est celle du film Réputation garage, renommée **Garage du Rond-Point** (le garage fictif
du site et de sa ligne de démo : la voix entendue le nomme, le SMS aussi).

## 2. Textes à l'écran (Instrument Serif, 1re ligne droite, 2e en italique ; aucun tiret « — »)

| Plan | Texte | Mots | Tenue grille (0,25 s/mot + 0,6) |
|---|---|---|---|
| accroche (image 0) | « 19:40. » (172 px) / « Le garage est fermé. » (92 px, italique) | 5 | 1,85 s |
| voisin | « Le garage d’à côté : » / « messagerie. » puis « Le client raccroche. » | 5 + 3 | bloc 2,6 s |
| intérieur | « Chez vous, » / « Vokio décroche. » | 4 | 1,6 s |
| tablette | « Le rendez-vous » / « est dans l’agenda. » | 5 | 1,85 s |
| sortie | « C’est confirmé. » | 2 | 1,2 s |
| matin | « 08:00. » (100 px) / « Il est déjà là. » (76 px, italique) | 5 | 1,85 s |
| fin | wordmark « Vokıo » (point solaire), « décroche. », « 59 € par mois, sans engagement », « vokio.fr/garage » | | ≥ 2,5 s |

Mention « Établissements fictifs » (Geist 36 px, `#6F695F`, y 1840) de l'image 0 à la fin, effacée pendant l'iPhone.

## 3. Plans (instants exacts : `film/minutage.js`, calculé par `outils/minutage.py` ; tableau : `minutage.md`)

| Plan | Image | Son |
|---|---|---|
| P0 accroche | façade du Garage du Rond-Point fermé, lente poussée Z 0 → 40 | Rhodes (« lit-1 »), rumeur de rue |
| P1 voisin | panoramique 0,6 s vers le Garage de la Garrigue, FERMÉ lui aussi (porte sectionnelle baissée, enseigne allumée) | souffle, tonalité 440 Hz, bip de messagerie, déclic |
| P2 décroche | v9 : panoramique retour 0,6 s ; l'iPhone du client monte : écran d'appel d'iOS « Garage du Rond-Point », « appel… », puis la durée qui tourne ; « Chez vous, Vokio décroche. » ; l'iPhone redescend, et UN travelling de 3,2 s, de la rue au comptoir par la porte, qui freine d'un bout à l'autre (verre passé à mi-course) | tonalité, déclic, trois répliques RÉELLES de la démo (accueil, « j’ai un… bruit bizarre au freinage », « je peux vous proposer huit heures »), bande téléphone, musique −10 dB dessous |
| P3 agenda | travelling DANS l'écran de la tablette (1,3 s), droit au cadrage serré (texte 32 px, heures à x 150, haut de la tablette à y 500 sous la phrase) ; tablette, pied et lumière toujours dessinés, le calque DOM = l'écran projeté ; le bloc « Karim / 08:00 · Diagnostic freinage » se pose après la proposition du créneau, avec la phrase ; lente approche ×1,05 | souffle, clic de pose |
| P4 sortie | UN travelling de 1,7 s en plateau, de l'écran jusqu'à la rue par la porte ; « C’est confirmé. » sur le monde qui passe flou | souffle de verre |
| P5 SMS | l'iPhone remonte (écran Messages), la bulle arrive ; téléphone IMMOBILE pendant la lecture (3,9 s) ; sous lui, la caméra revient à l'axe de la rue, la voiture arrive | glissé, notification synthétique |
| P6 matin | la scène remontée de 200 px (voiture plus haut, même échelle), pointe de bleu d'aube ; la voiture rouge garée devant ; feux éteints, verrouillage, rideau 0,9 s, trois tubes qui s'amorcent, la suspension | interrupteur, portière, deux bips, rideau, réglettes |
| P7 fin | poussée 1,0 s dans l'ampoule (rideau levé), éclat de lumière puis l'ivoire d'un coup (aucune image mélangée), la carte qui respire, tenue 3,3 s | lumière qui monte, scintillement ; musique jusqu'à la dernière image |

Trois éléments au plus (texte, objet principal, mention). Zones : textes x 150 → 930 (rognage plein écran iPhone),
y 285 → 640 (zone sûre 270-1248) ; tablette x 100 → 952 ; iPhone K 1,9 x 128 → 936 (bas hors cadre, comme la série).

## 4. Faits et sources (rien d'inventé)

- **SMS mot pour mot** : `/opt/vokio-n8n/workflows/active/sub-booking-process.json`, nœud « Programmer SMS »,
  branche rendez-vous hors démo : `Bonjour ${client_name}, votre rendez-vous est confirmé : ${service}, le
  ${jour long fr-FR} à ${HH:MM}, ${business_name}. Pour annuler, appelez-nous. - Vokio`, filtré GSM-7 (« é », « à »
  conservés ; la prestation choisie, « Diagnostic freinage », ne contient aucun caractère que le filtre réécrit).
  → « Bonjour Karim, votre rendez-vous est confirmé : Diagnostic freinage, le vendredi 18 décembre à 08:00, Garage du
  Rond-Point. Pour annuler, appelez-nous. - Vokio ». Expéditeur « Vokio » (comme les films Réputation) ; Messages
  d'iOS souligne la date détectée.
- **Dates** : jeudi 17 décembre 2026, 19:40 (appel), 19:41 (SMS) ; rendez-vous vendredi 18 décembre 08:00 ; horaires
  de la porte « LUN – VEN / 8 h – 12 h / 14 h – 19 h 30 » (fermé à 19:40, ouvert à 8:00). En décembre il fait encore
  nuit à 8:00 : la vitrine reste éclairée, le lampadaire allumé.
- **Agenda** : vue « jour » de `src/components/AgendaPro.tsx` (HOUR_PX 52, bloc = prénom en font-medium puis
  « HH:MM · prestation »), CSS et polices compilées de l'app (`docker cp vokio_client:/app/.next/static`, lecture
  seule), « Revenir à aujourd’hui » affiché puisque le jour montré n'est pas aujourd'hui ; l'agenda se relit seul
  toutes les 60 s (`setInterval(relire, 60000)`) : le bloc qui apparaît sans geste est fidèle. Banc :
  `outils/agenda_banc.py`. Prénoms d'exemple : Karim, Sophie, Thomas, Nadia (jamais « Julie »).
- **La voix** : `/opt/vokio-site/assets/appel-garage.mp3`, 0 à 4,6 s (transcription alignée
  `/opt/vokio-site/assets/appels/garage.json`) : la ligne de démonstration garage du site, Garage du Rond-Point. Le reste
  de l'appel n'est pas utilisé (il contient le prénom et la date de l'appelant réel).
- **Prix et adresse** : page garage du site « 59 €/mois, sans engagement » ; carte de fin « 59 € par mois, sans
  engagement » (même forme que « Dès 19,99 € par mois » de la série), « vokio.fr/garage » (la page existe).
- « Vokio décroche. » : la phrase du site (accueil « Votre téléphone sonne. Vokio décroche. », étape 02).

## 5. Fabriquer

```bash
/root/.pwtest/bin/python outils/agenda_banc.py        # captures de l'agenda (si l'app change)
bash outils/produire.sh                               # minutage, son, rendu bridé (flock + 2 Go), livraison, contrôles
/root/.pwtest/bin/python outils/apercu.py /dev/shm/a.png 0.3 9.8 18   # aperçu d'instants sans rendu (quelques secondes)
```
Textes, SMS, prix : `fiche.json` ; instants : `outils/minutage.py` ; image : `film/index.html` (repères « VERSION
ASSISTANTE ») ; son : `outils/son.py` ; contrôles : `outils/mesure.py`, `outils/vitesse_mp4.py`, `outils/planches.py`.

## 6. v9 (24/12, après l'audit de la v8)

Corrections point par point et mesures : CONTROLE.md § 1. Règle des heures : format de l'app (HH:MM) partout à
l'écran, sauf le vinyle des horaires de la porte. Répliques de la voix : `fiche.json` (`voix_extraits`, `voix_pauses`),
toutes tirées de `/opt/vokio-site/assets/appel-garage.mp3` (aucune voix générée).

## 7. v10 (24/12, après l'audit de la v9 : « si ça fait trop IA, simplifier » : on retire)

Le film passe à 27,3 s et à quatre temps :
1. **Image 0** : l'iPhone du client appelle « Garage du Rond-Point » à 19:40, devant le rideau baissé ;
   « 19:40. Le garage est fermé. » ; la tonalité. Au déclic, la durée tourne : « À sa place, Vokio décroche. »
2. **L'appel, sous-titré** pendant le travelling vers la porte puis dans l'écran de la tablette : « J’ai un bruit
   bizarre au freinage. », « Je peux vous proposer huit heures. », « Parfait, je vous note ça. » (extraits réels, chacun
   avec son sous-titre) ; le bloc de Karim monte dans l'agenda (défilé jusqu'à la grille).
3. **Le SMS**, la bulle déjà là, lente poussée continue vers la date et le motif (4,5 s).
4. **08:00**, la voiture devant le rideau qui se lève ; carte « Vokio décroche. / Dès 59 € par mois, sans engagement ».

Retirés : le voisin et sa messagerie, la phrase « Le rendez-vous est dans l’agenda », la phrase « C’est confirmé. »,
les deux piles de pneus. Les sections 1 à 6 ci-dessus décrivent les versions précédentes ; les instants à jour sont
dans `film/minutage.js` et `minutage.md`, les mesures dans CONTROLE.md.

## 8. Déclinaisons institut et coiffure (26/12)

Même structure que la v11. `VNA_METIER=institut|coiffure` (outils/chemins.py) ; `bash outils/produire.sh <métier>`.
Fiches `fiche-<métier>.json` (textes, répliques réelles groupées `voix_groupes`, agenda du banc `agenda_banc`, SMS,
`jour_lendemain`) ; films `film-<métier>/` ; contrôles `images-<métier>/`. Détails et mesures : CONTROLE.md, fin.
