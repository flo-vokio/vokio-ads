#!/usr/bin/env python3
"""Planche contact de 8 images clés (livrable) : 4 × 2 vignettes de 360 px, l'instant sous chacune.

    python3 outils/planche.py film.mp4 sortie.png [t1,t2,…]

Lecture image par image par ffmpeg (jamais la vidéo entière en mémoire).
"""
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

INSTANTS = [0.0, 3.8, 7.6, 9.4, 12.0, 14.5, 18.9, 21.9]


def main():
    film, sortie = sys.argv[1], sys.argv[2]
    ts = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else INSTANTS
    W, H, cols = 360, 640, 4
    try:
        police = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    except OSError:
        police = None
    rangs = (len(ts) + cols - 1) // cols
    out = Image.new("RGB", (cols * W + (cols + 1) * 12, rangs * (H + 34) + (rangs + 1) * 12), (232, 228, 218))
    for k, t in enumerate(ts):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", film, "-frames:v", "1",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        im = Image.frombytes("RGB", (1080, 1920), raw).resize((W, H), Image.LANCZOS)
        x, y = 12 + (k % cols) * (W + 12), 12 + (k // cols) * (H + 34 + 12)
        out.paste(im, (x, y))
        ImageDraw.Draw(out).text((x + 4, y + H + 6), f"{t:.2f} s", fill=(38, 32, 25), font=police)
    out.save(sortie)
    print(sortie, out.size)


if __name__ == "__main__":
    main()
