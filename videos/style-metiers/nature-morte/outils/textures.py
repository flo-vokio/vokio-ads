#!/usr/bin/env python3
"""Textures de papier de la nature morte (12/12/2026), tirées une fois, déterministes (graines fixes).

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/textures.py

assets/textures/papier.png   : tuile 512 × 512 RACCORDABLE (bruit filtré dans l'espace de Fourier, donc périodique) :
    grain fin + rares fibres courtes orientées au hasard + très légères nappes de densité, presque blanc. Posée en multiplication
    sur chaque pièce de papier (le blanc ne change rien, les fibres assombrissent de 2 à 6 %). Graine 7.
assets/textures/comptoir.png : tuile 512 × 512 raccordable pour le comptoir (grain doux, sans fibres ni nappes : des nappes larges se lisaient comme des nuages). Graine 5.
Rien d'aléatoire au rendu : la même image à chaque image du film, collée à l'objet qui la porte.
"""
from pathlib import Path

import numpy as np
from PIL import Image

T = Path(__file__).resolve().parent.parent / "assets" / "textures"
T.mkdir(parents=True, exist_ok=True)
N = 512


def bruit(g, sigma, aniso=None):
    """Bruit gaussien filtré en fréquence (périodique sur N). aniso = (angle, rapport) pour des fibres."""
    f = np.fft.fft2(g.standard_normal((N, N)))
    ky, kx = np.meshgrid(np.fft.fftfreq(N), np.fft.fftfreq(N), indexing="ij")
    if aniso:
        a, r = aniso
        u = kx * np.cos(a) + ky * np.sin(a)
        v = -kx * np.sin(a) + ky * np.cos(a)
        k2 = (u * r) ** 2 + v ** 2
    else:
        k2 = kx ** 2 + ky ** 2
    out = np.real(np.fft.ifft2(f * np.exp(-k2 * (2 * np.pi * sigma) ** 2 / 2)))
    return out / (out.std() + 1e-9)


def papier():
    g = np.random.default_rng(7)
    grain = bruit(g, 0.6)
    nappes = bruit(g, 22)
    fibres = np.zeros((N, N))
    for k in range(5):                      # cinq familles de fibres, orientations tirées une fois
        b = bruit(g, 1.1, aniso=(g.uniform(0, np.pi), 5.0))
        fibres += np.clip(b - 2.2, 0, None)  # seulement les crêtes : des traits fins et courts
    v = 1 - 0.016 * grain - 0.006 * nappes - 0.045 * fibres / (fibres.max() + 1e-9)
    img = (np.clip(v, 0.88, 1.0) * 255).astype(np.uint8)
    Image.fromarray(np.stack([img] * 3, -1)).save(T / "papier.png")


def comptoir():
    g = np.random.default_rng(5)
    v = 1 - 0.012 * bruit(g, 0.8) - 0.004 * bruit(g, 6)
    img = (np.clip(v, 0.93, 1.0) * 255).astype(np.uint8)
    Image.fromarray(np.stack([img] * 3, -1)).save(T / "comptoir.png")


if __name__ == "__main__":
    papier()
    comptoir()
    for f in ("papier.png", "comptoir.png"):
        a = np.asarray(Image.open(T / f).convert("L"), np.float32)
        print(f, a.shape, "moyenne", round(float(a.mean()), 1), "min", int(a.min()))
