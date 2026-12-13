#!/usr/bin/env python3
"""États du formulaire de app.vokio.fr avec le prénom du métier tapé lettre à lettre (série « Le point solaire »).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/point-solaire/outils/prenom.py Mélanie

(Généralisation de ines.py, 12/12 soir.) Sortie : ../assets/captures/saisie-planche-<prenom>.png, états de 858 px :
00 à 14 (numéro), une lettre par état (M, Mé, Mél…), pleine, presse, note. Les états « en cours de frappe » reprennent
les vraies captures saisie-15 à saisie-20 (champ prénom actif) ; au-delà de 6 lettres, saisie-20 sert de fond.

Pourquoi : les vraies captures (reputation/outils/filmer.py) tapent « Claire » ; le SMS du brief salue « Inès ».
Méthode de reputation/outils/note_demain.py, SANS toucher à la production :
  1. banc : CSS et polices COMPILÉES de l'app copiées du conteneur `vokio_client` (`docker cp`, lecture seule),
     balisage du formulaire de AvisSaisie.tsx, mêmes réglages de navigateur que filmer.py (390 × 844, échelle 3),
     toute requête hors des fichiers copiés refusée ;
  2. étalonnage : le banc rend le prénom « Claire » ; l'intérieur du champ prénom doit redonner celui de la vraie
     capture saisie-pleine.png (sinon arrêt) ;
  3. montage : pixels des vraies captures partout ; seul l'INTÉRIEUR du champ prénom (bordure et anneau de focus
     exclus) vient du banc. États : saisie-15 (« C », focus) → « I », 16 → « In », 17 → « Inè », 20 → « Inès »,
     pleine et presse → « Inès ».
Sorties : ../assets/captures/note-ligne.png (ligne « C’est noté… » seule) et ../assets/captures/saisie-planche-ines.png (même format que la planche de preparer.py : 22 états de 858 px :
00 à 14, I, In, Inè, Inès, pleine, presse, note) + banc/ (rendus, écarts).
"""
import subprocess
import sys
import unicodedata
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
REP = Path("/opt/vokio-ads/videos/reputation/assets/captures")
SORTIE = ICI / "assets" / "captures"
BANC = SORTIE / "banc"
B = 3
H = 858
VIDE = "∅"   # rendu du champ prénom vide, sans texte d'exemple

FORM = """<form class="card-v p-5 sm:p-6 space-y-3" style="width:350px">
  <div class="flex flex-col sm:flex-row gap-3">
    <label class="block flex-1 min-w-0">
      <span class="label-v">Numéro de téléphone du client</span>
      <input type="tel" inputmode="tel" autocomplete="off" value="06 39 98 41 78" placeholder="06 12 34 56 78" class="input-v min-h-[44px] mt-1">
    </label>
    <label class="block sm:w-44 min-w-0">
      <span class="label-v">Prénom <span class="text-faint">(facultatif)</span></span>
      <input id="prenom" type="text" autocomplete="off" autocapitalize="words" value="__P__" maxlength="30" placeholder="Julie" class="input-v min-h-[44px] mt-1">
    </label>
  </div>
  <button type="submit" class="btn-solaire w-full min-h-[48px]">Demander un avis</button>
</form>"""


def rendre(statique, prenoms):
    import re
    css = sorted(p.name for p in (statique / "css").glob("*.css"))
    tout = "".join((statique / "css" / c).read_text() for c in css)
    vars_ = " ".join(sorted(set(re.findall(r"\.(__variable_[a-z0-9]+)\{--font-", tout))))
    liens = "".join(f'<link rel="stylesheet" href="http://banc.test/_next/static/css/{c}">' for c in css)
    sorties, boite = [], None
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
                route.abort()
        ctx.route("**/*", servir)
        for pr in prenoms:
            pg = ctx.new_page()
            html = (f'<!doctype html><html lang="fr" class="{vars_}"><head><meta charset="utf-8">'
                    f'<meta name="viewport" content="width=device-width, initial-scale=1">{liens}</head>'
                    f'<body><main class="p-5">{(FORM.replace('placeholder="Julie"', 'placeholder=""').replace("__P__", "") if pr == VIDE else FORM.replace("__P__", pr))}</main></body></html>')
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}")
            pg.wait_for_timeout(300)
            f = pg.locator("form").bounding_box()
            b = pg.locator("#prenom").bounding_box()
            boite = [round((b["x"] - f["x"]) * 3), round((b["y"] - f["y"]) * 3), round(b["width"] * 3), round(b["height"] * 3)]
            png = BANC / f"banc-{pr or 'vide'}.png"
            pg.locator("form").screenshot(path=str(png))
            sorties.append(png)
            pg.close()
        nav.close()
    return sorties, boite


def ecart(a, b):
    d = np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16))
    mse = float((d.astype(np.float64) ** 2).mean())
    return (99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)), int(d.max())


def main():
    BANC.mkdir(parents=True, exist_ok=True)
    PRENOM = sys.argv[1]
    lettres = [PRENOM[:k] for k in range(1, len(PRENOM) + 1)]
    prenoms = ["Claire", VIDE] + lettres
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["docker", "cp", "vokio_client:/app/.next/static", t], check=True, capture_output=True)
        rendus, (bx, by, bw, bh) = rendre(Path(t) / "static", prenoms)
    ims = {pr: np.asarray(Image.open(r).convert("RGB")) for pr, r in zip(prenoms, rendus)}
    vrai = np.asarray(Image.open(REP / "saisie-pleine.png").convert("RGB"))
    # intérieur du champ : 2 px (× 3) sous la bordure de 1 px, plus l'anneau de focus éventuel
    m = 3 * 3
    x0, y0, x1, y1 = bx + m, by + m, bx + bw - m, by + bh - m
    print("champ prénom (px de la capture) :", (bx, by, bw, bh), "intérieur :", (x0, y0, x1, y1), "taille banc", ims["Claire"].shape)
    psnr, mx = ecart(ims["Claire"][y0:y1, x0:x1], vrai[y0:y1, x0:x1])
    print(f"étalonnage « Claire » banc contre vraie capture (intérieur du champ) : PSNR {psnr:.1f} dB, écart max {mx}")
    if psnr < 40:
        sys.exit("ÉTALONNAGE RATÉ : rien n'est écrit")
    # états : vrais fichiers *-net (bordure de carte retirée : décalage de B px)
    # champ prénom des états 00 à 14 : VIDÉ de son texte d'exemple « Julie » (jamais montré : il passerait pour un
    # autre client) ; le reste de la carte reste la vraie capture au pixel
    plan = [(f"saisie-{n:02d}", VIDE) for n in range(15)] + \
        [(f"saisie-{min(15 + k, 20) if k < len(lettres) - 1 else 20:02d}", l) for k, l in enumerate(lettres)] + [
        ("saisie-pleine", PRENOM), ("saisie-presse", PRENOM), ("saisie-note", None)]
    etats = []
    for nom, pr in plan:
        net = np.asarray(Image.open(REP / f"{nom}-net.png").convert("RGB")).copy()
        if pr:
            src = np.asarray(Image.open(REP / f"{nom}.png").convert("RGB"))
            # le fond de l'intérieur de la vraie capture (focus ou non) doit être celui du banc, texte exclu
            fond_vrai = np.median(src[y0:y1, x0:x0 + 12].reshape(-1, 3), axis=0)
            fond_banc = np.median(ims[pr][y0:y1, x0:x0 + 12].reshape(-1, 3), axis=0)
            assert np.abs(fond_vrai - fond_banc).max() <= 3, (nom, fond_vrai, fond_banc)
            net[y0 - B:y1 - B, x0 - B:x1 - B] = ims[pr][y0:y1, x0:x1]
        etats.append(net)
    planche = Image.new("RGB", (etats[0].shape[1], H * len(etats)), (244, 241, 232))
    for k, e in enumerate(etats):
        planche.paste(Image.fromarray(e), (0, H * k))
    slug = unicodedata.normalize("NFKD", PRENOM.lower()).encode("ascii", "ignore").decode()
    planche.save(SORTIE / f"saisie-planche-{slug}.png")
    # vérification : hors de l'intérieur du champ, chaque état modifié = la vraie capture
    for (nom, pr), e in zip(plan, etats):
        if pr:
            net = np.asarray(Image.open(REP / f"{nom}-net.png").convert("RGB"))
            masque = np.ones(net.shape[:2], bool)
            masque[y0 - B:y1 - B, x0 - B:x1 - B] = False
            assert np.array_equal(net[masque], e[masque]), nom
            Image.fromarray(e).save(BANC / f"{nom}-{pr}.png")
    print("écrit :", SORTIE / f"saisie-planche-{slug}.png", len(etats), "états")
    # la ligne de confirmation seule (vraie capture saisie-note, au pixel), pour la montrer à l'échelle lisible
    # (audit du 12/12 : 31 px dans la carte entière, illisible) : x 50-825, y 735-812 de l'état « note »
    Image.open(REP / "saisie-note-net.png").convert("RGB").crop((50, 735, 825, 812)).save(SORTIE / "note-ligne.png")
    print("écrit :", SORTIE / "note-ligne.png")


if __name__ == "__main__":
    main()
