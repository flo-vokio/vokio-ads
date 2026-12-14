#!/usr/bin/env python3
"""Instrument de vitesse des mouvements (BRIEF-METIERS-2 § A, 14/12/2026).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/vitesse.py <metier> [--json sortie.json]

Ouvre films/<metier>/index.html dans Chromium headless, rejoue la timeline image par image (30 i/s) et mesure, pour
CHAQUE mouvement du minutage :
- caméra du monde : un repère fixe (grille de 9 × 9 points d'un plan du monde, posés sur l'écran à l'image k) est
  reprojeté à l'image k + 1 ; vitesse = déplacement maximal en px par image (1080 × 1920), zoom = |ln(échelle k+1 / k)|
  en % par image. Plan de référence : la façade (Z 1000) dehors, le mur du fond (Z 1600) dedans ; la traversée de la
  vitre (caméra à moins de 250 de la façade) est exclue des maximums et signalée à part ;
- calques DOM (tablette, iPhone) : déplacement réel du rectangle à l'écran (getBoundingClientRect), px par image, et
  variation d'échelle en % par image.
Sortie : un tableau (mouvement, début, durée, vitesse max px/image, zoom max %/image, départ : vitesse des 2 premières
images) et, avec --json, les valeurs pour CONTROLE.md.
"""
import json
import math
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ICI = Path(os.environ.get("VN_ICI", Path(__file__).resolve().parent.parent))   # VN_ICI : mesurer une autre version (archive)
FPS = 30
FOC = 1000
GRILLE = [(100 + 880 * i / 8, 200 + 1520 * j / 8) for i in range(9) for j in range(9)]


def plan_ref(z):
    if z >= 1000:
        return 1600
    if 1000 - z < 250:
        return None          # traversée de la vitre
    return 1000


def mouvements(M):
    v, r, i, c, so, T, F = (M[k] for k in ("voisine", "retour", "interieur", "comptoir", "sortie", "tel", "fin"))
    return [
        ("panoramique vers le voisin", "cam", v["pan"], v["pan_fin"]),
        ("retour vers la boutique", "cam", r["pan"], r["pan_fin"]),
        ("poussée à travers la vitrine", "cam", r["pousse"], r["descente_fin"] if "descente_fin" in r else r["pousse_fin"] + 0.2),
        ("montée de la tablette", "tab", c["entre"], c["entre"] + c.get("monte", 0.4)),
        ("recadrage « C’est noté »", "tab", c["zoom"], c["zoom"] + c.get("zoom_d", 0.3)),
        ("sortie de la tablette", "tab", c["sortie"], c["sortie"] + c.get("descend", 0.3)),
        ("SORTIE de la boutique (recul jusqu'à la rue)", "cam", so["recul"], so["recul_fin"]),
        ("montée de l'iPhone", "tel", T["tel"], T["tel"] + T.get("monte", 0.75)),
        ("approche de la bulle", "tel", T["approche"], T["toucher"]),
        ("descente de l'iPhone", "tel", T["sortie"], T["sortie"] + T.get("descend", 0.45)),
        # la lumière de l'ampoule remplit le cadre à éclat + 0,25 s : au-delà, plus rien ne se voit bouger
        ("poussée finale dans l'ampoule", "cam", F["pousse"], min(F["pousse_fin"], F["eclat"] + 0.25)),
    ]


def main(metier, sortie_json=None):
    d = ICI / "films" / metier
    s = (d / "minutage.js").read_text()
    M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    n = int(M["duree"] * FPS)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.add_init_script("window.__timelines = window.__timelines || {};")   # fourni d'ordinaire par le moteur HyperFrames
        pg.goto((d / "index.html").as_uri(), wait_until="commit")
        pg.wait_for_function("!!(window.__VN && window.__timelines.main)", polling=250, timeout=60000)
        data = pg.evaluate("""(n) => {
            const tl = window.__timelines.main, out = [];
            const R = (id) => { const e = document.getElementById(id); const r = e.getBoundingClientRect();
                                const v = getComputedStyle(e).visibility; return [r.left, r.top, r.width, r.height, v === "hidden" ? 0 : 1]; };
            for (let k = 0; k <= n; k++) { const t = k / 30; tl.seek(t, false);
                out.push({ cam: window.__VN.cam(t), tab: R("tablette"), tel: R("tel") }); }
            return out; }""", n)
        b.close()
    lignes, res = [], []
    for nom, genre, t0, t1 in mouvements(M):
        k0, k1 = int(round(t0 * FPS)), min(n, int(round(t1 * FPS)) + 1)
        vit, zoom, trav = [], [], 0
        for k in range(k0, k1):
            a, bb = data[k], data[k + 1]
            if genre == "cam":
                ca, cb = a["cam"], bb["cam"]
                Z = plan_ref(ca["z"])
                if Z is None or plan_ref(cb["z"]) is None or Z != plan_ref(cb["z"]):
                    trav += 1; vit.append(None); zoom.append(None); continue
                sa, sb = FOC / (Z - ca["z"]), FOC / (Z - cb["z"])
                dm = 0
                for (u, w) in GRILLE:
                    X, Y = ca["x"] + (u - 540) / sa, ca["y"] + (w - 960) / sa       # point du plan sous le pixel (u, w)
                    u2, w2 = 540 + sb * (X - cb["x"]), 960 + sb * (Y - cb["y"])
                    dm = max(dm, math.hypot(u2 - u, w2 - w))
                vit.append(dm); zoom.append(abs(math.log(sb / sa)) * 100)
            else:
                ra, rb = a[genre], bb[genre]
                # seul compte ce qui se voit : le calque doit couper l'écran sur les deux images
                if not (ra[4] and rb[4]) or ra[1] >= 1920 or rb[1] >= 1920 or ra[1] + ra[3] <= 0 or rb[1] + rb[3] <= 0:
                    vit.append(0.0); zoom.append(0.0); continue
                ca_, cb_ = (ra[0] + ra[2] / 2, ra[1] + ra[3] / 2), (rb[0] + rb[2] / 2, rb[1] + rb[3] / 2)
                ech = abs(math.log(rb[2] / ra[2])) * 100 if ra[2] > 0 and rb[2] > 0 else 0
                # vitesse ressentie : déplacement du centre + effet du changement d'échelle sur les bords visibles
                vit.append(math.hypot(cb_[0] - ca_[0], cb_[1] - ca_[1]) + abs(rb[2] - ra[2]) / 2); zoom.append(ech)
        vv = [x for x in vit if x is not None]
        zz = [x for x in zoom if x is not None]
        dep = [x for x in vit if x]  # premières images où le mouvement se voit
        dep = dep[:2]
        e = {"mouvement": nom, "debut": round(t0, 2), "duree": round(t1 - t0, 2), "v_max": round(max(vv), 1) if vv else 0,
             "zoom_max": round(max(zz), 2) if zz else 0, "depart": round(max(dep), 1) if dep else 0, "traversee_images": trav}
        res.append(e)
        lignes.append(f"  {nom:<46} {t0:6.2f} s  {t1 - t0:4.2f} s  v max {e['v_max']:6.1f} px/i  zoom max {e['zoom_max']:5.2f} %/i"
                      f"  départ {e['depart']:5.1f} px/i" + (f"  (traversée {trav} i)" if trav else ""))
    print(f"{metier} · vitesses des mouvements (30 i/s, 1080 × 1920)")
    print("\n".join(lignes))
    if sortie_json:
        Path(sortie_json).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    return res


if __name__ == "__main__":
    a = sys.argv[1:]
    j = a[a.index("--json") + 1] if "--json" in a else None
    main(a[0], j)
