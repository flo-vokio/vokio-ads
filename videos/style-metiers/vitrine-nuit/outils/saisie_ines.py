#!/usr/bin/env python3
"""Planche de saisie de app.vokio.fr pour « Vitrine de nuit » (12/12/2026) : prénom « Inès » et envoi « aujourd’hui à 19:30 ».

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/saisie_ines.py

Pourquoi : les vraies captures (reputation/outils/filmer.py) tapent « Claire » et confirment « aujourd’hui à 12:42 ».
Le brief impose la cliente Inès, et la vitrine est filmée le soir : encaissement à 17:30, délai Essentiel de 2 h
(lib/avis.ts : DELAI_ESSENTIEL_MIN 120), envoi à 19:30, donc avant ENVOI_JUSQU_A_H = 20 : le SMS part le jour même
et AvisSaisie.tsx écrit « aujourd’hui à 19:30 ».

Méthode (celle de reputation/outils/note_demain.py, sans la production : aucune requête vers app.vokio.fr, aucune
écriture) : banc = CSS et polices COMPILÉES de l'app copiées du conteneur `vokio_client` (`docker cp`, lecture seule)
+ balisage du formulaire de AvisSaisie.tsx ; mêmes réglages de navigateur que filmer.py.
  1. étalonnage : le banc rend « Claire » (champ prénom actif) et « aujourd’hui à 12:42 » ; chacun doit redonner la
     vraie capture (saisie-20, saisie-note) dans la bande qu'on remplacera, sinon arrêt ;
  2. montage : pixels de la vraie capture partout, SEULE la bande du texte du champ prénom (ou de la ligne du message)
     vient du banc ; hors de la bande, on vérifie que le banc ne change rien.
Sortie : ../assets/captures/saisie-planche-ines.png (états de 858 px, intérieur des cartes comme preparer.py) et
../assets/captures/banc/ (rendus du banc, pour l'audit). Les captures de reputation/ ne sont PAS modifiées.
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

REP = Path("/opt/vokio-ads/videos/reputation/assets/captures")
ICI = Path(__file__).resolve().parent.parent
SORTIE = ICI / "assets" / "captures"
BANC = SORTIE / "banc"
B = 3            # bordure .card-v retirée (preparer.py)
H = 858          # hauteur d'un état de la planche
NUMERO = "06 39 98 41 78"
VRAI_NOTE = "C’est noté : le SMS partira aujourd’hui à 12:42."
NOTE = "C’est noté : le SMS partira aujourd’hui à 19:30."

FORM = """<form class="card-v p-5 sm:p-6 space-y-3" style="width:350px">
  <div class="flex flex-col sm:flex-row gap-3">
    <label class="block flex-1 min-w-0">
      <span class="label-v">Numéro de téléphone du client</span>
      <input id="tel" type="tel" inputmode="tel" autocomplete="off" value="__TEL__" placeholder="06 12 34 56 78" class="input-v min-h-[44px] mt-1">
    </label>
    <label class="block sm:w-44 min-w-0">
      <span class="label-v">Prénom <span class="text-faint">(facultatif)</span></span>
      <input id="pre" type="text" autocomplete="off" autocapitalize="words" value="__PRE__" maxlength="30" placeholder="__PHP__" class="input-v min-h-[44px] mt-1">
    </label>
  </div>
  <button type="submit" __DIS__ class="btn-solaire w-full min-h-[48px]">Demander un avis</button>
  <p class="text-xs text-vert-ink" role="status">__INFO__</p>
</form>"""


def rendre(statique, etats):
    """etats : liste de dict(tel, pre, focus, info, dis) → PNG du formulaire (avec sa bordure, comme filmer.py)."""
    css = sorted(p.name for p in (statique / "css").glob("*.css"))
    tout = "".join((statique / "css" / c).read_text() for c in css)
    vars_ = " ".join(sorted(set(re.findall(r"\.(__variable_[a-z0-9]+)\{--font-", tout))))
    assert vars_.count("__variable_") == 3, vars_
    liens = "".join(f'<link rel="stylesheet" href="http://banc.test/_next/static/css/{c}">' for c in css)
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
        for k, e in enumerate(etats):
            form = (FORM.replace("__TEL__", e.get("tel", "")).replace("__PRE__", e.get("pre", ""))
                    .replace("__DIS__", "disabled" if e.get("dis") else "").replace("__INFO__", e.get("info", ""))
                    .replace("__PHP__", e.get("php", "Julie")))
            if not e.get("info"):      # l'app ne rend la ligne d'état qu'après un envoi
                form = form.replace('\n  <p class="text-xs text-vert-ink" role="status"></p>', "")
            html = (f'<!doctype html><html lang="fr" class="{vars_}"><head><meta charset="utf-8">'
                    f'<meta name="viewport" content="width=device-width, initial-scale=1">{liens}</head>'
                    f'<body><main class="p-5">{form}</main></body></html>')
            pg = ctx.new_page()
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}")
            pg.wait_for_timeout(300)
            pg.evaluate("document.activeElement && document.activeElement.blur()")
            if e.get("focus"):
                pg.focus("#" + e["focus"])
                # le curseur se place en fin de texte comme après une frappe
                pg.evaluate(f"(() => {{ const i = document.getElementById('{e['focus']}'); i.setSelectionRange(i.value.length, i.value.length); }})()")
            pg.wait_for_timeout(100)
            png = BANC / f"banc-{k:02d}.png"
            pg.locator("form").screenshot(path=str(png))
            sorties.append(png)
            pg.close()
        nav.close()
    return sorties


def ecart(a, b):
    d = np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16))
    mse = float((d.astype(np.float64) ** 2).mean())
    return (99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)), int(d.max()), float((d.max(axis=-1) > 16).mean())


def bande(a, b, marge=8):
    """Lignes où deux rendus du banc diffèrent, élargies d'une marge."""
    va, vb = np.asarray(a, np.int16), np.asarray(b, np.int16)
    lignes = np.where(np.abs(va - vb).max(axis=(1, 2)) > 0)[0]
    assert len(lignes), "aucune différence entre les deux rendus"
    return max(0, int(lignes.min()) - marge), min(va.shape[0], int(lignes.max()) + 1 + marge)


def monter(vraie, banc_ref, banc_new, b0, b1, nom, journal):
    """vraie capture + bande [b0, b1[ de banc_new ; contrôle : hors bande, banc_ref == banc_new ; dans la bande,
    banc_ref ≈ vraie capture (étalonnage)."""
    v, r, n = (np.asarray(Image.open(x).convert("RGB"), np.int16) for x in (vraie, banc_ref, banc_new))
    assert v.shape == r.shape == n.shape, (nom, v.shape, r.shape, n.shape)
    hors = np.ones(v.shape[0], bool)
    hors[b0:b1] = False
    assert np.array_equal(r[hors], n[hors]), f"{nom} : le banc change des pixels hors de la bande"
    p, mx, part = ecart(r[b0:b1], v[b0:b1])
    journal.append({"etat": nom, "bande": [b0, b1], "etalonnage_psnr_db": round(p, 1), "ecart_max": mx,
                    "part_pixels_plus_16": round(part, 5)})
    if p < 45:
        sys.exit(f"ÉTALONNAGE RATÉ sur {nom} : PSNR {p:.1f} dB, rien n'est écrit")
    m = v.copy()
    m[b0:b1] = n[b0:b1]
    return Image.fromarray(m.astype(np.uint8))


def net(im):
    return im.crop((B, B, im.width - B, im.height - B))


def main(prenom="Inès", heure="19:30", nom_sortie="saisie-planche-ines.png", quand="aujourd’hui"):
    """Planche de la saisie pour un prénom et une heure d'envoi (série par métier, 12/12 soir)."""
    global BANC
    BANC = SORTIE / "banc" / nom_sortie.replace(".png", "")
    BANC.mkdir(parents=True, exist_ok=True)
    NOTE_ = f"C’est noté : le SMS partira {quand} à {heure}."   # « demain à 10:00 » : envoi reporté (restaurant, 21:40)
    # 0 réf. Claire active · 1-4 Inès active lettre à lettre · 5 réf. Claire inactive · 6 Inès inactive
    # 7 réf. note 12:42 · 8 note 19:30
    ines = [prenom[:k] for k in range(1, len(prenom) + 1)]
    etats = [dict(tel=NUMERO, pre="Claire", focus="pre")]
    etats += [dict(tel=NUMERO, pre=x, focus="pre") for x in ines]
    etats += [dict(tel=NUMERO, pre="Claire"), dict(tel=NUMERO, pre=prenom)]
    etats += [dict(dis=True, info=VRAI_NOTE), dict(dis=True, info=NOTE_)]
    # v2 (retour du coordinateur) : le texte d'exemple « Julie » ne doit jamais se lire ; l'état envoyé garde le
    # numéro et « Inès » au-dessus de « C’est noté »
    # 9 réf. prénom vide AVEC exemple · 10 prénom vide SANS exemple · 11 état envoyé (numéro, Inès, confirmation)
    etats += [dict(dis=True), dict(dis=True, php=""), dict(tel=NUMERO, pre=prenom, info=NOTE_)]
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["docker", "cp", "vokio_client:/app/.next/static", t], check=True, capture_output=True)
        pngs = rendre(Path(t) / "static", etats)
    journal = []
    # étalonnage global (pour mémoire) : le banc entier contre la vraie capture
    for k, vraie in ((0, "saisie-20.png"), (len(ines) + 1, "saisie-pleine.png"), (len(ines) + 3, "saisie-note.png")):
        p, mx, part = ecart(Image.open(pngs[k]).convert("RGB"), Image.open(REP / vraie).convert("RGB"))
        journal.append({"etalonnage_formulaire_entier": vraie, "psnr_db": round(p, 1), "ecart_max": mx, "part_pixels_plus_16": round(part, 5)})
    # bande du champ prénom : union des différences Claire / chacune des formes d'Inès (champ actif)
    L = len(ines)
    bs = [bande(Image.open(pngs[0]).convert("RGB"), Image.open(pngs[k]).convert("RGB")) for k in range(1, L + 1)]
    b0, b1 = min(b[0] for b in bs), max(b[1] for b in bs)
    nouveaux = [monter(REP / "saisie-20.png", pngs[0], pngs[1 + i], b0, b1, f"prenom-{x}", journal) for i, x in enumerate(ines)]
    c0, c1 = bande(Image.open(pngs[L + 1]).convert("RGB"), Image.open(pngs[L + 2]).convert("RGB"))
    pleine = monter(REP / "saisie-pleine.png", pngs[L + 1], pngs[L + 2], c0, c1, "pleine", journal)
    presse = monter(REP / "saisie-presse.png", pngs[L + 1], pngs[L + 2], c0, c1, "presse", journal)
    d0, d1 = bande(Image.open(pngs[L + 3]).convert("RGB"), Image.open(pngs[L + 4]).convert("RGB"))
    note = monter(REP / "saisie-note.png", pngs[L + 3], pngs[L + 4], d0, d1, "note-19h30", journal)
    # champ prénom vide SANS texte d'exemple, monté sur les 15 vraies captures de la frappe du numéro
    e0, e1 = bande(Image.open(pngs[L + 5]).convert("RGB"), Image.open(pngs[L + 6]).convert("RGB"))
    sans = [monter(REP / f"saisie-{n:02d}.png", pngs[L + 5], pngs[L + 6], e0, e1, f"sans-exemple-{n:02d}", journal) for n in range(15)]
    # état envoyé : rendu du banc entier (le banc redonne la vraie capture de cet état à 62,7 dB, voir étalonnage)
    envoye = Image.open(pngs[L + 7]).convert("RGB")
    p_, mx_, _ = ecart(envoye.crop((0, 0, envoye.width, 700)), Image.open(REP / "saisie-presse.png").convert("RGB").crop((0, 0, envoye.width, 700)))
    journal.append({"etat": "envoye (banc entier)", "haut_du_formulaire_contre_saisie-presse_psnr_db": round(p_, 1), "ecart_max": mx_})
    envoye.save(BANC / "envoye.png")
    # planche : 00-14 le numéro (vraies captures, prénom sans exemple), 15-18 Inès, pleine, presse, envoyé
    ims = [net(x) for x in sans]
    ims += [net(x) for x in nouveaux] + [net(pleine), net(presse), net(envoye)]
    planche = Image.new("RGB", (ims[0].width, H * len(ims)), (244, 241, 232))
    for k, im in enumerate(ims):
        planche.paste(im, (0, H * k))
    planche.save(SORTIE / nom_sortie)
    for nom, im in (("prenom-complet", nouveaux[-1]), ("pleine", pleine), ("presse", presse), ("note", note)):
        im.save(BANC / f"monte-{nom}.png")
    (BANC / "journal.json").write_text(json.dumps(journal, ensure_ascii=False, indent=1))
    print(json.dumps(journal, ensure_ascii=False, indent=1))
    print("écrit :", SORTIE / nom_sortie, planche.size, len(ims), "états")


if __name__ == "__main__":
    # saisie_ines.py [prénom heure nom_de_sortie]   (sans argument : Inès, 19:30, la planche de l'onglerie)
    if len(sys.argv) == 5:
        main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
    elif len(sys.argv) == 4:
        main(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        main()
