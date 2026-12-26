#!/usr/bin/env python3
"""Aperçu rapide (sans rendu MP4) : quelques images de la composition à des instants donnés, en planche.

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/apercu.py <sortie.png> t1 t2 …

Charge film/index.html dans Chromium (fichier local, aucune requête sortante), attend les polices, puis pour chaque
instant : timeline.seek(t) (la composition est une fonction pure du temps) et capture 1080 × 1920 réduite au quart.
Option --plein : images pleine taille (sortie-<t>.png) en plus de la planche.
"""
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
plein = "--plein" in sys.argv
sortie, instants = Path(args[0]), [float(x) for x in args[1:]]
ims = []
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
    pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.add_init_script("window.__timelines = {}; window.addEventListener(\"unhandledrejection\", e => console.error(\"rejet : \" + (e.reason && e.reason.stack || e.reason)));")
    erreurs = []
    pg.on("pageerror", lambda e: erreurs.append(str(e)))
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import chemins as C
    pg.goto((C.FILM / "index.html").as_uri())
    pg.on("console", lambda m: m.type == "error" and erreurs.append(m.text))
    try:
        pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    except Exception:
        sys.exit(f"composition non construite : {erreurs}")
    for t in instants:
        pg.evaluate(f"window.__timelines.main.seek({t}, false); 0")   # ne rien renvoyer : sérialiser la timeline bloque
        f = sortie.with_name(f"{sortie.stem}-{t:05.2f}.png")
        pg.screenshot(path=str(f))
        im = Image.open(f).convert("RGB")
        ims.append(im.resize((270, 480)))
        if not plein:
            f.unlink()
    nav.close()
    if erreurs:
        print("ERREURS :", erreurs)
n = len(ims); col = min(n, 8); lig = (n + col - 1) // col
S = Image.new("RGB", (col * 274, lig * 484), (10, 11, 20))
for i, im in enumerate(ims):
    S.paste(im, ((i % col) * 274, (i // col) * 484))
S.save(sortie)
print("ok", sortie)
