#!/usr/bin/env python3
"""Synchro son/geste des pubs courtes n° 4-6 (02/12/2026), même méthode que outils/synchro_iphone.py : première image en
mouvement dans la zone du geste contre attaque du bruitage dans <film>/son/bruitages.wav. Écart visé < 40 ms.

    python3 /opt/vokio-ads/videos/reputation/outils/synchro_courtes.py <film> <rendu.mp4>
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import labo  # noqa: E402
from courtes import K, TEL_GAUCHE, TEL_HAUT  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
film, rendu = sys.argv[1], sys.argv[2]
M = json.loads((ICI / film / "minutage.json").read_text())
W, H, LF, HF = 270, 480, 1080, 1920
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", rendu, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
dd = np.abs(np.diff(v, axis=0))


def zone(y0, y1, x0, x1):
    a, b, c, d = int(y0 * H / HF), int(y1 * H / HF), int(x0 * W / LF), int(x1 * W / LF)
    return np.concatenate([[0], dd[:, a:b, c:d].mean(axis=(1, 2))])


ecran = TEL_HAUT + 16 * K
g, s = M["geste"], M["sms"]
x_et = TEL_GAUCHE + 16 * K + 36.5 * K
ev = [("touche 1", g["numero"], zone(560 + 70, 560 + 150, 140, 900)),
      ("clic Demander", g["presse"], zone(560 + 250, 560 + 330, 140, 900)),
      ("SMS", s["bulle"], zone(ecran + 140 * K, ecran + 330 * K, TEL_GAUCHE, TEL_GAUCHE + 425 * K)),
      ("toucher du lien", s["toucher"], zone(ecran + 290 * K, ecran + 330 * K, TEL_GAUCHE, TEL_GAUCHE + 425 * K)),
      ("étoile 1", s["etoiles"], zone(ecran + 202 * K, ecran + 250 * K, x_et + 8 * K, x_et + 40 * K))]
if "nuit" in M:
    ev.append(("horloge (fin du roulement)", M["nuit"]["roule"] + 0.68, zone(560, 860, 100, 940)))
x = np.abs(labo.lire(ICI / film / "son" / "bruitages.wav").mean(axis=1))
ecarts = []
for n, t, d in ev:
    i0 = max(1, int(round((t - 0.1) * 30)))
    seg = d[i0:i0 + 8]
    ti = (i0 + int(np.argmax(seg >= 0.4 * seg.max()))) / 30 if seg.max() > 0.05 else None
    i = max(0, int((t - 0.05) * labo.SR))
    z = x[i:i + int(0.12 * labo.SR)]
    ta = (i + int(np.argmax(z > z.max() * 0.3))) / labo.SR
    e = None if ti is None else round((ta - ti) * 1000)
    if e is not None:
        ecarts.append(abs(e))
    print(f"{n:28s} prévu {t:6.3f}  image {ti if ti is None else f'{ti:6.3f}'}  son {ta:6.3f}  écart {e} ms")
print(f"{len(ecarts)} événements, écart max {max(ecarts)} ms, moyen {np.mean(ecarts):.0f} ms")
