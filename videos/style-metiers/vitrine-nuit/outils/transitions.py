#!/usr/bin/env python3
"""Planche des transitions de « Vitrine de nuit », image par image (±2 images autour de chaque instant du minutage).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/transitions.py film.mp4 sortie.png

Lecture par ffmpeg en flux (select + scale + tile) : jamais la vidéo entière en mémoire. Une rangée par transition,
5 images (-2, -1, 0, +1, +2), vignettes de 216 × 384.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

INSTANTS = [("accroche sort", 1.62), ("panoramique", 1.88), ("voisine sort", 3.05), ("devinez", 3.3), ("retour", 3.95),
            ("lampe éteinte", 5.3), ("vitre", 5.92), ("vers le comptoir", 6.75), ("carte", 7.12), ("note", 9.0),
            ("carte sort", 9.45), ("recul", 9.6), ("loquet", 10.28), ("plafonnier", 10.72), ("enseigne", 10.84),
            ("iPhone", 10.95), ("SMS", 11.65), ("toucher", 14.4), ("page", 14.7), ("iPhone sort", 16.15), ("net", 16.3),
            ("résultat sort", 18.5), ("éclat", 19.05), ("ivoire", 19.3), ("point", 19.85)]


def main():
    film, sortie = sys.argv[1], sys.argv[2]
    rangs = []
    with tempfile.TemporaryDirectory() as tmp:
        for k, (nom, t) in enumerate(INSTANTS):
            f0 = round(t * 30)
            idx = [max(0, f0 + d) for d in (-2, -1, 0, 1, 2)]
            expr = "+".join(f"eq(n\\,{i})" for i in idx)
            out = Path(tmp) / f"r{k}.png"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-i", film, "-vf",
                            f"select='{expr}',scale=216:384,tile=5x1", "-frames:v", "1", "-vsync", "0", str(out)], check=True)
            im = Image.open(out).convert("RGB")
            bande = Image.new("RGB", (im.width, im.height + 26), "white")
            bande.paste(im, (0, 26))
            ImageDraw.Draw(bande).text((6, 6), f"{nom} · {t:.2f} s · images {idx[0]}-{idx[-1]}", fill=(0, 0, 0))
            rangs.append(bande)
    # deux colonnes de rangées
    col = (len(rangs) + 1) // 2
    w, h = rangs[0].width, rangs[0].height
    planche = Image.new("RGB", (2 * w + 20, col * h), "white")
    for k, r in enumerate(rangs):
        planche.paste(r, ((k // col) * (w + 20), (k % col) * h))
    planche.save(sortie)
    print(sortie, planche.size)


if __name__ == "__main__":
    main()
