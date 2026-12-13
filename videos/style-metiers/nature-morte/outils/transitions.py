#!/usr/bin/env python3
"""Planche des transitions image par image d'un film de la série (une image sur deux, 10 fenêtres du minutage).

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/transitions.py <metier> <rendu.mp4> <sortie.png>
"""
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
m, mp4, out = sys.argv[1:4]
T = json.loads((ICI / "films" / m / "minutage.json").read_text())
w = [(T["b"], 0.6), (T["b_reprise"], 0.9), (T["pan1"] - 0.2, 0.8), (T["A"], 0.8), (T["B"], 0.8), (T["pan2"] - 0.2, 1.0),
     (T["note"], 0.5), (T["carte_reprise"], 0.9), (T["doigt"] - 0.1, 1.2), (T["sms_sortie"], 0.9), (T["reprise"], 1.0)]
sel = "+".join(f"between(t,{a:.3f},{a + d:.3f})" for a, d in w)
n = sum(int(d * 15) + 1 for a, d in w)
cols = 16
rows = (n + cols - 1) // cols
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp4, "-vf",
                f"select='({sel})*not(mod(n,2))',scale=135:240,drawtext=text='%{{pts\\:hms}}':x=2:y=2:fontsize=12:fontcolor=red,tile={cols}x{rows}",
                "-frames:v", "1", out], check=True)
print(out, n, "images")
