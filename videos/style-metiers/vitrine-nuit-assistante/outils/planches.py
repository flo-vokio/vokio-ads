#!/usr/bin/env python3
"""Planches de contrôle du film rendu (« Vitrine de nuit · assistante », garage).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/planches.py <film.mp4>

- images/zones.png : instants clés, zone sûre Reels + TikTok tracée (reputation/outils/planche_zones.py) ;
- images/vue-iphone.png : les mêmes instants recadrés 884 × 1920 (x 98-982 : ce que montre un iPhone en plein écran,
  ~100 px rognés de chaque côté), avec les repères x 150 et x 930 de la règle de cadrage en pointillé ;
- images/contact.png et <livraison>/garage-planche.png : une image toutes les 0,5 s (planche contact).
Lecture image par image par ffmpeg (jamais la vidéo entière en mémoire).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chemins as C  # noqa: E402  (métier : VNA_METIER)

ICI = Path(__file__).resolve().parent.parent
OUT = Path("/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante")


def image(film, t, crop=None, w=None, h=None):
    vf = (f"crop={crop}," if crop else "") + (f"scale={w}:{h}" if w else "null")
    W, H = (w, h) if w else (1080, 1920)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", film, "-frames:v", "1", "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(H, W, 3))


def instants(M):
    v, r, c, so, T, R, F = (M[k] for k in ("voisine", "retour", "comptoir", "sortie", "tel", "resultat", "fin"))
    D = M["dialogue"]
    return [("accroche (l'appel)", 0.4), ("décroche", r["legende"] + 0.9), ("sous-titre 1", D[0]["t"] + 1.0), ("sous-titre 2", D[1]["t"] + 1.0),
            ("bloc posé", c["pose"] + 0.8), ("sous-titre 3", D[2]["t"] + 1.0), ("SMS", T["tel"] + 2.5),
            ("08:00", R["legende"] + 1.2), (("rideau", R["rideau_fin"]) if C.G else ("iPhone sorti, jour net", T["net"] + 0.45)), ("fin", M["duree"] - 0.3)]


def main(film):
    s = (C.FILM / "minutage.js").read_text()
    M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    I = instants(M)
    d = C.IMAGES; d.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "/opt/vokio-ads/videos/reputation/outils/planche_zones.py", str(d / "zones.png"), film,
                    ",".join(f"{t:.2f}" for _, t in I)], check=True, capture_output=True)
    # vue iPhone plein écran
    w, h = 300, 652
    S = Image.new("RGB", (5 * (w + 8), 2 * (h + 26)), "white"); D = ImageDraw.Draw(S)
    for k, (nom, t) in enumerate(I):
        im = image(film, t, "884:1920:98:0", w, h)
        dd = ImageDraw.Draw(im)
        for x in ((150 - 98) * w / 884, (930 - 98) * w / 884):
            for y in range(0, h, 10):
                dd.line([(x, y), (x, y + 5)], fill=(230, 30, 30), width=1)
        x0, y0 = (k % 5) * (w + 8), (k // 5) * (h + 26)
        S.paste(im, (x0, y0 + 22)); D.text((x0 + 3, y0 + 5), f"{nom} · {t:.2f} s · vue iPhone 884 px", fill="black")
    S.save(d / "vue-iphone.png")
    # planche contact (2 images par seconde)
    n = int(M["duree"] * 2)
    CT = Image.new("RGB", (10 * 184, ((n + 9) // 10) * 330), (10, 11, 20)); D = ImageDraw.Draw(CT)
    for k in range(n):
        t = 0.25 + 0.5 * k
        im = image(film, t, None, 180, 320)
        CT.paste(im, ((k % 10) * 184, (k // 10) * 330)); D.text(((k % 10) * 184 + 3, (k // 10) * 330 + 320), f"{t:.2f}", fill=(200, 200, 200))
    CT.save(d / "contact.png")
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(d / "contact.png", C.PLANCHE)
    print("ok", d / "zones.png", d / "vue-iphone.png", d / "contact.png")


if __name__ == "__main__":
    main(sys.argv[1])
