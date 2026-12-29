#!/usr/bin/env python3
"""Image 9:16 (1080 × 1920) de l'offre QR pour les Reels sponsorisés : même visuel que image_post.py, l'essentiel dans la
zone sûre (y 270-1270), rien d'utile sous les boutons de Meta.

    /root/.pwtest/bin/python outils/image_reels.py <sortie.png>
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ICI = Path(__file__).resolve().parent.parent
S, FY = 0.70, 974          # affiche de y 672 à 1264
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"]); pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((ICI / "film-publicite" / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    pg.evaluate("window.__timelines.main.seek(0, false); 0")
    pg.evaluate(f"document.getElementById('monde').style.transform = 'translate({540 - 540 * S}px,{960 - FY * S}px) scale({S})'; 0")
    pg.wait_for_timeout(300); pg.screenshot(path=sys.argv[1]); nav.close()
print("ok", sys.argv[1])
