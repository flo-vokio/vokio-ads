#!/usr/bin/env python3
"""Aperçu (sans rendu MP4) : images de la composition à des instants donnés, en planche.

    /root/.pwtest/bin/python /opt/vokio-ads/videos/reputation/offre-qr/outils/apercu.py <film-…> <sortie.png> t1 t2 … [--plein]
"""
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]; plein = "--plein" in sys.argv
film, sortie, instants = ICI / args[0], Path(args[1]), [float(x) for x in args[2:]]
ims = []
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
    pg = nav.new_page(viewport={"width": 1080, "height": 1920}); err = []
    pg.on("pageerror", lambda e: err.append(str(e)))
    pg.goto((film / "index.html").as_uri())
    try:
        pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    except Exception:
        sys.exit(f"composition non construite : {err}")
    for t in instants:
        pg.evaluate(f"window.__timelines.main.seek({t}, false); 0")
        f = sortie.with_name(f"{sortie.stem}-{t:05.2f}.png"); pg.screenshot(path=str(f))
        ims.append(Image.open(f).convert("RGB").resize((270, 480)))
        if not plein: f.unlink()
    nav.close()
    if err: print("ERREURS :", err)
n = len(ims); col = min(n, 8); lig = (n + col - 1) // col
S = Image.new("RGB", (col * 274, lig * 484), (10, 11, 20))
for i, im in enumerate(ims): S.paste(im, ((i % col) * 274, (i // col) * 484))
S.save(sortie); print("ok", sortie)
