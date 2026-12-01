#!/usr/bin/env python3
"""Synchro son/geste de la séquence iPhone des films n° 1 et 2 (30/11/2026, même méthode que ticket/outils/synchro.py) :
pour chaque geste (arrivée du SMS, toucher du lien, chaque étoile), première image en mouvement dans la zone du geste
contre attaque du bruitage dans son/<film>-bruitages.wav. Écart visé < 40 ms (une image = 33 ms).

    python3 /opt/vokio-ads/videos/reputation/outils/synchro_iphone.py contents|planity|contents-16x9 <rendu.mp4>

Le 16:9 (01/12) lit les bruitages de son film 9:16 (clé `son` de FILMS) : même minutage, même piste.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import labo  # noqa: E402
from bruitages import TEMPS, SON  # noqa: E402
from iphone_avis import FILMS, DEFAUT  # noqa: E402

film, rendu = sys.argv[1], sys.argv[2]
P = {**DEFAUT, **FILMS[film]}
son = P.get("son", film)
T = TEMPS[son]
LF, HF = P["cadre"]                                          # taille du film en px
W, H = (270, 480) if HF > LF else (480, 270)                 # vignettes d'analyse (même échelle 1/4)
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", rendu, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
dd = np.abs(np.diff(v, axis=0))
k = P["k"]
ecran = P["haut"] + 16 * k                                   # haut de l'écran de l'iPhone, en px du film


def zone(y0, y1, x0=None, x1=None):
    x0 = P["gauche"] if x0 is None else x0                  # largeur du téléphone seulement (en 16:9, la colonne gauche
    x1 = P["gauche"] + 425 * k if x1 is None else x1        # bouge aussi : sa légende ne doit pas compter)
    a, b, c, d = int(y0 * H / HF), int(y1 * H / HF), int(x0 * W / LF), int(x1 * W / LF)
    return np.concatenate([[0], dd[:, a:b, c:d].mean(axis=(1, 2))])


z_bulle = zone(ecran + 140 * k, ecran + 330 * k)
z_lien = zone(ecran + 290 * k, ecran + 330 * k)
x_et = P["gauche"] + 16 * k + 36.5 * k
ev = [("SMS", T["notif"], z_bulle), ("toucher du lien", T["toucher"], z_lien)]
# un seul son de montée pour les 5 étoiles (retour Florian 24/10) : seule la 1re étoile a une attaque à mesurer ; les
# suivantes tombent toutes les 0,17 s sur la glissade de l'accord, comme en v1
for j, t in enumerate(T["etoiles"][:1]):
    x0 = x_et + 68 * k * j
    ev.append((f"étoile {j + 1}", t, zone(ecran + 202 * k, ecran + 250 * k, x0 + 8 * k, x0 + 40 * k)))
x = np.abs(labo.lire(SON / f"{son}-bruitages.wav").mean(axis=1))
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
    print(f"{n:16s} prévu {t:6.3f}  image {ti if ti is None else f'{ti:6.3f}'}  son {ta:6.3f}  écart {e} ms")
print(f"{len(ecarts)} événements, écart max {max(ecarts)} ms, moyen {np.mean(ecarts):.0f} ms")
