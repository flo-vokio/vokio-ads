#!/usr/bin/env python3
"""Contrôles d'un film de la série : planche des zones de sécurité (18 instants tirés du minutage), planche de livraison
(8 images clés), recherche d'images à zone de message vide, durée.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/controles_film.py <metier> <film.mp4> <dossier>
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent.parent
metier, mp4, dossier = sys.argv[1], sys.argv[2], Path(sys.argv[3])
T = json.loads((ICI / "films" / metier / "minutage.json").read_text())
ZONES = "/opt/vokio-ads/videos/reputation/outils/planche_zones.py"
inst = [0.0, T["b"] + 0.5, T["devinez"] + 1.0, T["b_reprise"] + 0.4, T["P"] + 0.8, T["A"] + 0.6, T["B"] + 0.9, T["C"] + 0.6,
        T["prenom"] + 0.2, T["note"] + 0.6, T["bulle"] + 0.8, T["toucher"] - 0.5, T["etoiles"] + 0.5, T["compte"] + 0.8,
        T["fin_compte"] + 0.8, T["mot"] + 0.2, T["site"] + 1.0, T["duree"] - 0.05]
a, b = inst[:10], inst[10:]
for k, part in enumerate((a, b)):
    subprocess.run(["python3", ZONES, str(dossier / f"zones-{k + 1}.png"), mp4, ",".join(f"{t:.2f}" for t in part)], check=True,
                   capture_output=True)
# planche de livraison
cles = [0.0, T["b"] + 0.8, T["A"] + 0.8, T["prenom"] + 0.3, T["bulle"] + 1.0, T["etoiles"] + 0.5, T["fin_compte"] + 0.6, T["duree"] - 0.3]
W, Hh, pad, top = 405, 720, 24, 90
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 34)
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
o = Image.new("RGB", (4 * W + 5 * pad, top + 2 * (Hh + 50) + 2 * pad), (38, 32, 25))
dr = ImageDraw.Draw(o)
dr.text((pad, 26), f"Nature morte · {metier} · {str(T['duree']).replace('.', ',')} s · 9:16", fill=(251, 249, 242), font=ft)
with tempfile.TemporaryDirectory() as tmp:
    for k, t in enumerate(cles):
        p = Path(tmp) / f"{k}.png"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1", str(p)], check=True)
        im = Image.open(p).convert("RGB").resize((W, Hh))
        x, y = pad + (k % 4) * (W + pad), top + (k // 4) * (Hh + 50 + pad)
        o.paste(im, (x, y))
        dr.text((x, y + Hh + 10), f"{t:.1f} s".replace(".", ","), fill=(239, 164, 36), font=f)
o.save(Path(mp4).with_name(f"{metier}-planche.png"))
# zone du message vide ? (aucun pixel de contenu ; les objets blancs sur fond clair sont vérifiés à l'œil)
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp4, "-vf", "scale=270:480,format=gray", "-f", "rawvideo", "-"],
                     capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.int16)
z = v[:, 67:312, 25:235]
part = np.array([(np.abs(fr - np.median(fr)) > 12).mean() for fr in z])
vides = [(i, round(i / 30, 2)) for i, p in enumerate(part) if p < 0.003]
(dossier / "images-vides.txt").write_text(f"{len(v)} images ; zone du message sans contenu : {vides or 'aucune'}\n")
print(len(v), "images,", round(len(v) / 30, 2), "s ; zone vide :", vides or "aucune")
