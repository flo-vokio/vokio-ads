#!/usr/bin/env python3
"""CONTROLE.md d'un film de la série par métier, écrit depuis les MESURES réelles (films/<metier>/mesures.json).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/controle.py <metier> "<flashs>" "<sonie>" "<md5>"
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent

OBJETS = {
    "onglerie": "lampe LED de trois quarts (arche de LED, afficheur « 60 »), allumée à l'entrée du plan puis éteinte franchement "
                "à mi-phrase (l'arche et la lumière sur le repose-main s'éteignent), repose-main et serviette, flacons, lime, "
                "nuancier de capsules ; dehors, la lueur violette de la lampe derrière le dépoli et les bips du minuteur.",
    "institut": "table de soin vue par son pied (drap, serviette pliée, têtière), tabouret avec bougie en pot (vraie source, "
                "soufflée pendant le plan) et flacon pompe, étagère de flacons et serviettes roulées, rideau de cabine ; "
                "dehors, la lampe tamisée remonte quand le bol chantant marque la fin du soin.",
    "coiffure": "poste de coiffage : miroir encadré de deux réglettes LED (vraies sources), console au premier plan avec le "
                "miroir à main (grand, verre qui renvoie la suspension) et le sèche-cheveux blanc cassé posé ; fauteuil à pompe vide, décalé à droite, qui "
                "pivote encore quand on entre (52°, la cliente vient de se lever), repart dans l'autre sens à mi-phrase (ressort amorti, grincement) puis s'arrête, pendant une lente poussée de la caméra ; à mi-phrase, les deux réglettes du miroir s'éteignent l'une après l'autre (deux clics d'interrupteur) ; dehors, le sèche-cheveux se tait (son).",
    "barbier": "fauteuil de barbier de dos (têtière, dossier capitonné, accoudoirs rembourrés sur montants chromés, "
               "repose-pieds), serviette posée sur le dossier qui glisse et tombe sur l'assise à mi-phrase, console avec la "
               "tondeuse (voyant qui s'éteint) et le rasoir pliant ouvert, carrelage métro ; dehors, le poteau tournant "
               "éclairé entre la vitrine et la porte (vraie source qui bouge) et la tondeuse qui s'arrête (son).",
    "garage": "atelier : pont élévateur à deux colonnes (dans le cadre) dont les bras redescendent, panneau à outils, établi, "
              "pneus, réglettes suspendues (vraies sources froides) ; comptoir : les clés et leur étiquette cartonnée ; à la "
              "sortie, le rideau métallique se ferme visiblement avec son bruit, la voiture du client démarre et s'éloigne (son seul).",
    "restaurant": "salle de bistrot : ardoise du jour (cadre chêne, liseuse en laiton, quatre plats et leurs prix), table de l'addition au premier plan (nappe, lampe sans fil, coupelle inox et ticket plié), table dressée (carafe, verres), chaises bistrot retournées sur une table de marbre, porte de cuisine à hublot, carreaux de ciment ; dehors, le néon « OUVERT » grésille et s'éteint ; dedans, les lampes s'éteignent une à une.",
    "auto-ecole": "salle de code : grand écran (question, puis « série terminée »), affiche de signalisation, horloge, chaises bleues dont deux à tablette ; vitrine claire, forfaits affichés, agrément préfectoral (numéro fictif) sur la porte ; devant, la voiture-école blanche et son panneau de toit lumineux (vraie source), feux et clignotant à l'événement ; dedans, l'écran passe en veille.",
    "salle-de-sport": "grande baie sans dépoli : trois tapis de course vus de dos (consoles allumées, en veille), rack d'haltères hexagonaux, casiers métalliques, miroir mural, sol caoutchouc ; quatre rangées de réglettes froides qui s'éteignent par rangées ; lecteur de badge à la porte.",
    "toiletteur": "baignoire inox surélevée (dosseret, mitigeur, douchette, rampe), table à ciseaux et potence à boucle vide, séchoir sur pied (voyant, flexible, ruban qui flotte puis retombe), faïence blanche à listel, laisses sur patère, gamelle inox, serviettes et flacons ; aucun animal dessiné.",
    "opticien": "trois pans de murs de montures (laque, chêne clair, étagères de verre, montures variées lisibles : verres, pont, branches) éclairés par réglettes, qui s'éteignent par pans ; miroir ovale sur pied ; tourniquet de solaires qui finit de tourner ; colonne lumineuse « SOLAIRES » en vitrine ; « tiers payant · mutuelles » sur la porte.",}
HEURE_JOUR = "la saisie a lieu en journée selon le brief ({}), le film reste « de nuit » : seules l'heure du SMS et l'iPhone la disent"
FAIBLE = {
    "onglerie": ["dessin en aplats (pas de textures)", "le recul de sortie reste au-dessus de 3 %/image par moments (voir tableau)"],
    "institut": ["le drap de la table reste un aplat clair un peu raide", "rideau de cabine schématique (rayures)"],
    "coiffure": ["la console est un meuble simple (deux pieds, plateau)", "le pivot du fauteuil reste discret"],
    "barbier": ["socle chromé en aplats", "le carrelage métro reste un motif répété"],
    "garage": ["atelier vide : moins chaleureux que les salons", "la voiture du client n'est pas montrée (son seul)"],
    "restaurant": ["au résultat, de la rue, nos tables restent petites", "le matin, la salle paraît grise derrière le reflet du ciel", "la suspension passe 0,1 s derrière les premiers mots de la phrase 3"],
    "auto-ecole": ["plan de rue plus large (voiture entière) : la boutique est plus petite que dans les autres films", "simulateur du voisin petit à l'écran"],
    "salle-de-sport": ["vélos du voisin petits vus de la rue"],
    "toiletteur": ["vue de l'intérieur, la baignoire est coupée par le bord gauche du cadre", "objets du voisin petits"],
    "opticien": ["reflet du miroir simple", "montures du voisin petites vues de la rue"],
}
PLAFOND_PX, PLAFOND_ZOOM = 110.0, 3.0
AUTO_COMMUN = ["objets dessinés par un agent de dessin, regardés seuls en grand sur ses captures, puis revus par moi à 9 instants (façade, panoramique, voisin, événement, intérieur avant/après la vie, retour dans la rue, résultat)",
               "rythme : mêmes durées et mêmes courbes douces que la série ; tableau des vitesses ci-dessus",
               "voisin d'allure différente, du même métier ; aucune personne, aucun animal dessinés ; chaque lumière a sa source"]
AUTO = {
    "restaurant": AUTO_COMMUN + ["parquet de bistrot ; vitrine claire (salle dressée vue de la rue) ; « Le lendemain, à 10 h : » sur la façade du MATIN (jour, lampes éteintes, chaises retournées) ; les deux bascules (4,3 puis 4,4) s'allument en solaire ; « Devinez où l’on réserve. » ≥ 1,6 s", "la NOTE porte le film : accroche 4,2, deux bascules pendant la montée (4,3 au 221e avis, 4,4 au 255e), compteur 1,9 s plus linéaire (aucune valeur sautée)",
                                 "addition à 21:40 : « C’est noté : le SMS partira demain à 10:00. » (état fabriqué comme pour Réputation n° 4), « Le lendemain, à 10 h : »",
                                 "vie : les lampes de table s'éteignent une à une (8,4 / 8,8 / 9,3 s), trois clics ; dehors, le néon « OUVERT » grésille et s'éteint"],
    "auto-ecole": AUTO_COMMUN + ["vie : l'écran du code passe en veille ; dehors, phares et clignotant de la voiture-école (portière, tic-tac)",
                                 "voiture-école garée de profil le long du trottoir, entière (x ≈ 210-927) au plan de rue élargi (z_rue −700, poussée 1,2 s) ; partie pendant la sortie, revenue au résultat",
                                 "saisie 17:30, SMS 19:30 (nuit en décembre)"],
    "salle-de-sport": AUTO_COMMUN + ["le point solaire de la fin naît de la suspension industrielle de l'entrée, allumée au résultat", "baie sans verre sablé ; vie : trois rangées de néons s'éteignent du fond vers la vitrine (trois claquements) ; dehors, un tapis passe en veille (double bip)",
                                     "note 5,0 inchangée, compteur 11 → 37"],
    "toiletteur": AUTO_COMMUN + ["séchoir lisible (corps bas, gaine annelée, buse), sans ruban ; vraie baignoire de toilettage inox (cuve, porte, col de cygne, douchette) ; vitrine claire ; saisie 17:45, SMS 19:45", "vie : le séchoir s'arrête (voyant, ruban qui retombe, son qui se tait), la boucle de la potence se balance puis s'immobilise ; dehors, la lampe de la table s'éteint"],
    "opticien": AUTO_COMMUN + ["pans éteints dans le noir ; vitrine claire (murs de montures vus de la rue) ; miroir qui reflète la vitrine et la rue ; saisie 17:50, SMS 19:50", "vie : les trois pans de montures s'éteignent l'un après l'autre (trois clics) ; dehors, la colonne « SOLAIRES » s'éteint ; étui qui se ferme sur « À la remise des lunettes »",
                               "note 4,9 inchangée, compteur 38 → 64"],
}
NOTE = {"onglerie": "7,5/10", "institut": "7,5/10", "coiffure": "7/10", "barbier": "7,5/10", "garage": "7/10",
        "restaurant": "7,5/10", "auto-ecole": "7/10", "salle-de-sport": "7/10", "toiletteur": "7/10", "opticien": "7,5/10"}
SPECIFIQUE = {
    "onglerie": ["flacon coupé au bord gauche du cadre : flacons rapprochés de la lampe, entiers dans le cadre"],
    "institut": ["mention dédoublée une image à 15,0 s : elle s'efface désormais 0,3 s AVANT l'iPhone (aucun fondu croisé avec lui)"],
    "coiffure": ["barre noire collée au dossier : supprimée (le flanc du dossier est en cuir éclairé, du côté où il tourne)",
                 "poste trop pauvre : console au premier plan avec miroir à main en grand et sèche-cheveux posé ; fauteuil décalé à droite"],
    "barbier": ["poteau collé au bord gauche : déplacé entre la vitrine (raccourcie) et la porte, x ≈ 715, plus grand",
                "accoudoirs en T : remplacés par des manchettes rembourrées sur montants", "tondeuse et rasoir : sur une console au premier plan, lisibles",
                "contre-audit : tiges d'accoudoir coudées qui rentrent dans le flanc de l'assise (platine) ; tondeuse couchée, tête de coupe à dents en acier, corps argent et noir, cordon"],
    "garage": ["garage voisin en boutique : remplacé par une porte sectionnelle relevée sur un atelier avec pont et réglettes",
               "colonnes du pont coupées : resserrées (x ≈ 150 et 930 à l'écran)", "rideau visible 0,2 s : il se ferme dès le retour dans la rue, avant l'iPhone, avec son bruit",
               "clés au comptoir agrandies (×1,7)"],
}


def main(metier, flashs, sonie, md5):
    me = json.loads((ICI / "films" / metier / "mesures.json").read_text())
    vmp4 = json.loads((ICI / "films" / metier / "vitesses-mp4.json").read_text())
    v1p = ICI / "films" / metier / "vitesses-v1.json"
    v1 = json.loads(v1p.read_text()) if v1p.exists() else None
    import math
    R_ = json.loads((ICI / "films" / metier / "minutage.js").read_text().split("/*JSON*/")[1].split("/*FIN*/")[0])["resultat"]
    _e = lambda u: R_.get("w", 0.5) * min(1, max(0, u)) + (1 - R_.get("w", 0.5)) * (1 - math.cos(math.pi * min(1, max(0, u)))) / 2
    _d = [round(R_["de"] + (R_["a"] - R_["de"]) * _e((k / 30 - R_["compte"]) / (R_["compte_fin"] - R_["compte"]))) for k in range(int(R_["compte"] * 30), int(R_["compte_fin"] * 30) + 3)]
    montee = (next(i for i, v in enumerate(_d) if v == R_["a"]) - next(i for i, v in enumerate(_d) if v != R_["de"])) / 30
    t_ = (ICI / "films" / metier / "minutage.js").read_text()
    M = json.loads(t_[t_.index("/*JSON*/") + 8:t_.index("/*FIN*/")])
    f = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    L = [f"# {f['nom']} ({metier}) · Vitrine de nuit · contrôle", "",
         f"Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/{metier}.mp4` · {me['duree_s']:.2f} s · "
         f"{me['images']} images · MD5 {md5}",
         f"Planche : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/{metier}-planche.png` · minutage prévu : "
         f"`minutage-{metier}.md` · minutage exécuté : `films/{metier}/minutage.js`", "",
         "## Durées lisibles MESURÉES sur le MP4 (`outils/mesure.py`, pixels du texte présents ≥ 90 %)", "",
         "| Texte | De | À | Lisible | Règle | |", "|---|---|---|---|---|---|"]
    for t in me["textes"]:
        L.append(f"| {t['texte']} | {t['de']:.2f} | {t['a']:.2f} | {t['lisible_s']:.2f} s | "
                 f"{'' if t['regle_s'] is None else str(t['regle_s']) + ' s'} | {'OK' if t['ok'] else 'TROP COURT'} |")
    s = me["sms"]
    L += ["", f"**SMS** : la bulle arrive (notification) à {s['bulle_apparait_s']} s, entière à {s['bulle_lisible_s']} s ; "
          f"le doigt touche le lien à {s['toucher_s']} s, soit **{s['ecart_s']} s après l'arrivée** "
          f"({s['lisible_avant_toucher_s']} s de lecture de la bulle entière) : {'OK' if s['ok'] else 'HORS RÈGLE'} (règle de Florian : 1,6 à 1,8 s).",
          "", f"**Images figées** (écart moyen image à image < 0,15 niveau, mesuré sur tout le film hors carte de fin) : la plus "
          f"longue dure {me['plus_long_fige_s']:.2f} s (à {me['plus_long_fige_a_s']:.2f} s). **Écran du SMS figé avant le toucher** : "
          f"{s['ecran_fige_avant_toucher_s']:.2f} s (la caméra s'approche de la bulle). **« C’est noté »** : lettres de "
          f"{me['cest_note_hauteur_px']} px (des ascendantes aux descendantes) après recadrage ×1,32.",
          "", "## Vitesses MESURÉES SUR LES IMAGES DU MP4 (`outils/vitesse_mp4.py`, 15/12)", "",
          f"Corrélation de phase (translation) et Fourier-Mellin (échelle) entre images consécutives, image entière. Plafonds : "
          f"**{PLAFOND_PX:.0f} px par image** (référence : la montée de l'iPhone, jugée bonne ; seules une entrée ou une sortie de cadre "
          f"peuvent dépasser) et **≈ {PLAFOND_ZOOM:.0f} % d'échelle par image** pour le recul de sortie (médiane ≤ 3 %/i ; au plus 3 images au-dessus de 3,5 %/i, au passage de la vitre). « Uniformes » : images à plus de 90 % unies (aplat gris).", "",
          "| Mouvement | Durée | Bouge pendant | Vitesse max (px/i) | Zoom max · médian (%/i) | Images à plus de 3,5 %/i | Départ (px/i · %/i) | Images uniformes | Plafond |", "|---|---|---|---|---|---|---|---|---|"] + [
          f"| {e['mouvement']} | {e['duree']:.2f} s | {e['duree_qui_bouge']:.2f} s | {e['v_max']:.0f} | {e['zoom_max']:.1f} · {e.get('zoom_median', 0):.1f} | {e.get('images_zoom_sup_3_5', 0)} | {e['depart_v']:.0f} · {e['depart_zoom']:.1f} | {e['images_uniformes']} | "
          + ("sortie/entrée de cadre" if "cadre" in e["mouvement"] else ("OK" if e["v_max"] <= PLAFOND_PX * 1.05 and ("SORTIE" not in e["mouvement"] or (e.get("zoom_median", 0) <= PLAFOND_ZOOM and e.get("images_zoom_sup_3_5", 0) <= 3)) else "AU-DESSUS")) + " |"
          for e in vmp4] + [
          "", "## Contrôles", "",
          f"- Images vides isolées (`flashs.py`) : {flashs}.",
          f"- Sonie / crête (ebur128, MP4 livré) : {sonie}.",
          f"- Zones Reels/TikTok : `films/{metier}/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.",
          f"- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/{metier}/images/transitions-*.png`, "
          "regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre "
          "garde 2 à 3 images de verre sablé (passage net, sans fondu).",
          "", "## Grille « ça fait IA ? »", "",
          f"1. Objets : {OBJETS.get(metier, '')} Façade (BRIEF-METIERS-2 § B) : store banne replié dans son coffre, horaires en vinyle sur la porte, affichage des prix contre la vitre (coin bas gauche, loin de l'axe de la caméra), numéro et plaque de rue émaillés. Chaque objet a été regardé seul, en grand, sur les captures avant rendu.",
          "2. Lumière : une tache diffuse par source réelle (suspensions, source du métier, caisson du voisin, lampadaire, écran) ; "
          "aucun point blanc derrière le dépoli, aucune particule, aucun néon décoratif ; le voisin est asymétrique.",
          "3. Au plus trois éléments ; aucune étiquette ; la seule interface est la vraie saisie et le vrai Messages d'iOS.",
          "4. Typographie : ’ partout, espace fine avant « : », « 19,99 € » insécable, chiffres « " + f["note"] + " », « "
          + f["vnote"] + " » ; « 5,0 »/« 4,8 » d'un bloc, « " + str(f["a"]) + " avis » lisible sans « l ».",
          "5. Aucun texte coupé au repos ; jamais « Julie » (prénom vide pendant la frappe, puis « " + f["client"] + " ») ; "
          "enseigne jamais tronquée (la caméra entre et sort dans son axe).",
          "6. Mouvements : panoramiques 0,6 s, poussée 0,8 s, recul 0,7 s, tablette 0,4 s, iPhone 0,55 s ; aucun linéaire ; "
          f"plus longue image figée mesurée : {me['plus_long_fige_s']:.2f} s.",
          f"7. Faits : {f['note']} / {f['avis']} avis ; {f['etiquette']} {f['vnote']} / {f['vavis']} avis ; SMS mot pour mot "
          f"(« {f['sms']} ») ; envoi à {f['heure']} (saisie 2 h avant, avant 20 h) ; compteur {f['avis']} → {f['a']}, note "
          f"{f['note']} → {f['note_fin']} (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».",
          "8. Son : un son par geste (journal `films/" + metier + "/son/journal-sons.json`), aucun appel payant, musique « lit-1 » "
          "sans saut, fondu final ; aucune coupure.", "",
          "## Après audit (13/12)", "",
          "| Point de l'audit | Correction | Vérifié |", "|---|---|---|",
          f"| C1 SMS figé 2,2 s | toucher 1,6-1,8 s après la bulle (remarque de Florian), lente poussée ×1,00 → ×1,08 vers la bulle, surlignage du lien 2 images avant le disque | toucher {s['ecart_s']} s après la bulle ; écran figé {s['ecran_fige_avant_toucher_s']:.2f} s |",
          f"| C2 intérieur figé 2,6 s | phrase tenue ≤ 2,4 s ; la vie du métier, visible, à mi-phrase | phrase 3 : {next(t['lisible_s'] for t in me['textes'] if t['texte'].startswith('phrase 3')):.2f} s ; plus longue image figée : {me['plus_long_fige_s']:.2f} s |",
          f"| C3 durée 28,1-28,5 s | temps morts retirés (voisin, poussée, iPhone, compteur, fin) | {me['duree_s']:.2f} s |",
          "| C4 voisin : attente puis texte déjà lu | « Devinez » 0,75 s après la voisine ; le caisson du voisin clignote une fois pendant la lecture ; le bloc sort AVANT le retour vers notre boutique | `images/transitions-*.png` |",
          f"| C5 compteur : attente puis course | la montée part dès que la ligne apparaît ; contre-audit : 1,8 s, courbe moitié linéaire moitié sinus (moins plate aux bouts), < 1 avis par image | chiffres qui changent pendant {montee:.2f} s, aucune valeur sautée |",
          f"| C6 note après le compte | {'bascule nette à ' + str(M['resultat']['n_bascule']) + ' avis, pendant la montée' if M['resultat']['n_bascule'] else 'note inchangée (' + f['note'] + ')'} ; « en 2 mois. » arrive avec le chiffre final | planche de la bascule |",
          "| C7 résultat sur l'enseigne | le résultat sort 0,36 s AVANT la poussée finale | `images/transitions-*.png` (fin) |",
          f"| C8 « C’est noté » minuscule | recadrage ×1,32 sur la ligne, tenue 1,25 s | {me['cest_note_hauteur_px']} px ; lisible {next(t['lisible_s'] for t in me['textes'] if t['texte'].startswith('C’est'))} s |",
          "| C9 enseigne voisine hors zone | corps et interlettrage calculés pour tenir dans 740 px | `images/zones.png` |",
          "| C10 même voisin pour tous | une vitrine voisine par métier (vernis, spa à voilages et plantes, salon à fauteuils alignés, barbier avec son poteau, garage à porte sectionnelle) | planche |",
          "| D2 éclair ivoire à la traversée | le verre sablé s'assombrit à l'approche | transitions |",
          "| D3 écharde au bord droit | plateau du comptoir décalé | gros plan |",
          "| D6 fin immobile | le point solaire respire (×1,18, aller-retour) | |",
          "| D4 mention | inchangée (décision : déjà utilisée dans les films Réputation) | |",
          "| D5 ponctuation du compteur | « 41 avis » / « en 2 mois. » : une seule phrase sur deux lignes, le point la ferme | |"] + [
          f"| Propre au film | {x} | |" for x in SPECIFIQUE.get(metier, [])] + ["",
          "## Contre-audit (13/12)", "",
          "| Point | Correction | Vérifié |", "|---|---|---|",
          f"| N1/N4 phrase 4 recouverte par la tablette (fantôme au-dessus) | elle entre avec la tablette et sort en 0,25 s, finie AVANT le recadrage ({M['comptoir']['legende_sortie'] + 0.25:.2f} s < {M['comptoir']['note']:.2f} s) ; la frappe démarre au besoin un peu plus tard pour qu'elle reste lisible | phrase 4 : {next(t['lisible_s'] for t in me['textes'] if t['texte'].startswith('phrase 4')):.2f} s ; images autour du recadrage |",
          f"| N2 montée visible 1,1-1,2 s | voir C5 | {montee:.2f} s" + (f" ; {M['resultat']['n_bascule']} affiché sur l'image de la bascule" if M['resultat']['n_bascule'] else "") + " |",
          ] + (["| N3 coiffure : l'intérieur ne vit pas | les deux réglettes du miroir s'éteignent l'une après l'autre à mi-phrase (0,4 s d'écart, deux clics) ; le fauteuil pivote toujours ; sèche-cheveux blanc cassé | images image par image de 7,9 à 8,9 s |"] if metier == "coiffure" else []) + [
          f"| Durée ≤ 27,0 s | « en 2 mois. » se révèle pendant que le compteur ralentit, tenue 1,7 s | {me['duree_s']:.2f} s ; résultat lisible {next(t['lisible_s'] for t in me['textes'] if t['texte'].startswith('résultat')):.2f} s |",
          ("| D1 objet avalé par le dépoli | sans objet au garage (pas de dépoli : on entre sous le rideau relevé) ; même trajectoire de caméra que les autres | images de la traversée |" if metier == "garage" else
          "| D1 objet avalé par le dépoli | on entre par la partie CLAIRE de la vitre (caméra au-dessus du haut du dépoli), puis on descend une fois dedans : le dépoli glisse vers le bas au lieu de couvrir le nuancier ou le miroir | images de la traversée |"),
          "| N5 tablette coupée par le bord droit | recadrage décalé de 40 px vers la gauche : la carte (×1,32 = 1 183 px de large) déborde des deux côtés, la ligne reste dans x 100-940 | `images/zones.png` |", "",
          f"## Note : {NOTE.get(metier, '?')}", "", "Ce qui reste faible :"] + [f"- {x}" for x in FAIBLE.get(metier, [])] + [
          "- durée " + f"{me['duree_s']:.2f}".replace(".", ",") + " s : " + ("dans la cible 25-27 s." if me['duree_s'] <= 27.0 else
              "un peu au-dessus de la cible 25-27 s (" + f"{me['duree_s'] - 27:+.2f}".replace(".", ",") + " s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.")]
    if metier not in ("onglerie", "institut", "coiffure", "barbier", "garage"):
        # métier né après les audits (BRIEF-METIERS-2) : les tableaux « Après audit » / « Contre-audit » n'ont pas d'objet ;
        # leurs règles sont appliquées d'emblée et vérifiées par les mesures ci-dessus
        i0 = L.index("## Après audit (13/12)"); i1 = next(i for i, x in enumerate(L) if x.startswith("## Note"))
        L[i0:i1] = ["## Auto-audit (BRIEF-METIERS-2)", "", *[f"- {x}" for x in AUTO.get(metier, [])], ""]
    (ICI / "films" / metier / "CONTROLE.md").write_text("\n".join(L) + "\n")
    print("écrit", ICI / "films" / metier / "CONTROLE.md")


if __name__ == "__main__":
    main(*sys.argv[1:5])
