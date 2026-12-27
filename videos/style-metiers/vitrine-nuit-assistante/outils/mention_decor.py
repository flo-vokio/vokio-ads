"""Mention « Établissements fictifs » posée sur le décor ? Une image sur deux où elle est visible : capture avec et sans la
mention, contours du décor sous elle. Usage : /root/.pwtest/bin/python outils/mention_decor.py <dossier film-…>"""
import io, json, sys
from pathlib import Path
import numpy as n
from PIL import Image
from playwright.sync_api import sync_playwright
F = Path(sys.argv[1]); s = (F / "minutage.js").read_text(); M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
A_, T_ = M["appel"], M["tel"]
def img(b): return n.asarray(Image.open(io.BytesIO(b)).convert("L")).astype(float)
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu"]); pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.add_init_script("window.__timelines = {};"); pg.goto((F / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    pire = (0, None, 0); k = 0; N = int(M["duree"] * 30)
    for i in range(0, N, 2):
        t = i / 30
        if T_["tel"] - 0.35 < t < T_["sortie"] + T_["descend"] + 0.35 or A_["sortie"] - 0.15 < t < A_["sortie"] + A_["descend"] + 0.35 or t > M["fin"]["eclat"]: continue
        pg.evaluate(f"window.__timelines.main.seek({t}, false); 0")
        top = int(pg.evaluate("parseFloat(document.getElementById('mention').style.top) || 1840")); Z = {"x": 340, "y": top - 6, "width": 400, "height": 50}
        A = img(pg.screenshot(clip=Z)); h = pg.add_style_tag(content="#mention{visibility:hidden !important}"); B = img(pg.screenshot(clip=Z)); h.evaluate("e => e.remove()")
        m = n.abs(A - B) > 40
        if m.sum() < 30: continue
        d = m.copy()
        for ax in (0, 1):
            for sh in range(1, 5): d |= n.roll(m, sh, ax) | n.roll(m, -sh, ax)
        gy, gx = n.gradient(B); fort = (n.hypot(gx, gy) > 12) & d; v = fort.sum() / d.sum(); k += 1
        if v > pire[0]: pire = (round(float(v) * 100, 2), round(t, 2), int(fort.sum()))
    print(f"mention ({k} images, une sur deux) : contours de décor sous la mention, au pire {pire[0]} % (t = {pire[1]} s, {pire[2]} px)")
    nav.close()
