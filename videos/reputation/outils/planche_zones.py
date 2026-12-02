#!/usr/bin/env python3
"""Planche d'images 9:16 avec la zone de sécurité commune Reels + TikTok tracée en rouge (02/12/2026).

    python3 /opt/vokio-ads/videos/reputation/outils/planche_zones.py sortie.png img1.png img2.png …   (PNG 1080×1920)
    python3 /opt/vokio-ads/videos/reputation/outils/planche_zones.py sortie.png film.mp4 0,1.5,4.2 …  (images tirées du MP4)

Zone sûre : x 100-940 (TikTok 100 à gauche, 140 à droite ; Meta 65), y 270-1248 (Meta 14 % en haut, 35 % en bas ;
TikTok 250 / 660). Vignettes de 360 px de large, 5 par rangée, l'instant écrit sous chacune. Lecture des MP4 par
ffmpeg image par image (jamais la vidéo entière en mémoire).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

W = 360
Z = (100, 270, 940, 1248)


def vignette(img, legende):
    im = img.convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle(Z, outline=(230, 30, 30), width=5)
    im = im.resize((W, W * 16 // 9))
    out = Image.new("RGB", (W, W * 16 // 9 + 34), "white")
    out.paste(im, (0, 0))
    ImageDraw.Draw(out).text((8, W * 16 // 9 + 8), legende, fill=(0, 0, 0))
    return out


def main():
    sortie, *args = sys.argv[1:]
    vs = []
    if args and args[0].endswith(".mp4"):
        mp4, instants = args[0], [float(t) for t in args[1].split(",")]
        with tempfile.TemporaryDirectory() as tmp:
            for t in instants:
                p = Path(tmp) / f"{t}.png"
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", mp4, "-frames:v", "1", str(p)], check=True)
                vs.append(vignette(Image.open(p), f"{t:.2f} s"))
    else:
        vs = [vignette(Image.open(a), Path(a).stem) for a in args]
    n = 5
    rang = (len(vs) + n - 1) // n
    planche = Image.new("RGB", (W * min(n, len(vs)) + 6 * (n - 1), rang * (vs[0].height + 6)), (200, 200, 200))
    for k, v in enumerate(vs):
        planche.paste(v, ((k % n) * (W + 6), (k // n) * (v.height + 6)))
    planche.save(sortie)
    print(sortie, planche.size)


if __name__ == "__main__":
    main()
