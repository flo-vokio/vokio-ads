#!/usr/bin/env python3
"""Bandes image par image de chaque transition d'un film (contrôle « aucun fragment »).

    python3 outils/transitions.py <métier>     → films/<métier>/controles/transition-NN-<nom>.png

Instants lus dans le journal du film ; une image sur deux, zone utile y 250-1350.
"""
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
code = sys.argv[1]
film = ICI / "films" / code
mp4 = f"/root/vokio-uploads/videos/style-metiers/point-solaire/{code}.mp4"
j = json.loads((film / "son" / "journal.json").read_text())
T, EV = j["T"], j["EV"]
TR = [
    ("accroche-voisine", T["acc"]["sortie"] - 0.05, T["vois"]["p1"] + 0.45),
    ("echange", T["vois"]["echange"] - 0.05, T["vois"]["echange"] + 0.5),
    ("voisine-salon", T["vois"]["sortie"] - 0.05, T["salon"]["dessin"] + 0.6),
    ("depart-porte", T["salon"]["depart"] - 0.1, T["salon"]["ferme1"] + 0.3),
    ("salon-geste", T["salon"]["sortie"] - 0.05, T["geste"]["p"] + 0.45),
    ("note", T["geste"]["note"] - 0.05, T["geste"]["note"] + 0.6),
    ("geste-horloge", T["geste"]["sortie"] - 0.05, T["deux"]["p"] + 0.45),
    ("horloge-iphone", T["deux"]["tour1"] - 0.05, EV["bulle"] + 0.45),
    ("lien-etoile", T["tel"]["toucher"] - 0.1, T["tel"]["etoile"] + 0.3),
    ("iphone-compteur", T["tel"]["sortie"] - 0.05, T["cpt"]["fiche"] + 0.6),
    ("compteur-fin", T["cpt"]["sortie"] - 0.05, T["fin"]["mot"] + 0.6),
]
(film / "controles").mkdir(exist_ok=True)
for k, (nom, a, b) in enumerate(TR):
    subprocess.run(["python3", str(ICI / "outils" / "bande.py"), mp4, str(film / "controles" / f"transition-{k:02d}-{nom}.png"),
                    f"{a:.3f}", f"{b:.3f}", "2", "0,250,1080,1100", "8"], check=True, capture_output=True)
    print(nom, round(a, 2), round(b, 2))
