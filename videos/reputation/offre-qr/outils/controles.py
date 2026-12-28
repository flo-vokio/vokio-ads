#!/usr/bin/env python3
"""Contrôles de l'offre QR code sur un MP4 rendu et sur sa composition :
  1. le QR code se lit (OpenCV, local) sur des images du MP4, à pleine taille et au recadrage iPhone (100 px rognés de
     chaque côté), et il encode bien https://vokio.fr/avis/qr-code/ ;
  2. texte posé sur le décor ? capture avec et sans les textes au même instant, contours du décor sous le texte ;
  3. la mention « Établissement fictif » : contraste à chaque image où elle est visible, et décor sous elle ;
  4. durées lisibles (pixels du texte présents ≥ 90 %) et emprise des textes (x, y).

    /root/.pwtest/bin/python outils/controles.py <commentaire|publicite> <film.mp4> <python-avec-opencv>
"""
import io, json, subprocess, sys
from pathlib import Path
import numpy as n
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
fin, mp4, pyqr = sys.argv[1], sys.argv[2], sys.argv[3]
M = json.loads((ICI / "minutage.json").read_text()); D = M["duree"]; FPS = 30
def image(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", mp4, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return n.frombuffer(r, n.uint8).reshape(1920, 1080, 3)
res = {"film": mp4}
# 1. le QR code
tmp = Path("/dev/shm/qr-controle"); tmp.mkdir(exist_ok=True); lus = []
instants = [0.0, 1.0, 2.0, 3.6, 4.0, 8.0, 10.0] + ([12.6, 14.5] if fin == "commentaire" else [])
for t in instants:
    a = image(t)
    for nom, im in (("plein", a), ("iphone", a[:, 100:980])):
        f = tmp / f"{fin}-{t:05.2f}-{nom}.png"; Image.fromarray(im).save(f)
        v = subprocess.run([pyqr, "-c", f"import cv2,sys;i=cv2.imread(sys.argv[1]);d=cv2.QRCodeDetector();v,_,_=d.detectAndDecode(i);print(v)", str(f)], capture_output=True, text=True).stdout.strip()
        lus.append((t, nom, v))
res["qr"] = lus
# 2-4 sur la composition
TXT = {"accroche": ("#acc", 0.0, M["acc_sortie"] + 0.35), "sans inscription": ("#arg1", M["arg1"], M["arg1_sortie"] + 0.35),
       "il n'expire jamais": ("#arg2", M["arg2"], M["arg2_sortie"] + 0.35)}
if fin == "commentaire": TXT["commentez QR"] = ("#com-txt", M["com_txt"], D)
else: TXT["carte de fin"] = ("#fin", M["mot"], D)
CACHE = "#acc,#arg1,#arg2,#com-txt,#fin,#mention{visibility:hidden !important}"
def cap(pg, clip=None):
    return n.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip) if clip else pg.screenshot())).convert("RGB")).astype(int)
def lin(c):
    c = c / 255.0; return n.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def L(a): l = lin(a); return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"]); pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((ICI / f"film-{fin}" / "index.html").as_uri()); pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    seek = lambda t: pg.evaluate(f"window.__timelines.main.seek({t}, false); 0")
    decor, lisible, emprise = {}, {}, {}
    for nom, (sel, a, b) in TXT.items():
        pire = (0.0, None); pres = []; ref = None; tref = -99; k = 0
        while a + k / FPS <= b:
            t = a + k / FPS; seek(t); A = cap(pg); h = pg.add_style_tag(content=sel + "{visibility:hidden !important}"); B = cap(pg); h.evaluate("e => e.remove()")
            m = n.abs(A - B).max(-1) > 40
            if m.sum() > 50:
                if ref is None or abs(t - (a + b) / 2) < abs(tref - (a + b) / 2): ref, tref = m, t   # le texte au milieu de sa présence
                d = m.copy()
                for ax in (0, 1):
                    for sh in range(1, 7): d |= n.roll(m, sh, ax) | n.roll(m, -sh, ax)
                g = n.hypot(*n.gradient(B.mean(-1))); v = float(((g > 12) & d).sum() / d.sum())
                if v > pire[0]: pire = (round(v * 100, 2), round(t, 2))
            pres.append((t, m)); k += 1
        decor[nom] = pire
        ys, xs = n.where(ref); emprise[nom] = (int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()))
        dl = m0 = None
        def dilate(x):
            y = x.copy()
            for ax in (0, 1):
                for sh in (1, 2, 3): y |= n.roll(x, sh, ax) | n.roll(x, -sh, ax)
            return y
        ok = [t for t, m in pres if (dilate(m) & ref).sum() >= 0.9 * ref.sum()]   # 3 px de tolérance (la carte respire)
        lisible[nom] = (round(min(ok), 2), round(max(ok) + 1 / FPS, 2), round(len(ok) / FPS, 2)) if ok else None
    # la mention
    ment = []; k = 0
    while k / FPS < D:
        t = k / FPS; k += 2; seek(t)
        op = float(pg.evaluate("getComputedStyle(document.getElementById('mention')).opacity"))
        if op < 0.99: continue
        Z = {"x": 340, "y": 1834, "width": 400, "height": 50}
        A = cap(pg, Z); h = pg.add_style_tag(content="#mention{visibility:hidden !important}"); B = cap(pg, Z); h.evaluate("e => e.remove()")
        m = n.abs(A - B).max(-1) > 40
        if m.sum() < 30: continue
        lt = L(A)[m]; lb = n.median(L(B)); txt = n.percentile(lt, 90) if lt.mean() > lb else n.percentile(lt, 10)
        c = (max(txt, lb) + 0.05) / (min(txt, lb) + 0.05)
        d = m.copy()
        for ax in (0, 1):
            for sh in range(1, 5): d |= n.roll(m, sh, ax) | n.roll(m, -sh, ax)
        g = n.hypot(*n.gradient(B.mean(-1))); ment.append((round(t, 2), round(float(c), 2), round(float(((g > 12) & d).sum() / d.sum()) * 100, 2)))
    nav.close()
res.update({"decor_sous_texte_pct": decor, "lisible": lisible, "emprise": emprise,
            "mention": {"images": len(ment), "contraste_min": min(c for _, c, _ in ment), "decor_max_pct": max(v for _, _, v in ment)}})
print(json.dumps(res, ensure_ascii=False, indent=1))
(ICI / f"controles-{fin}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
