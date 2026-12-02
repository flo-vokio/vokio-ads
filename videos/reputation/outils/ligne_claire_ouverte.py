#!/usr/bin/env python3
"""Liste du bilan du film n° 1 avec Claire en tête, « Lien ouvert » (audit du 02/12/2026 : à 11 s Claire est dans la
liste, « Part à 12:42 » ; à 23 s, « Vous, vous n'avez rien fait de plus », elle avait disparu).

    python3 /opt/vokio-ads/videos/reputation/outils/ligne_claire_ouverte.py      # écrit assets/captures/liste-bilan-net.png (9:16)
                                                                                 # et liste-bilan-5-net.png (16:9), copiés dans contents/ et contents-16x9/

Aucune nouvelle capture (refilmer demande l'espace de démo en prod) : la ligne est MONTÉE au pixel près à partir des
vraies captures de app.vokio.fr, dans la même police et le même rendu :
  - ligne de Sophie (liste-avant-net.png) : fond, séparateur, pastille « LIEN OUVERT » ;
  - « Claire · · 78 » : ligne de Claire (ligne-claire-net.png), à la place de « Sophie · · 12 » ;
  - « Envoyé » (Sophie) + « à 12:42 » (Claire, « Part à 12:42 ») : l'app écrit « Envoyé à 12:42 » pour un envoi du jour
    (AvisSaisie.tsx : `Envoyé ${court(...)}`, « aujourd'hui » retiré dans la liste).
Puis les lignes de lignes-suite-net.png (sans le coin arrondi du haut de carte) : Sophie, Léa, Nadia en 9:16 (4 lignes,
comme la liste du plan 2 recalée le 02/12), Sophie, Léa, Nadia, Emma en 16:9 (liste-bilan-5-net.png, 5 lignes).
"""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

ICI = Path(__file__).resolve().parent.parent
CAP = ICI / "assets" / "captures"
FOND = np.array([244, 241, 232])
PAS = 183                     # hauteur d'une ligne à pastille (180 px + séparateur de 3 px) ; ligne de Claire : 207


def encre(a, y0, y1, x0, x1):
    """Masque des colonnes / rangées où le texte s'écarte du fond, dans la boîte donnée."""
    z = np.abs(a[y0:y1, x0:x1] - FOND).sum(axis=2) > 24
    return z


def boite(a, y0, y1, x0, x1):
    z = encre(a, y0, y1, x0, x1)
    ys, xs = np.where(z)
    return x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1


def mots(a, y0, y1, x0, x1, ecart=10):
    """Découpe une ligne de texte en mots : suites de colonnes encrées séparées d'au moins `ecart` px de fond."""
    cols = encre(a, y0, y1, x0, x1).any(axis=0)
    res, debut, vide = [], None, 0
    for i, c in enumerate(cols):
        if c:
            if debut is None:
                debut = i
            vide = 0
            fin = i
        elif debut is not None:
            vide += 1
            if vide >= ecart:
                res.append((x0 + debut, x0 + fin + 1))
                debut = None
    if debut is not None:
        res.append((x0 + debut, x0 + fin + 1))
    return res


def main():
    avant = np.asarray(Image.open(CAP / "liste-avant-net.png").convert("RGB")).astype(int)
    claire = np.asarray(Image.open(CAP / "ligne-claire-net.png").convert("RGB")).astype(int)
    ligne = avant[:PAS].copy()                                   # ligne de Sophie
    G = 560                                                      # texte à gauche de x 560, pastille à droite
    # les deux lignes de texte de chaque capture (nom, puis sous-titre)
    def lignes(a, h):
        r = encre(a, 8, h, 30, G).any(axis=1)             # les 8 premières rangées : coin clair de la carte
        ys = np.where(r)[0] + 8
        coupe = ys[np.argmax(np.diff(ys) > 4)]                   # premier trou entre les deux lignes
        return (ys.min(), coupe + 1), (ys[ys > coupe].min(), ys.max() + 1)
    (s1, s2), (c1, c2) = lignes(ligne, 178), lignes(claire, 203)
    print("Sophie : nom", s1, "sous-titre", s2, "· Claire : nom", c1, "sous-titre", c2)
    # mots du sous-titre : Sophie « Envoyé | hier | à | 18:40 », Claire « Part | à | 12:42 »
    ms, mc = mots(ligne, *s2, 30, G), mots(claire, *c2, 30, G)
    assert len(ms) == 4 and len(mc) == 3, (ms, mc)
    # 1) on efface tout le texte de gauche de la ligne de Sophie
    nx0, ny0, nx1, ny1 = boite(ligne, s1[0], s2[1], 30, G)
    ligne[ny0 - 2:ny1 + 2, nx0 - 2:nx1 + 2] = FOND
    # 2) « Claire · · 78 » : calé sur le haut des ascendantes de « Sophie » (l et h ont la même hauteur), même x de départ
    cx0, cy0, cx1, cy1 = boite(claire, *c1, 30, G)
    sx0, sy0, _, _ = boite(avant[:PAS], *s1, 30, G)
    ligne[sy0:sy0 + (cy1 - cy0), sx0:sx0 + (cx1 - cx0)] = claire[cy0:cy1, cx0:cx1]
    # 3) « Envoyé » de Sophie, à sa place
    ex0, ex1 = ms[0]
    ligne[s2[0]:s2[1], ex0:ex1] = avant[s2[0]:s2[1], ex0:ex1]
    # 4) « à 12:42 » de Claire, posé là où commençait « hier », calé verticalement sur le « à » (même glyphe des deux côtés)
    ya_s = boite(avant[:PAS], *s2, *ms[2])[1]
    ya_c = boite(claire, *c2, *mc[1])[1]
    dy = ya_s - ya_c
    hx0 = ms[1][0]
    bx0, bx1 = mc[1][0], mc[2][1]
    by0, by1 = c2[0] - 2, c2[1] + 2
    morceau = claire[by0:by1, bx0:bx1]
    ligne[by0 + dy:by1 + dy, hx0:hx0 + (bx1 - bx0)] = morceau
    suite = np.asarray(Image.open(CAP / "lignes-suite-net.png").convert("RGB")).astype(int)   # mêmes lignes, sans le coin du haut
    # 9:16 : 4 lignes (la liste du plan 2 y montre Claire + 3 lignes, pour tenir au-dessus de y 1248)
    # 16:9 : 5 lignes (la liste du plan 2 y montre Claire + les 4 lignes, Emma comprise)
    for nom, bas, films in (("liste-bilan-net.png", 546, ("contents",)), ("liste-bilan-5-net.png", 729, ("contents-16x9",))):
        bilan = np.concatenate([ligne, suite[:bas]], axis=0).clip(0, 255).astype(np.uint8)
        out = CAP / nom
        Image.fromarray(bilan).save(out)
        print("écrit", out, bilan.shape)
        for film in films:
            d = ICI / film / "assets" / "captures"
            d.mkdir(parents=True, exist_ok=True)
            shutil.copy2(out, d / out.name)
            print("copié dans", d)


if __name__ == "__main__":
    main()
