#!/usr/bin/env python3
"""Planches de vérification sur le MP4 livré, aux instants des points du contre-audit du 13/12 (N1 à N8).

    python3 outils/verifier.py <métier>     → images/<métier>/verif-N1.png … verif-N8.png
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ICI = Path(__file__).resolve().parent.parent
m = sys.argv[1]
M = json.loads((ICI / "metiers" / f"{m}.minutage.json").read_text())
MP4 = f"/root/vokio-uploads/videos/style-metiers/quartier/{m}.mp4"
D = ICI / "images" / m
TMP = Path("/tmp/claude-0/verif")
TMP.mkdir(parents=True, exist_ok=True)


def image(t):
    f = TMP / f"{m}-{t:.3f}.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", MP4, "-frames:v", "1", str(f)], check=True)
    return Image.open(f).convert("RGB")


def planche(nom, instants, boite=None, largeur=300):
    ims = []
    for t in instants:
        im = image(t)
        if boite:
            im = im.crop(boite)
        im = im.resize((largeur, int(im.height * largeur / im.width)))
        c = Image.new("RGB", (im.width, im.height + 26), "white")
        c.paste(im, (0, 0))
        ImageDraw.Draw(c).text((4, im.height + 6), f"{t:.3f} s", fill=(0, 0, 0))
        ims.append(c)
    W = sum(i.width for i in ims) + 6 * (len(ims) - 1)
    out = Image.new("RGB", (W, max(i.height for i in ims)), (200, 200, 200))
    x = 0
    for i in ims:
        out.paste(i, (x, 0)); x += i.width + 6
    out.save(D / f"verif-{nom}.png")
    print(D / f"verif-{nom}.png")


d, rv, g, s, fi = M["devinez"], M["ravies"], M["geste"], M["sms"], M["fin"]
f = 1 / 30
planche("N1", [d["legende"] - 0.1, d["legende"] + 0.5, d["legende"] + 1.0, d["legende"] + 1.5, rv["camera"] - 0.05])
planche("N2", [M["voisine"]["legende"] + 1.2, g["note"] + 0.5, rv["legende"] + 0.8], largeur=360)
planche("N3", [s["toucher"] - 2 * f, s["toucher"] - f, s["toucher"], s["toucher"] + f, s["toucher"] + 2 * f, s["toucher"] + 3 * f], boite=(140, 950, 620, 1250))
planche("N4", [rv["legende"] + 0.5, g["numero"] + 0.2, g["prenom"] + 0.2, g["note"] + 0.6, M["heures"]["coupe"] + 0.5])
planche("N6", [fi["coupe"] + k * f for k in range(0, 16, 2)], largeur=200)
planche("N8", [M["heures"]["coupe"] + 0.6, M["mois"]["coupe"] + 1.0, M["mois"]["coupe"] + 2.0])
