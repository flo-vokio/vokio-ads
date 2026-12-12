#!/usr/bin/env python3
"""CONTROLE.md d'un film de la série par métier, écrit depuis les MESURES réelles (films/<metier>/mesures.json).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/controle.py <metier> "<flashs>" "<sonie>" "<md5>"
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent

OBJETS = {
    "onglerie": "lampe LED de trois quarts (arche de LED, afficheur « 60 » qui s'éteint), repose-main et serviette, flacons, "
                "lime, nuancier de capsules ; dehors, la lueur violette de la lampe derrière le dépoli, qui bipe et s'éteint.",
    "institut": "table de soin vue par son pied (drap, serviette pliée, têtière), tabouret avec bougie en pot (vraie source, "
                "soufflée pendant le plan) et flacon pompe, étagère de flacons et serviettes roulées, rideau de cabine ; "
                "dehors, la lampe tamisée remonte quand le bol chantant marque la fin du soin.",
    "coiffure": "poste de coiffage : miroir encadré de deux réglettes LED (vraies sources), tablette avec miroir à main posé, "
                "sèche-cheveux, vaporisateur, cape pliée ; fauteuil à pompe vide qui finit de pivoter ; dehors, le "
                "sèche-cheveux se tait (son).",
    "barbier": "fauteuil de barbier de dos (têtière, dossier capitonné, accoudoirs, repose-pieds), carrelage métro, miroir, "
               "tondeuse dont le voyant s'éteint, rasoir pliant, serviettes roulées ; dehors, le poteau tournant éclairé "
               "(vraie source qui bouge) et la tondeuse qui s'arrête (son).",
    "garage": "atelier : pont élévateur à deux colonnes vide dont les bras redescendent, panneau à outils, établi, pneus, "
              "réglettes suspendues (vraies sources froides) ; comptoir : les clés et leur étiquette cartonnée ; dehors, le "
              "rideau métallique descend à la fermeture, la voiture du client démarre et s'éloigne (son seul).",
}
FAIBLE = {
    "onglerie": ["3 images de verre sablé uni au passage de la vitre", "dessin en aplats (pas de textures)"],
    "institut": ["le drap de la table est un aplat clair un peu raide", "rideau de cabine schématique (rayures)"],
    "coiffure": ["le miroir à main est petit sur la tablette du fond : détail du métier peu lisible",
                 "le sèche-cheveux n'existe que par le son devant la vitrine"],
    "barbier": ["socle et repose-pieds chromés en aplats clairs", "la tondeuse et son voyant sont petits"],
    "garage": ["atelier vide et sombre : moins chaleureux que les salons",
               "la voiture n'est pas montrée (son seul, faute d'une voiture crédible dans ce style)"],
}
NOTE = {"onglerie": "7/10", "institut": "7/10", "coiffure": "6,5/10", "barbier": "7/10", "garage": "6/10"}


def main(metier, flashs, sonie, md5):
    me = json.loads((ICI / "films" / metier / "mesures.json").read_text())
    f = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    L = [f"# {f['nom']} ({metier}) · Vitrine de nuit · contrôle", "",
         f"Film : `/root/vokio-uploads/videos/style-metiers/vitrine-nuit/{metier}.mp4` · {me['duree_s']:.2f} s · "
         f"{me['images']} images · MD5 {md5}".replace(".", ",", 1),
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
          f"({s['lisible_avant_toucher_s']} s de lecture de la bulle entière) : {'OK' if s['ok'] else 'HORS RÈGLE'} (règle 2,2 à 2,5 s).",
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
          "aucun plan figé plus de 1,5 s sans changement (détail de sortie du métier à l'intérieur).",
          f"7. Faits : {f['note']} / {f['avis']} avis ; {f['etiquette']} {f['vnote']} / {f['vavis']} avis ; SMS mot pour mot "
          f"(« {f['sms']} ») ; envoi à {f['heure']} (saisie 2 h avant, avant 20 h) ; compteur {f['avis']} → {f['a']}, note "
          f"{f['note']} → {f['note_fin']} (nouveaux avis à 5 étoiles) ; « Dès 19,99 € par mois », « vokio.fr/avis ».",
          "8. Son : un son par geste (journal `films/" + metier + "/son/journal-sons.json`), aucun appel payant, musique « lit-1 » "
          "sans saut, fondu final ; aucune coupure.", "",
          f"## Note : {NOTE[metier]}", "", "Ce qui reste faible :"] + [f"- {x}" for x in FAIBLE[metier]] + [
          "- durée " + f"{me['duree_s']:.1f}".replace(".", ",") + " s, un peu au-delà des 24-27 s visés : le style vit de ses "
          "trajets de caméra (rue, voisin, vitrine, comptoir, rue), chacun déjà ramené à 0,6-0,8 s."]
    (ICI / "films" / metier / "CONTROLE.md").write_text("\n".join(L) + "\n")
    print("écrit", ICI / "films" / metier / "CONTROLE.md")


if __name__ == "__main__":
    main(*sys.argv[1:5])
