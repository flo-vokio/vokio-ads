"""Usage : /root/.pwtest/bin/python outils/texte_decor.py <dossier film-…> [index.html]
Texte posé sur le décor ? Pour chaque image de chaque phrase : capture avec et sans les textes (même instant), masque
du texte = écart, puis force des contours du décor SOUS le texte (gradient de l'image sans texte). Mur nu, ciel, halo :
contours faibles ; néon, enseigne, étagère, cadre : contours forts."""
import io, json, sys
from pathlib import Path
import numpy as n
from PIL import Image
from playwright.sync_api import sync_playwright
F = Path(sys.argv[1]); s = (F / "minutage.js").read_text(); M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
ZONE = {"x": 100, "y": 250, "width": 880, "height": 330}
fen = [("accroche", 0.0, M["accroche"]["sortie"] + 0.35, "#acc"), ("décroche", M["retour"]["legende"], M["retour"]["legende_sortie"] + 0.35, "#ravies")]
fen += [(f"sous-titre {k+1}", d["t"], d["sortie"] + 0.35, f"#dlg{k}") for k, d in enumerate(M["dialogue"])]
fen += [("lendemain", M["resultat"]["legende"], M["resultat"]["sortie"] + 0.35, "#res")]
CACHE = "#acc,#ravies,#dlg0,#dlg1,#dlg2,#res,#mention{visibility:hidden !important}"
def img(b): return n.asarray(Image.open(io.BytesIO(b)).convert("L")).astype(float)
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"]); pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.add_init_script("window.__timelines = {};"); pg.goto((F / (sys.argv[2] if len(sys.argv) > 2 else "index.html")).as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    pg.add_style_tag(content="#mention{visibility:hidden !important}")
    for nom, a, b, sel in fen:
        pire = (0, None, 0); k = 0; t = a
        while t <= b + 1e-6:
            pg.evaluate(f"window.__timelines.main.seek({t}, false); 0")
            A = img(pg.screenshot(clip=ZONE)); h = pg.add_style_tag(content=CACHE)
            B = img(pg.screenshot(clip=ZONE)); h.evaluate("e => e.remove()")
            m = n.abs(A - B) > 40
            if m.sum() > 50:
                d = m.copy()
                for ax in (0, 1):
                    for sh in range(1, 7): d |= n.roll(m, sh, ax) | n.roll(m, -sh, ax)
                gy, gx = n.gradient(B); g = n.hypot(gx, gy)
                fort = (g > 12) & d                     # contours du décor sous le texte (ou à 6 px)
                v = fort.sum() / d.sum()
                if v > pire[0]: pire = (round(float(v) * 100, 2), round(t, 2), int(fort.sum()))
            k += 1; t = a + k / 30
        print(f"{nom:<12} {a:6.2f}-{b:6.2f} s ({k} images) : contours de décor sous le texte, au pire {pire[0]} % de la zone du texte (t = {pire[1]} s, {pire[2]} px)")
    nav.close()
