#!/usr/bin/env python3
"""Images fixes de la composition à des instants donnés (contrôle avant rendu), hors runtime HyperFrames.

    /root/.pwtest/bin/python outils/images.py 0 2.9 5.4 …   → images/t-<instant>.png (1080 × 1920)

La timeline est cherchée avec ses rappels (seek(t, false)) : rendu(t) est appelé comme pendant le rendu.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
SORTIE = ICI / "images"
SORTIE.mkdir(exist_ok=True)
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none", "--allow-file-access-from-files"])
    pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((ICI / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=100)
    pg.evaluate("Promise.all([...document.images].map(i => i.decode()))")
    for a in sys.argv[1:]:
        t = float(a)
        pg.evaluate(f"() => {{ window.__timelines.main.seek({t}, false); return 0; }}")
        pg.wait_for_timeout(60)
        f = SORTIE / f"t-{t:05.2f}.png"
        pg.screenshot(path=str(f))
        print(f)
    nav.close()
