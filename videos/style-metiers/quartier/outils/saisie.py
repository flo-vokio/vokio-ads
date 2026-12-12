#!/usr/bin/env python3
"""Saisie d'un prénom dans le vrai formulaire de app.vokio.fr, pour la série « C · Le quartier » (12/12/2026).

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/quartier/outils/saisie.py Inès
    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/quartier/outils/saisie.py Mélanie   (etc.)

Pourquoi : les vraies captures (reputation/assets/captures, filmer.py du 21/10) tapent le prénom « Claire » ; le texte
commun de l'ébauche envoie le SMS « Bonjour Inès, … ». Montrer « Claire » à l'encaissement puis « Inès » dans le SMS
serait incohérent.

Comment, SANS toucher à la production (même méthode que reputation/outils/note_demain.py, aucune requête vers l'app) :
  1. banc : feuilles de style et polices COMPILÉES copiées du conteneur `vokio_client` (`docker cp`, lecture seule),
     balisage du formulaire de AvisSaisie.tsx, mêmes réglages de navigateur que filmer.py (390 × 844, échelle 3) ;
  2. étalonnage : le banc rend « C » et « Cla » (champ actif) et « Claire » (champ quitté) ; la bande du champ prénom
     doit redonner celle des vraies captures saisie-15, saisie-17 et saisie-pleine (sinon arrêt, rien n'est écrit) ;
  3. montage : pixels des vraies captures partout, seule la bande du champ prénom vient du banc (« I », « In »,
     « Inè », « Inès » actif ; « Inès » quitté, posé aussi sur l'état « bouton enfoncé ») ; dernier état = champs remplis + la vraie
     ligne de confirmation (montage, décision du 12/12 après audit).
Sortie : ../assets/captures/saisie-planche-<prénom sans accent, minuscules>.png, une planche d'états de 858 px (intérieur des cartes, comme
reputation/outils/preparer.py) : saisie-00 … saisie-14 (numéro), ines-1 … ines-4, ines-pleine, ines-presse,
ines-note (rempli + « C’est noté ») ; plus ../assets/captures/banc/ (rendus du banc et mesures, pour l'audit).
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
REP = Path("/opt/vokio-ads/videos/reputation/assets/captures")
SORTIE = ICI / "assets" / "captures"
BANC = SORTIE / "banc"
B = 3            # bordure .card-v (1 px × 3) retirée, comme preparer.py
H = 858          # hauteur d'un état de la planche
NUMERO = "06 39 98 41 78"

FORM = """<form class="card-v p-5 sm:p-6 space-y-3" style="width:350px">
  <div class="flex flex-col sm:flex-row gap-3">
    <label class="block flex-1 min-w-0">
      <span class="label-v">Numéro de téléphone du client</span>
      <input type="tel" inputmode="tel" autocomplete="off" value="__NUM__" placeholder="06 12 34 56 78" class="input-v min-h-[44px] mt-1">
    </label>
    <label class="block sm:w-44 min-w-0">
      <span class="label-v">Prénom <span class="text-faint">(facultatif)</span></span>
      <input id="prenom" type="text" autocomplete="off" autocapitalize="words" value="__PRE__" maxlength="30" placeholder="Julie" class="input-v min-h-[44px] mt-1">
    </label>
  </div>
  <button type="submit" class="btn-solaire w-full min-h-[48px]">Demander un avis</button>
</form>"""


def page(css, vars_, prenom):
    liens = "".join(f'<link rel="stylesheet" href="http://banc.test/_next/static/css/{c}">' for c in css)
    f = FORM.replace("__NUM__", NUMERO).replace("__PRE__", prenom)
    return (f'<!doctype html><html lang="fr" class="{vars_}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">{liens}</head>'
            f'<body><main class="p-5">{f}</main></body></html>')


def rendre(statique, etats):
    """etats : liste de (nom, prénom, actif). Rend la carte du formulaire de chaque état."""
    css = sorted(p.name for p in (statique / "css").glob("*.css"))
    tout = "".join((statique / "css" / c).read_text() for c in css)
    vars_ = " ".join(sorted(set(re.findall(r"\.(__variable_[a-z0-9]+)\{--font-", tout))))
    assert vars_.count("__variable_") == 3, vars_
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
                route.abort()          # rien d'autre ne sort du navigateur
        ctx.route("**/*", servir)
        for nom, prenom, actif in etats:
            pg = ctx.new_page()
            pg.set_content(page(css, vars_, prenom), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}")
            if actif:
                pg.focus("#prenom")
            else:
                pg.evaluate("document.activeElement && document.activeElement.blur()")
            pg.wait_for_timeout(300)
            png = BANC / f"banc-{nom}.png"
            pg.locator("form").screenshot(path=str(png))
            out[nom] = np.asarray(Image.open(png).convert("RGB"), np.int16)
            pg.close()
        nav.close()
    return out


def lire(f):
    return np.asarray(Image.open(f).convert("RGB"), np.int16)


def psnr(a, b):
    d = np.abs(a - b)
    mse = float((d.astype(np.float64) ** 2).mean())
    return (99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)), int(d.max())


def main():
    prenom = sys.argv[1] if len(sys.argv) > 1 else "Inès"
    import unicodedata
    slug = unicodedata.normalize("NFKD", prenom).encode("ascii", "ignore").decode().lower()
    BANC.mkdir(parents=True, exist_ok=True)
    etats = [("C", "C", True), ("Cla", "Cla", True), ("Claire", "Claire", False)]
    etats += [(prenom[:k], prenom[:k], True) for k in range(1, len(prenom) + 1)] + [(prenom + "-quitte", prenom, False)]
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["docker", "cp", "vokio_client:/app/.next/static", t], check=True, capture_output=True)
        r = rendre(Path(t) / "static", etats)
    vrai = {k: lire(REP / f"{k}.png") for k in ("saisie-15", "saisie-17", "saisie-pleine", "saisie-presse", "saisie-20")}
    assert r["C"].shape == vrai["saisie-15"].shape, (r["C"].shape, vrai["saisie-15"].shape)
    # bande du champ prénom : lignes du TEXTE qui changent entre « C » et « Inès » (actif) et « Claire » et « Inès » (quitté)
    # (le texte seul : l'anneau d'activité et le bouton viennent de la vraie capture de base, du même état actif/quitté)
    diff = np.maximum(np.abs(r["C"] - r[prenom]).max(axis=(1, 2)), np.abs(r["Claire"] - r[prenom + "-quitte"]).max(axis=(1, 2)))
    lignes = np.where(diff > 0)[0]
    y0, y1 = int(lignes.min()) - 10, int(lignes.max()) + 11
    # hors de la bande, l'état quitté du banc ne bouge pas entre « Claire » et « Inès » (la mise en page est la même)
    hors = np.ones(r["Claire"].shape[0], bool)
    hors[y0:y1] = False
    assert np.array_equal(r["Claire"][hors], r[prenom + "-quitte"][hors]), "le prénom change la carte hors de son champ"
    assert np.array_equal(r["C"][hors], r[prenom][hors]), "le prénom actif change la carte hors de son champ"
    # la vraie capture : entre « bouton enfoncé » et « pleine », la bande prénom est identique (on pourra la remplacer)
    assert np.array_equal(vrai["saisie-pleine"][y0:y1], vrai["saisie-presse"][y0:y1]), "la bande prénom bouge au clic"
    mesures = {"bande_y": [y0, y1]}
    for banc, cap in (("C", "saisie-15"), ("Cla", "saisie-17"), ("Claire", "saisie-pleine")):
        p, m = psnr(r[banc][y0:y1], vrai[cap][y0:y1])
        mesures[f"{banc} contre {cap}"] = {"psnr_db": round(p, 1), "ecart_max": m}
        print(f"étalonnage, bande prénom y {y0}-{y1} : banc « {banc} » contre vraie capture {cap} : PSNR {p:.1f} dB, écart max {m}")
        if p < 40:
            sys.exit("ÉTALONNAGE RATÉ : le banc ne redonne pas la vraie capture, rien n'est écrit")

    def monter(base, banc):
        m = vrai[base].copy() if base in vrai else lire(REP / f"{base}.png")
        m[y0:y1] = r[banc][y0:y1]
        return m.astype(np.uint8)

    planche_etats = [lire(REP / f"saisie-{n:02d}.png").astype(np.uint8) for n in range(15)]
    planche_etats += [monter("saisie-15", prenom[:k]) for k in range(1, len(prenom) + 1)]
    planche_etats += [monter("saisie-pleine", prenom + "-quitte"), monter("saisie-presse", prenom + "-quitte")]
    # état « rempli + confirmation » (décision du 12/12 après audit : « Julie » ne doit jamais apparaître ; la vraie app
    # vide les champs après l'envoi) : haut = état « Inès » quitté (champs remplis, bouton), bas = la vraie ligne
    # « C’est noté : le SMS partira aujourd’hui à 12:42. » de saisie-note ; raccord fondu sur les lignes 724-748 (ombre du
    # bouton, seule zone où les deux captures diffèrent avant le texte de la confirmation, qui commence ligne 760)
    haut = monter("saisie-pleine", prenom + "-quitte").astype(np.float64)
    bas = lire(REP / "saisie-note.png").astype(np.float64)
    compo = bas.copy()
    compo[:724] = haut[:724]
    for y in range(724, 748):
        a_ = (y - 724) / 24
        compo[y] = haut[y] * (1 - a_) + bas[y] * a_
    planche_etats += [compo.round().astype(np.uint8)]
    noms = [f"saisie-{n:02d}" for n in range(15)] + [f"prenom-{k}" for k in range(1, len(prenom) + 1)] + ["prenom-pleine", "prenom-presse", "prenom-note"]
    larg = planche_etats[0].shape[1] - 2 * B
    planche = Image.new("RGB", (larg, H * len(planche_etats)), (244, 241, 232))
    for k, a in enumerate(planche_etats):
        im = Image.fromarray(a)
        net = im.crop((B, B, im.width - B, im.height - B))
        planche.paste(net, (0, H * k))
        if noms[k].startswith("prenom"):
            net.save(BANC / f"{slug}-{noms[k]}-net.png")
    planche.save(SORTIE / f"saisie-planche-{slug}.png")
    mesures["etats"] = noms
    (BANC / f"mesures-{slug}.json").write_text(json.dumps(mesures, ensure_ascii=False, indent=1))
    print("écrit :", SORTIE / f"saisie-planche-{slug}.png", planche.size, len(noms), "états")


if __name__ == "__main__":
    main()
