#!/usr/bin/env python3
"""Planche de contrôle des objets de papier, chacun SEUL et en grand (règle du brief : vérifier chaque objet hors
contexte avant de le garder).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/nature-morte/outils/apercu_objets.py <sortie.png>
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import objets as O  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
cases = []
for m, p in O.POSTES.items():
    for h in p["apercu"]:
        cases.append(f'<div class="case"><p>{m}</p><div class="pose">{h}</div></div>')
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"Ticket";font-weight:700;src:url("assets/fonts/DejaVuSansMono-Bold.ttf")}}
body{{margin:0;background:#F4F1E8;font-family:sans-serif;display:flex;flex-wrap:wrap;width:2400px}}
.case{{width:580px;height:700px;margin:10px;background:#F4F1E8 url(assets/textures/comptoir.png);position:relative;overflow:hidden}}
.case p{{position:absolute;left:10px;top:4px;margin:0;color:#999;font-size:20px}}
.pose{{position:absolute;inset:40px 10px 10px;display:flex;align-items:center;justify-content:center}}
.pose .obj{{position:relative!important;left:0!important;top:0!important;filter:drop-shadow(3px 5px 6px rgba(38,32,25,.22));max-width:560px}}
.pose svg{{max-width:540px;height:auto;overflow:visible}}
.c{{filter:drop-shadow(0 1.5px 1.2px rgba(38,32,25,.26))}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><pattern id="tex-papier" patternUnits="userSpaceOnUse" width="512" height="512"><image href="assets/textures/papier.png" width="512" height="512"/></pattern></defs></svg>
{''.join(cases)}</body></html>"""
(ICI / "_apercu.html").write_text(html)
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu"])
    pg = nav.new_page(viewport={"width": 2400, "height": 800})
    pg.goto(f"file://{ICI / '_apercu.html'}")
    pg.wait_for_timeout(600)
    pg.screenshot(path=sys.argv[1], full_page=True)
    nav.close()
(ICI / "_apercu.html").unlink()
print(sys.argv[1], len(cases), "objets")
