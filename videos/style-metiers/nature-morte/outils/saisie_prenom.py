#!/usr/bin/env python3
"""États du formulaire de saisie de app.vokio.fr avec le prénom du client de chaque métier (série par métier, 12/12/2026).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/nature-morte/outils/saisie_prenom.py <metier>

Généralisation de outils/saisie_ines.py : prénom lu dans metiers/<metier>.json ; sortie
assets/captures/saisie-planche-<metier>.png (15 états du numéro, prénom lettre par lettre, rempli, enfoncé, envoyé).

Pourquoi : les vraies captures (reputation/outils/filmer.py, 21/10) tapent le prénom « Claire » ; l'histoire commune du
brief nomme la cliente Inès (le SMS dit « Bonjour Inès »). Même méthode que reputation/outils/note_demain.py, SANS toucher
à la production : feuilles de style et polices COMPILÉES copiées du conteneur `vokio_client` (`docker cp`, lecture seule),
balisage de AvisSaisie.tsx, mêmes réglages de navigateur que filmer.py, navigateur coupé de tout réseau.
  1. étalonnage : le banc tape « 06 39 98 41 78 » puis « Claire » exactement comme filmer.py ; ses rendus de
     « Claire » (prénom en cours, champ actif) et de l'état rempli (aucun champ actif) doivent redonner saisie-20.png et
     saisie-pleine.png (PSNR ≥ 45 dB), sinon arrêt ;
  2. le banc tape « Inès » (I, In, Inè, Inès) ;
  3. montage : pixels de la vraie capture partout, seule la bande du champ prénom vient du banc.
Sortie : ../assets/captures/saisie-planche-ines.png, même format que la planche des films 1 et 2 (états de 858 px :
saisie-00…14 réels, 4 états Inès, rempli, enfoncé, « C’est noté… » réel) + banc/ pour l'audit.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
REEL = Path("/opt/vokio-ads/videos/reputation/assets/captures")
SORTIE = ICI / "assets" / "captures"
METIER = sys.argv[1]
PRENOM = json.loads((ICI / "metiers" / f"{METIER}.json").read_text())["prenom"]
BANC = SORTIE / "banc" / METIER
B, H = 3, 858
NUMERO = "06 39 98 41 78"

FORM = """<form class="card-v p-5 sm:p-6 space-y-3" style="width:350px">
  <div class="flex flex-col sm:flex-row gap-3">
    <label class="block flex-1 min-w-0">
      <span class="label-v">Numéro de téléphone du client</span>
      <input id="tel" type="tel" inputmode="tel" autocomplete="off" value="" placeholder="06 12 34 56 78" class="input-v min-h-[44px] mt-1">
    </label>
    <label class="block sm:w-44 min-w-0">
      <span class="label-v">Prénom <span class="text-faint">(facultatif)</span></span>
      <input id="pre" type="text" autocomplete="off" autocapitalize="words" value="" maxlength="30" placeholder="Julie" class="input-v min-h-[44px] mt-1">
    </label>
  </div>
  <button type="submit" class="btn-solaire w-full min-h-[48px]">Demander un avis</button>
</form>"""


def psnr(a, b):
    d = np.asarray(a, np.float64) - np.asarray(b, np.float64)
    m = (d ** 2).mean()
    return 99.0 if m == 0 else 10 * np.log10(255 ** 2 / m)


def banc(statique):
    import re
    css = sorted(p.name for p in (statique / "css").glob("*.css"))
    tout = "".join((statique / "css" / c).read_text() for c in css)
    vars_ = " ".join(sorted(set(re.findall(r"\.(__variable_[a-z0-9]+)\{--font-", tout))))
    liens = "".join(f'<link rel="stylesheet" href="http://banc.test/_next/static/css/{c}">' for c in css)
    html = (f'<!doctype html><html lang="fr" class="{vars_}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">{liens}</head>'
            f'<body><main class="p-5">{FORM}</main></body></html>')
    out = {}
    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
        ctx = nav.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, locale="fr-FR",
                              timezone_id="Europe/Paris", color_scheme="light", has_touch=True, is_mobile=True)

        def servir(route):
            u = route.request.url
            if "/_next/static/" in u:
                f = statique / u.split("/_next/static/", 1)[1].split("?")[0]
                route.fulfill(status=200, body=f.read_bytes(), content_type="text/css" if f.suffix == ".css" else "font/woff2")
            else:
                route.abort()
        ctx.route("**/*", servir)
        for prenom, cle in (("Claire", "claire"), (PRENOM, "ines")):
            pg = ctx.new_page()
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}")
            pg.evaluate("document.querySelector('form').addEventListener('submit', e => e.preventDefault())")
            pg.wait_for_timeout(300)
            form = pg.locator("form")
            tel, pre = pg.locator("#tel"), pg.locator("#pre")
            tel.focus()
            for c in NUMERO:
                tel.press_sequentially(c)
            pre.focus()
            for k, c in enumerate(prenom):
                pre.press_sequentially(c)
                f = BANC / f"{cle}-{k + 1}.png"
                form.screenshot(path=str(f))
                out[(cle, k + 1)] = f
            pg.evaluate("document.activeElement && document.activeElement.blur()")
            f = BANC / f"{cle}-pleine.png"
            form.screenshot(path=str(f))
            out[(cle, "pleine")] = f
            pg.close()
        # formulaire vide, d'abord tel quel (étalonnage sur saisie-00), puis SANS le texte d'exemple « Julie »
        for cle, sans in (("vide", False), ("vide-sans-exemple", True)):
            pg = ctx.new_page()
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}")
            pg.evaluate("document.querySelector('button[type=submit]').disabled = true")   # numéro vide : bouton inactif
            if sans:
                pg.evaluate("document.querySelector('#pre').setAttribute('placeholder', '')")
                pg.evaluate("document.querySelector('#tel').setAttribute('placeholder', '')")   # 06 12 34 56 78 : hors tranche fictive
            pg.wait_for_timeout(300)
            f = BANC / f"{cle}.png"
            pg.locator("form").screenshot(path=str(f))
            out[(cle, 0)] = f
            pg.close()
        nav.close()
    return out


def main():
    BANC.mkdir(parents=True, exist_ok=True)
    print("prénom :", PRENOM)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["docker", "cp", "vokio_client:/app/.next/static", t], check=True, capture_output=True)
        r = banc(Path(t) / "static")
    ouvre = lambda p: Image.open(p).convert("RGB")
    # 1 · étalonnage
    for banc_, vrai in (((("claire", 6)), "saisie-20.png"), ((("claire", "pleine")), "saisie-pleine.png"),
                        ((("claire", 1)), "saisie-15.png"), ((("vide", 0)), "saisie-00.png")):
        a, v = ouvre(r[banc_]), ouvre(REEL / vrai)
        assert a.size == v.size, (banc_, a.size, v.size)
        q = psnr(a, v)
        print(f"étalonnage {banc_} contre {vrai} : PSNR {q:.1f} dB")
        if q < 45:
            sys.exit("ÉTALONNAGE RATÉ : rien n'est écrit")
    # 2 · la bande du champ prénom : lignes où « Claire » et « Inès » diffèrent (champ actif), élargies au champ entier
    ca, ia = np.asarray(ouvre(r[("claire", 6)]), np.int16), np.asarray(ouvre(r[("ines", len(PRENOM))]), np.int16)
    lignes = np.where(np.abs(ca - ia).max(axis=(1, 2)) > 0)[0]
    y0, y1 = int(lignes.min()), int(lignes.max()) + 1
    v = np.asarray(ouvre(REEL / "saisie-20.png"), np.int16)
    # le champ actif (bordure orange) : lignes où saisie-20 (prénom actif) et saisie-14 (numéro actif) diffèrent sous y0-40
    w = np.asarray(ouvre(REEL / "saisie-14.png"), np.int16)
    diff = np.where(np.abs(v - w).max(axis=(1, 2)) > 8)[0]
    champ = diff[diff > y0 - 120]
    b0, b1 = int(min(champ.min(), y0)) - 4, int(max(champ.max(), y1)) + 5
    print(f"bande du prénom : texte y {y0}-{y1}, champ y {b0}-{b1}")
    for (cle, k), f in r.items():
        if cle != "ines":
            continue
        hors = np.ones(ca.shape[0], bool)
        hors[b0:b1] = False
        base = r[("claire", 6 if k != "pleine" else "pleine")]
        assert np.array_equal(np.asarray(ouvre(f), np.int16)[hors], np.asarray(ouvre(base), np.int16)[hors]), (cle, k)
    # 3 · montage sur les vraies captures
    def monte(vrai, banc_):
        m = np.asarray(ouvre(REEL / vrai)).copy()
        m[b0:b1] = np.asarray(ouvre(r[banc_]))[b0:b1]
        im = Image.fromarray(m)
        return im.crop((B, B, im.width - B, im.height - B))
    # 12/12 (consigne du coordinateur) : le texte d'exemple « Julie » ne se lit jamais. Pendant la frappe du numéro,
    # champ prénom vide SANS exemple ; après l'envoi, l'état « C’est noté » garde le numéro et « Inès ».
    z = np.asarray(ouvre(REEL / "saisie-00.png"), np.int16)
    d14 = np.where(np.abs(z - np.asarray(ouvre(REEL / "saisie-14.png"), np.int16)).max(axis=(1, 2)) > 8)[0]
    d14 = d14[d14 < b0 - 4]
    n0, n1 = int(d14.min()) - 4, int(d14.max()) + 5
    etats = [monte(f"saisie-{n:02d}.png", ("vide-sans-exemple", 0)) for n in range(15)]
    # état 0 (carte vide) : le champ numéro aussi sans texte d'exemple
    e0 = np.asarray(ouvre(REEL / "saisie-00.png")).copy()
    vs = np.asarray(ouvre(r[("vide-sans-exemple", 0)]))
    e0[n0:n1] = vs[n0:n1]
    e0[b0:b1] = vs[b0:b1]
    im0 = Image.fromarray(e0)
    etats[0] = im0.crop((B, B, im0.width - B, im0.height - B))
    etats += [monte("saisie-20.png", ("ines", k)) for k in range(1, len(PRENOM) + 1)]
    etats += [monte("saisie-pleine.png", ("ines", "pleine")), monte("saisie-presse.png", ("ines", "pleine"))]
    # bande du champ numéro : lignes où saisie-00 (vide) et saisie-14 (numéro tapé, champ actif) diffèrent, au-dessus
    # du prénom ; dans l'état envoyé, numéro et prénom viennent du banc « Inès, rempli, aucun champ actif »
    note = np.asarray(ouvre(REEL / "saisie-note.png")).copy()
    pl = np.asarray(ouvre(r[("ines", "pleine")]))
    note[n0:n1] = pl[n0:n1]
    note[b0:b1] = pl[b0:b1]
    im = Image.fromarray(note)
    etats.append(im.crop((B, B, im.width - B, im.height - B)))
    print(f"bande du numéro : y {n0}-{n1}")
    for k, im in enumerate(etats[15:20]):
        im.save(BANC / f"monte-{k}.png")
    pl = Image.new("RGB", (etats[0].width, H * len(etats)), (244, 241, 232))
    for k, im in enumerate(etats):
        pl.paste(im, (0, H * k))
    pl.save(SORTIE / f"saisie-planche-{METIER}.png")
    print("écrit :", SORTIE / f"saisie-planche-{METIER}.png", len(etats), "états", pl.size)


if __name__ == "__main__":
    main()
