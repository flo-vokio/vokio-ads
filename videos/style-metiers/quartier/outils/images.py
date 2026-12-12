#!/usr/bin/env python3
"""Images fixes d'un dossier de rendu à des instants donnés (contrôle avant rendu), hors runtime HyperFrames.

    /root/.pwtest/bin/python outils/images.py /dev/shm/quartier-<métier> 0 2.9 5.4 …   → <dossier>/images/t-<instant>.png

La timeline est cherchée avec ses rappels (seek(t, false)) : rendu(t) est appelé comme pendant le rendu.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

D = Path(sys.argv[1])
SORTIE = D / "images"
SORTIE.mkdir(exist_ok=True)
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none", "--allow-file-access-from-files"])
    pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.on("pageerror", lambda e: print("erreur de la page :", e))
    pg.goto((D / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=100, timeout=20000)
    pg.evaluate("Promise.all([...document.images].map(i => i.decode()))")
    for a in sys.argv[2:]:
        t = float(a)
        pg.evaluate(f"() => {{ window.__timelines.main.seek({t}, false); return 0; }}")
        pg.wait_for_timeout(60)
        f = SORTIE / f"t-{t:05.2f}.png"
        pg.screenshot(path=str(f))
        print(f)
    nav.close()
