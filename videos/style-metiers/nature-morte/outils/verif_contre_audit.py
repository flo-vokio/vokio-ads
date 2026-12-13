#!/usr/bin/env python3
"""Planche de vérification À L'IMAGE des points du contre-audit (13/12), aux instants tirés du minutage du film.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/verif_contre_audit.py <metier> <rendu.mp4> <sortie.png>

Rangées : 1 entrée de la fiche du concurrent (image par image) · 2 haut du cadre pendant le poste · 3 panoramique 2 et
légende de la caisse (image par image) · 4 de la bulle à l'appui (une image sur deux) · 5 sortie de l'iPhone et entrée
de la fiche · 6 sortie de la fiche et allumage du wordmark (image par image) · 7 bas du cadre à la caisse, au compteur, à
la fin (pas de décor).
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

ICI = Path(__file__).resolve().parent.parent
m, mp4, out = sys.argv[1:4]
T = json.loads((ICI / "films" / m / "minutage.json").read_text())
F = 30
fr = lambda a, b, pas=1: [round((k) / F, 4) for k in range(round(a * F), round(b * F) + 1, pas)]
rangs = [("entrée fiche voisine", fr(T["b"] - 0.034, T["b"] + 0.3), None),
         ("haut du cadre au poste", [T["P"] + k * 0.6 for k in range(8)], (0, 0, 1080, 300)),
         ("panoramique 2 + légende", fr(T["pan2"], T["C"] + 0.35), None),
         ("bulle → appui", fr(T["bulle"] - 0.05, T["toucher"] + 0.15, 2), (100, 500, 1000, 1500)),
         ("sortie iPhone / fiche", fr(T["sms_sortie"], T["sms_sortie"] + 0.8, 2), None),
         ("fiche → wordmark", fr(T["reprise"] + 0.3, T["mot"] + 0.25), None),
         ("bas du cadre", [T["C"] + 1.0, T["bulle"], T["fin_compte"] + 0.5, T["duree"] - 0.2], (0, 1250, 1080, 1920))]
W = 150
lignes = []
with tempfile.TemporaryDirectory() as tmp:
    for nom, ts, crop in rangs:
        ims = []
        for t in ts:
            p = Path(tmp) / f"{t}.png"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.4f}", "-i", mp4, "-frames:v", "1", str(p)], check=True)
            im = Image.open(p).convert("RGB")
            if crop:
                im = im.crop(crop)
            im = im.resize((W, int(im.height * W / im.width)))
            d = ImageDraw.Draw(im)
            d.rectangle((0, 0, 62, 14), fill=(255, 255, 255))
            d.text((2, 1), f"{t:.2f}", fill=(220, 0, 0))
            ims.append(im)
        h = max(i.height for i in ims)
        rang = Image.new("RGB", (W * len(ims) + 160, h + 4), (40, 40, 40))
        ImageDraw.Draw(rang).text((4, 4), nom, fill=(255, 255, 255))
        for k, i in enumerate(ims):
            rang.paste(i, (160 + k * W, 2))
        lignes.append(rang)
L = max(r.width for r in lignes)
o = Image.new("RGB", (L, sum(r.height for r in lignes)), (40, 40, 40))
y = 0
for r in lignes:
    o.paste(r, (0, y))
    y += r.height
o.save(out)
print(out, o.size)
