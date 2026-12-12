#!/usr/bin/env python3
"""Synchro image / son de la nature morte (12/12/2026).

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/synchro.py <rendu muet.mp4>

Pour chaque geste sonore important : l'instant VU (dans le rendu, vignettes 270 × 480 en niveaux de gris, lues en flux
par ffmpeg) et l'instant ENTENDU (attaque dans son/bruitages.wav), puis l'écart en ms.
  · pose (contact) : première image proche de l'image de repos (écart < 15 % de celui de 0,2 s avant) ;
  · changement d'état (bip, SMS, clic, dernier avis) : première image qui change dans la zone ;
  · entendu : plus forte montée d'enveloppe entre -60 et +120 ms (le glissement qui précède une pose est progressif :
    c'est le contact sourd qui fait la montée la plus nette).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
import labo  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
W, H, F = 270, 480, 30
M = json.loads((ICI / "minutage.json").read_text())
K = M["contacts"]
# (nom, instant prévu, genre, zone x0, y0, x1, y1 en px 1080 × 1920)
EVTS = [
    ("flacon posé", K["flacon"], "pose", (600, 800, 1080, 1300)),
    ("fiche B posée", K["fiche_b"], "pose", (100, 820, 1000, 1260)),
    ("bip, minuteur à 00", M["poste"]["bip"], "etat", (420, 740, 660, 900)),
    ("carte de l'app posée", K["carte_app"], "pose", (100, 480, 960, 1160)),
    ("clic du bouton", M["caisse"]["presse"], "etat", (140, 960, 940, 1070)),
    ("SMS reçu", M["sms"]["bulle"], "etat", (180, 930, 900, 1250)),
    ("fiche revenue", K["fiche_retour"], "pose", (100, 440, 1000, 640)),
    ("dernier avis (41)", M["tics"][-1], "etat", (130, 640, 560, 760)),
]


def video(f):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)


def vu(v, t, genre, z):
    x0, y0, x1, y1 = int(z[0] * W / 1080), int(z[1] * H / 1920), int(z[2] * W / 1080), int(z[3] * H / 1920)
    n = round(t * F)
    d = [np.abs(v[i, y0:y1, x0:x1] - v[i - 1, y0:y1, x0:x1]).mean() for i in range(n - 15, n + 10)]
    idx = list(range(n - 15, n + 10))
    if genre == "pose":
        # l'objet est « posé » à la première image qui ressemble à l'image de repos (0,3 s après) : écart à l'image de
        # repos sous 15 % de celui de 0,2 s avant (le petit écrasement au contact, 1,2 %, reste sous ce seuil)
        z = lambda i: v[i, y0:y1, x0:x1]
        repos = z(n + 9)
        ref = np.abs(z(n - 6) - repos).mean()
        for i in range(n - 6, n + 9):
            if np.abs(z(i) - repos).mean() < 0.15 * ref:
                return i / F
        return None
    change = [i for i, x in zip(idx, d) if x > 0.05 and i >= n - 3]
    return min(change) / F if change else None


def entendu(s, t):
    """Attaque la plus nette (plus forte montée d'enveloppe, blocs de 5 ms) entre t - 60 ms et t + 120 ms."""
    b = int(0.005 * labo.SR)
    i0, i1 = int((t - 0.06) * labo.SR), int((t + 0.12) * labo.SR)
    z = np.abs(s[i0 - 4 * b:i1]).max(axis=1)
    env = np.array([z[k:k + b].max() for k in range(0, len(z) - b, b)])
    montee = env[4:] - env[:-4]
    return (i0 + int(np.argmax(montee)) * b) / labo.SR


if __name__ == "__main__":
    v = video(sys.argv[1])
    s = labo.lire(ICI / "son" / "bruitages.wav")
    print(f"{'geste':24} {'prévu':>7} {'vu':>7} {'entendu':>8} {'écart':>7}")
    for nom, t, genre, z in EVTS:
        a, b = vu(v, t, genre, z), entendu(s, t)
        e = f"{(b - a) * 1000:+.0f} ms" if a is not None else "?"
        print(f"{nom:24} {t:7.3f} {a if a is None else round(a, 3):>7} {b:8.3f} {e:>7}")
