#!/usr/bin/env python3
"""Planches des transitions de « Vitrine de nuit », image par image (±2 images autour de CHAQUE instant de minutage.js).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/transitions.py film.mp4 sortie.png [metier]

Lecture par ffmpeg en flux (select + scale + tile) : jamais la vidéo entière en mémoire. Une rangée par transition,
5 images (-2, -1, 0, +1, +2), vignettes de 216 × 384.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

ICI = Path(__file__).resolve().parent.parent


def instants(metier=None):
    """Tous les instants du minutage (v2 : lus dans minutage.js, pour qu'aucune transition n'échappe à la planche)."""
    import json
    t = (ICI / ("films/" + metier + "/minutage.js" if metier else "minutage.js")).read_text()
    m = json.loads(t[t.index("/*JSON*/") + 8:t.index("/*FIN*/")])
    out = []
    for plan, d in m.items():
        if not isinstance(d, dict):
            continue
        for k, v in d.items():
            if isinstance(v, list):
                out += [(f"{plan}.{k}{i}", x["t"] if isinstance(x, dict) else x) for i, x in enumerate(v)
                        if isinstance(x, (int, float)) or (isinstance(x, dict) and "t" in x)]
            elif isinstance(v, (int, float)) and k not in ("pas", "pas_prenom", "cascade", "de", "a", "monte", "descend", "zoom_d", "w", "n_bascule") and 0 < v < m["duree"]:
                out.append((f"{plan}.{k}", float(v)))
    vus, res = set(), []
    for nom, t in sorted(out, key=lambda x: x[1]):
        if round(t * 30) not in vus:
            vus.add(round(t * 30)); res.append((nom, t))
    return res


INSTANTS = instants(sys.argv[3] if len(sys.argv) > 3 else None)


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
    # planches de 8 transitions (une rangée chacune) : sortie-1.png, sortie-2.png…
    w, h = rangs[0].width, rangs[0].height
    base = sortie[:-4] if sortie.endswith(".png") else sortie
    for k in range(0, len(rangs), 8):
        lot = rangs[k:k + 8]
        planche = Image.new("RGB", (w, len(lot) * h), "white")
        for i, r in enumerate(lot):
            planche.paste(r, (0, i * h))
        f = f"{base}-{k // 8 + 1}.png"
        planche.save(f)
        print(f, planche.size)


if __name__ == "__main__":
    main()
