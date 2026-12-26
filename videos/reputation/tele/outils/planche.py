#!/usr/bin/env python3
"""Planche d'images d'un projet, sans rendu : /root/.pwtest/bin/python outils/planche.py <voix> sortie.png [t1 t2 …]"""
import json, os, sys
from io import BytesIO
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); v, out = sys.argv[1:3]
P = os.path.join(ICI, "projets", v); T = json.load(open(P + "/instants.json"))
ts = [float(x) for x in sys.argv[3:]] or [0, T["chunks"][1]["b"], T["chunks"][3]["b"], T["tele"] + .7, T["eteint"] - .1, T["eteint"] + .12, T["fiches"] - .15, T["n240"] + .4, T["toi"] + .35,
     T["chunks"][10]["b"], T["tel"] - .15, T["toucher"] - .1, T["etoiles"] + .9, T["seul"] + 1.5, T["micro"] - .2, T["micro"] + .4, T["fin"] + .9, T["duree"] - .3]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920}); er = []
    pg.on("pageerror", lambda e: er.append(str(e))); pg.goto("file://" + P + "/index.html"); pg.wait_for_function("window.__timelines&&document.fonts.status=='loaded'")
    im = []
    for t in ts:
        pg.evaluate("""t=>{window.__timelines.main.seek(t);document.querySelectorAll('.clip').forEach(c=>{const a=+c.dataset.start,d=+c.dataset.duration;c.style.visibility=t>=a&&t<a+d?'visible':'hidden'})}""", t)
        pg.wait_for_timeout(60); i = Image.open(BytesIO(pg.screenshot())).convert("RGB").resize((324, 576)); ImageDraw.Draw(i).text((6, 560), f"{t:.2f}", fill="red"); im.append(i)
    b.close()
n = 6; W = Image.new("RGB", (n * 330, -(-len(im) // n) * 582), "#888")
for k, i in enumerate(im): W.paste(i, (k % n * 330, k // n * 582))
W.save(out); print(len(im), "images", er)
