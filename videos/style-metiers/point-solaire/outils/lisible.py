#!/usr/bin/env python3
"""Mesure, SUR LE MP4 RENDU, les durées pendant lesquelles chaque texte est lisible (entier, net, immobile).

    python3 outils/lisible.py films/<métier> rendu.mp4 [sortie.json]

Pour chaque texte : une zone de l'image et une fenêtre de temps (journal du film) ; on lit les images une à une
(ffmpeg, jamais la vidéo entière en mémoire), on masque le point orange (il peut passer devant), et on compte les images
où la zone est IDENTIQUE (écart moyen < 1,5 niveau) à son état le plus encré de la fenêtre : texte entier et immobile.
SMS : de la première image où la bulle est entière et immobile jusqu'à la première image où le lien est surligné
(le toucher). Fin : du moment où prix et adresse sont entiers jusqu'à la dernière image.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

film, mp4 = Path(sys.argv[1]), sys.argv[2]
j = json.loads((film / "son" / "journal.json").read_text())
T, EV = j["T"], j["EV"]
A = json.loads((film / "ancres.js").read_text().split("window.ANCRES = ", 1)[1].rstrip().rstrip(";"))
W, H = 1080, 1920
b = A["bulle"]; l = A["lien"]
Z = {  # nom : (x0, y0, x1, y1, t0, t1)
    "accroche": (90, 480, 950, 920, 0, T["acc"]["sortie"] + 0.3),
    "v1 (concurrent)": (90, 280, 950, 480, T["vois"]["p1"], T["vois"]["sortie"] + 0.3),
    "v2 (Devinez…)": (90, 476, 950, 585, T["vois"]["p2"], T["vois"]["sortie"] + 0.3),
    "c1": (90, 280, 950, 385, T["salon"]["p1"], T["salon"]["sortie"] + 0.3),
    "c2": (90, 380, 950, 485, T["salon"]["p2"], T["salon"]["sortie"] + 0.3),
    "d1": (90, 280, 950, 480, T["geste"]["p"], T["geste"]["sortie"] + 0.3),
    "C’est noté": (150, 755, 930, 842, T["geste"]["note"] + 0.12, T["geste"]["sortie"] + 0.3),
    "e1": (90, 280, 950, 480, T["deux"]["p"], T["deux"]["sortie"] + 0.3),
    "bulle SMS": (int(b["x"]) + 10, int(b["y"]), int(b["x"] + b["w"]), int(b["y"] + b["h"]) - 24, EV["bulle"], T["tel"]["toucher"] + 0.1),
    "en 2 mois.": (90, 870, 950, 1000, T["cpt"]["mois"], T["cpt"]["sortie"] + 0.3),
    "chiffre final": (600, 640, 940, 810, T["cpt"]["roule1"] - 0.05, T["cpt"]["sortie"] + 0.3),
    "prix + adresse": (100, 900, 980, 1140, T["fin"]["cta"], T["duree"]),
}
proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", mp4, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
crops = {k: [] for k in Z}
lienc = []
n = 0
while True:
    buf = proc.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    im = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    t = n / 30
    for k, (x0, y0, x1, y1, t0, t1) in Z.items():
        if t0 - 0.05 <= t <= t1 + 0.05:
            c = im[y0:y1:2, x0:x1:2].astype(np.int16)
            orange = (c[..., 0] > 190) & (c[..., 2] < 140) & (c[..., 0] - c[..., 2] > 80)
            g = c.mean(axis=2)
            g[orange] = np.nan
            # encre : le point compte comme du fond (sinon l'état « sans le point » paraîtrait plus encré)
            crops[k].append((t, g, float(np.nansum(np.clip(245 - g, 0, None)))))
    if EV["bulle"] <= t <= T["tel"]["toucher"] + 0.3:
        c = im[int(l["y"]):int(l["y"] + l["h"]), int(l["x"]):int(l["x"] + l["w"])].astype(np.int16)
        orange = (c[..., 0] > 190) & (c[..., 2] < 140)
        g = c.mean(axis=2); g[orange] = np.nan
        lienc.append((t, np.nanmean(g)))
    n += 1
proc.wait()
res = {}
for k, fr in crops.items():
    if k == "bulle SMS":
        continue
    if not fr:
        res[k] = None; continue
    # suites d'images IMMOBILES (écart à l'image précédente < 0,8 niveau, point masqué) ; on garde la plus longue
    # parmi celles qui portent le texte (encre ≥ 90 % de la suite la plus encrée)
    suites, cur = [], [0]
    for i in range(1, len(fr)):
        if np.nanmean(np.abs(fr[i][1] - fr[i - 1][1])) < 0.8:
            cur.append(i)
        else:
            suites.append(cur); cur = [i]
    suites.append(cur)
    enc = [np.mean([fr[i][2] for i in s_]) for s_ in suites]
    m = max(enc)
    res[k] = round(max(len(s_) for s_, e in zip(suites, enc) if e >= 0.9 * m) / 30, 2)
# SMS : bulle entière (début de sa suite stable) → premier surlignage du lien
fr = crops["bulle SMS"]
# arrivée de la bulle : première image où la zone de la bulle a pris 30 % de son encre (le rapprochement de caméra qui
# suit empêche de chercher une bulle « immobile ») ; toucher : premier surlignage gris du lien
enc = np.array([e for _, _, e in fr])
base_e = enc[:3].mean()
t_bulle = next(t for (t, g, e) in fr if e - base_e >= 0.3 * (enc.max() - base_e))
base = np.median([v for t, v in lienc if t_bulle + 0.3 < t < t_bulle + 1.0])
t_toucher = next((t for t, v in lienc if t > t_bulle + 1.0 and base - v > 6), None)
res["SMS : arrivée de la bulle → toucher du lien"] = round(t_toucher - t_bulle, 2) if t_toucher else None
res["durée du film"] = round(n / 30, 3)
out = json.dumps(res, ensure_ascii=False, indent=1)
print(out)
if len(sys.argv) > 3:
    Path(sys.argv[3]).write_text(out)
