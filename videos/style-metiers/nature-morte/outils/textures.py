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


def comptoirs():
    """Une matière de comptoir par métier (série du 12/12), tuiles raccordables presque blanches, posées en
    multiplication sur la couleur de fond du métier : lin (institut), perle (coiffure), bois (barbier), béton (garage)."""
    def ecrire(nom, v, lo):
        img = (np.clip(v, lo, 1.0) * 255).astype(np.uint8)
        Image.fromarray(np.stack([img] * 3, -1)).save(T / f"comptoir-{nom}.png")
    g = np.random.default_rng(31)                       # lin : trame fine, fils horizontaux et verticaux irréguliers
    y = np.arange(N)
    fh = 0.5 + 0.5 * np.sin(2 * np.pi * y / 4)[:, None] * (0.6 + 0.4 * bruit(g, 3, aniso=(0, 12.0)))
    fv = 0.5 + 0.5 * np.sin(2 * np.pi * y / 4)[None, :] * (0.6 + 0.4 * bruit(g, 3, aniso=(np.pi / 2, 12.0)))
    ecrire("lin", 1 - 0.018 * fh - 0.018 * fv - 0.006 * bruit(g, 0.7), 0.9)
    g = np.random.default_rng(37)                       # perle : grain doux et quelques paillettes plus claires
    ecrire("perle", 1 - 0.012 * bruit(g, 0.8) - 0.006 * bruit(g, 8), 0.93)
    g = np.random.default_rng(41)                       # bois : veines longues dans le sens x, pores fins
    veines = bruit(g, 2.5, aniso=(np.pi / 2, 18.0))
    ecrire("bois", 1 - 0.035 * (0.5 + 0.5 * np.sin(veines * 3.2)) - 0.012 * bruit(g, 0.6), 0.88)
    g = np.random.default_rng(43)                       # béton : grain, pores sombres épars, légère nappe
    pores = np.clip(bruit(g, 0.9) - 2.6, 0, None)
    ecrire("beton", 1 - 0.016 * bruit(g, 0.7) - 0.10 * pores - 0.010 * bruit(g, 12), 0.84)


if __name__ == "__main__":
    papier()
    comptoir()
    comptoirs()
    for f in ("papier.png", "comptoir.png", "comptoir-lin.png", "comptoir-perle.png", "comptoir-bois.png", "comptoir-beton.png"):
        a = np.asarray(Image.open(T / f).convert("L"), np.float32)
        print(f, a.shape, "moyenne", round(float(a.mean()), 1), "min", int(a.min()))
