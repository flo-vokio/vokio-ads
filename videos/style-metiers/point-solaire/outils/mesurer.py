#!/usr/bin/env python3
"""Mesure, dans la page, les positions où le point se pose (fin de « étoiles », dessus du « 13 », chiffres de la fiche,
fin de « son numéro », bulle du SMS, 5e étoile, compteur, point du ı) et écrit ../ancres.js.

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/point-solaire/outils/mesurer.py films/<métier>

À relancer après tout changement de mise en page des textes. Positions de mise en page (getBoundingClientRect en mode ?mesure, où aucune animation
n'est posée), en px du film ; `asc` = hauteur d'encre des chiffres au-dessus de la ligne de base (canvas
measureText, même police et même corps), pour poser le point SUR les chiffres. Ancres de ligne de base : boîtes vides
en ligne (.ancre), dont le bas est la ligne de base du texte.
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
IDS = {"acc_pt": "acc-pt", "acc_13": "acc-13", "acc_b2": "acc-b2", "g_nb": "g-nb", "g_b": "g-b", "l_nb": "l-nb",
       "l_b": "l-b", "d_pt": "d-pt", "bulle": "bulle", "etoile5": "etoile5-ancre", "c_nb": "c-nb", "c_b": "c-b",
       "mot_pt": "mot-pt", "acc_s": "acc-s", "lien": "lien"}
JS = """(ids) => {
  const root = document.getElementById('root');
  const cv = document.createElement('canvas').getContext('2d');
  const out = {};
  for (const [k, id] of Object.entries(ids)) {
    const el = document.getElementById(id);
    // en mode mesure, aucune animation n'est posée : les boîtes à l'écran sont celles de la mise en page ; pour un mot
    // dans son masque, on prend le mot lui-même (.w), pas le masque (marges négatives)
    const r = (el.querySelector('.w') || el).getBoundingClientRect(), r0 = root.getBoundingClientRect();
    const x = Math.round((r.left - r0.left) * 10) / 10, y = Math.round((r.top - r0.top) * 10) / 10;
    const cs = getComputedStyle(el);
    let asc = 0, xh = 0;
    cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    xh = cv.measureText('x').actualBoundingBoxAscent;
    if (/\\d/.test(el.textContent)) {
      cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
      asc = cv.measureText(el.textContent.trim()).actualBoundingBoxAscent;
    }
    out[k] = { x, y, w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, asc: Math.round(asc * 10) / 10, xh: Math.round(xh * 10) / 10 };
  }
  return out;
}"""


def main():
    film = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ICI
    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
        pg = nav.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto((film / "index.html").as_uri() + "?mesure=1", wait_until="networkidle")
        pg.evaluate("document.fonts.ready.then(() => true)")
        pg.wait_for_timeout(400)
        a = pg.evaluate(JS, IDS)
        nav.close()
    (film / "ancres.js").write_text("/* ancres.js · GÉNÉRÉ par outils/mesurer.py (positions des textes, en px du film) : ne pas éditer. */\n"
                                   f"window.ANCRES = {json.dumps(a, ensure_ascii=False)};\n")
    print(film.name, "ancres :", ", ".join(a))


if __name__ == "__main__":
    main()
