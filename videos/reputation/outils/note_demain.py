#!/usr/bin/env python3
"""État « C’est noté : le SMS partira demain à 10:00. » du formulaire de app.vokio.fr, pour le film n° 4 « L'addition »
(07/12/2026, retour de Florian : « on ne voit pas l'action faite lors du clic sur Demander un avis »).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/reputation/outils/note_demain.py

Pourquoi : la vraie capture `saisie-note.png` (filmer.py, heure figée au 21/10 10:42) dit « aujourd’hui à 12:42 ».
Le film n° 4 montre une addition réglée à 21:40 le mar. 01/12 : avec le délai de 2 h (DELAI_ESSENTIEL_MIN = 120), l'envoi
tombe à 23:40, hors de 9 h - 20 h (lib/avis.ts : ENVOI_DES_H 9, ENVOI_JUSQU_A_H 20), il glisse donc au lendemain à
REPORT_H = 10 h, et quand() de AvisSaisie.tsx écrit « demain à 10:00 ». Texte exact de l'app (apostrophe typographique) :
    C’est noté : le SMS partira demain à 10:00.

Comment, SANS toucher à la production (pas d'espace de démo, aucune écriture, aucune requête vers app.vokio.fr) :
  1. banc : les feuilles de style et les polices COMPILÉES que sert l'app sont copiées du conteneur `vokio_client`
     (`docker cp`, lecture seule) ; le balisage du formulaire est celui de AvisSaisie.tsx (hors essai, comme le 21/10) ;
     même navigateur et mêmes réglages que filmer.py (390 × 844, échelle 3, mobile, tactile, fr-FR, Europe/Paris,
     --font-render-hinting=none, transitions coupées), état après envoi : champs vides, bouton désactivé, message vert ;
  2. étalonnage : le banc rend d'abord le message de la vraie capture (« aujourd’hui à 12:42 ») ; on exige que tout le
     formulaire rendu soit identique à saisie-note.png (sinon arrêt) ;
  3. montage : on garde les pixels de la vraie capture partout et on ne remplace QUE la bande de la ligne du message
     par celle du banc rendu avec « demain à 10:00 ».
Sorties : ../assets/captures/saisie-note-demain-net.png (intérieur de la carte, comme preparer.py),
          ../assets/captures/saisie-planche-demain.png (la planche des films 1 et 2, dernier état remplacé),
          ../assets/captures/banc-note/ (rendus du banc et écarts, pour l'audit).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
C = ICI / "assets" / "captures"
BANC = C / "banc-note"
B = 3                     # bordure .card-v (1 px × 3), retirée comme dans preparer.py
H = 858                   # hauteur d'un état de la planche (preparer.py)
VRAI = "C’est noté : le SMS partira aujourd’hui à 12:42."
DEMAIN = "C’est noté : le SMS partira demain à 10:00."

FORM = """<form class="card-v p-5 sm:p-6 space-y-3" style="width:350px">
  <div class="flex flex-col sm:flex-row gap-3">
    <label class="block flex-1 min-w-0">
      <span class="label-v">Numéro de téléphone du client</span>
      <input type="tel" inputmode="tel" autocomplete="off" value="" placeholder="06 12 34 56 78" class="input-v min-h-[44px] mt-1">
    </label>
    <label class="block sm:w-44 min-w-0">
      <span class="label-v">Prénom <span class="text-faint">(facultatif)</span></span>
      <input type="text" autocomplete="off" autocapitalize="words" value="" maxlength="30" placeholder="Julie" class="input-v min-h-[44px] mt-1">
    </label>
  </div>
  <button type="submit" disabled class="btn-solaire w-full min-h-[48px]">Demander un avis</button>
  <p class="text-xs text-vert-ink" role="status">__INFO__</p>
</form>"""


def page(css, info):
    liens = "".join(f'<link rel="stylesheet" href="http://banc.test/_next/static/css/{c}">' for c in css)
    return (f'<!doctype html><html lang="fr" class="__VARS__"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">{liens}</head>'
            f'<body><main class="p-5">{FORM.replace("__INFO__", info)}</main></body></html>')


def rendre(statique, infos):
    css = sorted(p.name for p in (statique / "css").glob("*.css"))
    tout = "".join((statique / "css" / c).read_text() for c in css)
    import re
    vars_ = " ".join(sorted(set(re.findall(r"\.(__variable_[a-z0-9]+)\{--font-", tout))))
    assert vars_.count("__variable_") == 3, vars_
    sorties = []
    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
        ctx = nav.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, locale="fr-FR",
                              timezone_id="Europe/Paris", color_scheme="light", has_touch=True, is_mobile=True)

        def servir(route):
            u = route.request.url
            if "/_next/static/" in u:
                f = statique / u.split("/_next/static/", 1)[1].split("?")[0]
                ct = "text/css" if f.suffix == ".css" else "font/woff2"
                route.fulfill(status=200, body=f.read_bytes(), content_type=ct)
            else:
                route.abort()          # rien d'autre ne sort du navigateur
        ctx.route("**/*", servir)
        for info in infos:
            pg = ctx.new_page()
            html = page(css, info).replace("__VARS__", vars_)
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}")
            pg.wait_for_timeout(300)
            pg.evaluate("document.activeElement && document.activeElement.blur()")
            png = BANC / f"banc-{len(sorties)}.png"
            pg.locator("form").screenshot(path=str(png))
            sorties.append(png)
            pg.close()
        nav.close()
    return sorties


def ecart(a, b):
    d = np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16))
    mse = float((d.astype(np.float64) ** 2).mean())
    return (99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)), int(d.max()), float((d.max(axis=2) > 16).mean())


def main():
    BANC.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["docker", "cp", "vokio_client:/app/.next/static", t], check=True, capture_output=True)
        etal, dem = rendre(Path(t) / "static", [VRAI, DEMAIN])
    vrai = Image.open(C / "saisie-note.png").convert("RGB")
    a, d = Image.open(etal).convert("RGB"), Image.open(dem).convert("RGB")
    assert a.size == vrai.size == d.size, (a.size, vrai.size, d.size)
    # 1 · étalonnage : le banc redonne la vraie capture
    psnr, mx, part = ecart(a, vrai)
    print(f"étalonnage banc « aujourd’hui à 12:42 » contre la vraie capture : PSNR {psnr:.1f} dB, écart max {mx}, "
          f"{part:.4%} des pixels à plus de 16 niveaux")
    if psnr < 45:
        sys.exit("ÉTALONNAGE RATÉ : le banc ne redonne pas la vraie capture, rien n'est écrit")
    # 2 · la bande du message : lignes où les deux rendus du banc diffèrent, élargies à la boîte de ligne
    va, vd = np.asarray(a, np.int16), np.asarray(d, np.int16)
    lignes = np.where(np.abs(va - vd).max(axis=(1, 2)) > 0)[0]
    y0, y1 = int(lignes.min()), int(lignes.max()) + 1
    haut_ligne = 16 * 3                                   # text-xs : line-height 1rem, à l'échelle 3
    centre = (y0 + y1) // 2
    b0, b1 = centre - haut_ligne // 2 - 6, centre + haut_ligne // 2 + 6
    assert b0 <= y0 and y1 <= b1, (y0, y1, b0, b1)
    # hors de la bande, le banc « demain » = le banc « aujourd’hui » (sinon la mise en page aurait bougé)
    hors = np.ones(va.shape[0], bool)
    hors[b0:b1] = False
    assert np.array_equal(va[hors], vd[hors]), "le rendu « demain » diffère hors de la ligne du message"
    # et dans la bande, hors du texte, le fond du banc = celui de la vraie capture
    fond = np.asarray(vrai, np.int16)[b0:b1]
    p2, m2, _ = ecart(fond, va[b0:b1])
    print(f"bande du message y {b0}-{b1} (texte y {y0}-{y1}) : banc « aujourd’hui » contre vraie capture PSNR {p2:.1f} dB, max {m2}")
    # 3 · montage : vraie capture + bande du banc « demain »
    m = np.asarray(vrai).copy()
    m[b0:b1] = np.asarray(d)[b0:b1]
    Image.fromarray(m).save(BANC / "saisie-note-demain.png")
    net = Image.fromarray(m).crop((B, B, m.shape[1] - B, m.shape[0] - B))
    net.save(C / "saisie-note-demain-net.png")
    # 4 · planche : celle de preparer.py, dernier état (saisie-note) remplacé
    pl = Image.open(C / "saisie-planche.png").convert("RGB")
    n = pl.height // H
    vieux = Image.open(C / "saisie-note-net.png").convert("RGB")
    assert np.array_equal(np.asarray(pl.crop((0, H * (n - 1), pl.width, H * (n - 1) + vieux.height))), np.asarray(vieux)), \
        "le dernier état de la planche n'est pas saisie-note"
    pl.paste(net, (0, H * (n - 1)))
    pl.save(C / "saisie-planche-demain.png")
    print("écrit :", C / "saisie-note-demain-net.png", C / "saisie-planche-demain.png", "·", n, "états")


if __name__ == "__main__":
    main()
