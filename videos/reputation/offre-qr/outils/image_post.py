#!/usr/bin/env python3
"""Image fixe 1080 × 1350 (post) : l'accroche du film (l'affiche réelle sur le comptoir, la suspension, « Votre QR code
d'avis Google. Gratuit. »), recadrée de y 255 à 1605 ; la mention « Établissement fictif » remonte dans le cadre (y 1566, sur la face du comptoir).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/reputation/offre-qr/outils/image_post.py <sortie.png>
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ICI = Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"]); pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((ICI / "film-publicite" / "index.html").as_uri()); pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    pg.evaluate("window.__timelines.main.seek(1.2, false); 0")
    pg.add_style_tag(content="#mention{top:1566px !important}")
    pg.screenshot(path=sys.argv[1], clip={"x": 0, "y": 255, "width": 1080, "height": 1350}); nav.close()
print("ok", sys.argv[1])
