#!/usr/bin/env python3
"""Bande d'images successives d'un rendu, recadrées sur une zone, pour juger un mouvement image par image.

    python3 outils/bande.py film.mp4 sortie.png DEBUT FIN [PAS_IMAGES] [x,y,l,h] [colonnes]

Exemple : python3 outils/bande.py /dev/shm/muet.mp4 /dev/shm/b.png 0.9 1.8 2 0,500,1080,500 6
Lecture image par image par ffmpeg (jamais la vidéo entière en mémoire). Le numéro d'image et l'instant sont écrits
sous chaque vignette.
"""
import subprocess
import sys

from PIL import Image, ImageDraw


def main():
    film, sortie, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    pas = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    x, y, l, h = (int(v) for v in sys.argv[6].split(",")) if len(sys.argv) > 6 else (0, 0, 1080, 1920)
    cols = int(sys.argv[7]) if len(sys.argv) > 7 else 6
    images = list(range(round(t0 * 30), round(t1 * 30) + 1, pas))
    larg = min(l, 1080 // cols * 2)
    k = larg / l
    vs = []
    for n in images:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", film, "-vf", f"select=eq(n\\,{n}),crop={l}:{h}:{x}:{y}",
                              "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        im = Image.frombytes("RGB", (l, h), raw).resize((larg, int(h * k)))
        c = Image.new("RGB", (larg, int(h * k) + 22), "white")
        c.paste(im, (0, 0))
        ImageDraw.Draw(c).text((4, int(h * k) + 4), f"{n} · {n / 30:.3f}s", fill=(0, 0, 0))
        vs.append(c)
    rangs = (len(vs) + cols - 1) // cols
    W, H = vs[0].size
    out = Image.new("RGB", (W * cols + 4 * (cols - 1), H * rangs + 4 * (rangs - 1)), (200, 200, 200))
    for i, v in enumerate(vs):
        out.paste(v, ((i % cols) * (W + 4), (i // cols) * (H + 4)))
    out.save(sortie)
    print(sortie, out.size, len(vs), "images")


if __name__ == "__main__":
    main()
