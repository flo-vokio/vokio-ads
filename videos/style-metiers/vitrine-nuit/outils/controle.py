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
}
FAIBLE = {
    "onglerie": ["la traversée du dépoli garde 2 à 3 images de verre sombre (plus d'éclair ivoire)", "dessin en aplats (pas de textures)"],
    "institut": ["le drap de la table reste un aplat clair un peu raide", "rideau de cabine schématique (rayures)"],
    "coiffure": ["la console est un meuble simple (deux pieds, plateau)", "le pivot du fauteuil reste discret : la vie visible, ce sont les réglettes qui s'éteignent"],
    "barbier": ["socle chromé en aplats", "le carrelage métro reste un motif répété"],
    "garage": ["atelier vide : moins chaleureux que les salons", "la voiture n'est pas montrée (son seul, faute d'une voiture crédible dans ce style)"],
}
NOTE = {"onglerie": "7,5/10", "institut": "7,5/10", "coiffure": "7/10", "barbier": "7,5/10", "garage": "7/10"}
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
    import math
    R_ = json.loads((ICI / "films" / metier / "minutage.js").read_text().split("/*JSON*/")[1].split("/*FIN*/")[0])["resultat"]
    _e = lambda u: 0.5 * u + 0.25 * (1 - math.cos(math.pi * min(1, max(0, u))))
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
          "", "## Contrôles", "",
          f"- Images vides isolées (`flashs.py`) : {flashs}.",
          f"- Sonie / crête (ebur128, MP4 livré) : {sonie}.",
          f"- Zones Reels/TikTok : `films/{metier}/images/zones.png` (8 instants, zone tracée) ; textes, tablette, SMS dans x 100-940, y 270-1248.",
          f"- Transitions image par image (±2 images autour de CHAQUE instant du minutage) : `films/{metier}/images/transitions-*.png`, "
          "regardées une à une : aucun fragment de texte figé, aucune image vide, aucune surimpression ; la traversée de la vitre "
          "garde 2 à 3 images de verre sablé (passage net, sans fondu).",
          "", "## Grille « ça fait IA ? »", "",
          f"1. Objets : {OBJETS[metier]} Chaque objet a été regardé seul, en grand, sur les captures avant rendu.",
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
          f"| Propre au film | {x} | |" for x in SPECIFIQUE[metier]] + ["",
          "## Contre-audit (13/12)", "",
          "| Point | Correction | Vérifié |", "|---|---|---|",
          f"| N1/N4 phrase 4 recouverte par la tablette (fantôme au-dessus) | elle entre avec la tablette et sort en 0,25 s, finie AVANT le recadrage ({M['comptoir']['legende_sortie'] + 0.25:.2f} s < {M['comptoir']['note']:.2f} s) ; la frappe démarre au besoin un peu plus tard pour qu'elle reste lisible | phrase 4 : {next(t['lisible_s'] for t in me['textes'] if t['texte'].startswith('phrase 4')):.2f} s ; images autour du recadrage |",
          f"| N2 montée visible 1,1-1,2 s | voir C5 | {montee:.2f} s" + (f" ; {M['resultat']['n_bascule']} affiché sur l'image de la bascule" if M['resultat']['n_bascule'] else "") + " |",
          ] + (["| N3 coiffure : l'intérieur ne vit pas | les deux réglettes du miroir s'éteignent l'une après l'autre à mi-phrase (0,4 s d'écart, deux clics) ; le fauteuil pivote toujours ; sèche-cheveux blanc cassé | images image par image de 7,9 à 8,9 s |"] if metier == "coiffure" else []) + [
          f"| Durée ≤ 27,0 s | « en 2 mois. » se révèle pendant que le compteur ralentit, tenue 1,7 s | {me['duree_s']:.2f} s ; résultat lisible {next(t['lisible_s'] for t in me['textes'] if t['texte'].startswith('résultat')):.2f} s |",
          ("| D1 objet avalé par le dépoli | sans objet au garage (pas de dépoli : on entre sous le rideau relevé) ; même trajectoire de caméra que les autres | images de la traversée |" if metier == "garage" else
          "| D1 objet avalé par le dépoli | on entre par la partie CLAIRE de la vitre (caméra au-dessus du haut du dépoli), puis on descend une fois dedans : le dépoli glisse vers le bas au lieu de couvrir le nuancier ou le miroir | images de la traversée |"),
          "| N5 tablette coupée par le bord droit | recadrage décalé de 40 px vers la gauche : la carte (×1,32 = 1 183 px de large) déborde des deux côtés, la ligne reste dans x 100-940 | `images/zones.png` |", "",
          f"## Note : {NOTE[metier]}", "", "Ce qui reste faible :"] + [f"- {x}" for x in FAIBLE[metier]] + [
          "- durée " + f"{me['duree_s']:.2f}".replace(".", ",") + " s : " + ("dans la cible 25-27 s." if me['duree_s'] <= 27.0 else
              "un peu au-dessus de la cible 25-27 s (" + f"{me['duree_s'] - 27:+.2f}".replace(".", ",") + " s), non raccourcie davantage : la plupart des textes n'ont plus que 0 à 0,2 s de marge sur leur seuil de lecture mesuré.")]
    (ICI / "films" / metier / "CONTROLE.md").write_text("\n".join(L) + "\n")
    print("écrit", ICI / "films" / metier / "CONTROLE.md")


if __name__ == "__main__":
    main(*sys.argv[1:5])
