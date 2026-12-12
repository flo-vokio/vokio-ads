#!/usr/bin/env python3
"""Émergence de chaque bruitage : crête du bruitage (son/bruitages.wav, 0 à +0,15 s) contre le niveau efficace de la
musique (son/musique.wav, ± 0,15 s), en dB, pour chaque instant de son/journal-sons.json. > 0 : le bruitage dépasse.

    python3 outils/emergence.py <métier>
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
import labo  # noqa: E402

ICI = Path(__file__).resolve().parent.parent / "son" / sys.argv[1]
SR = labo.SR
b = np.abs(labo.lire(ICI / "bruitages.wav")).max(axis=1)
m = labo.lire(ICI / "musique.wav").mean(axis=1)
par = defaultdict(list)
for t, g in json.loads((ICI / "journal-sons.json").read_text()):
    i = int(t * SR)
    crete = b[i:i + int(0.15 * SR)].max()
    z = m[max(0, i - int(0.15 * SR)):i + int(0.15 * SR)]
    par[g].append(20 * np.log10(crete + 1e-9) - 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))
for g, v in sorted(par.items()):
    print(f"{g:8s} n={len(v):2d}  émergence min {min(v):+5.1f} dB  moyenne {np.mean(v):+5.1f} dB")
