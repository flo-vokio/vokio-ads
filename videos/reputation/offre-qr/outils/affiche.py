#!/usr/bin/env python3
"""L'affiche de comptoir RÉELLE de l'outil vokio.fr/avis/qr-code/ (dépôt du site, servi en local), au nom de
« Institut Camélia », dont le QR code encode https://vokio.fr/avis/qr-code/ (demande du 28/12/2026 : celui qui scanne la
pub arrive sur l'outil).

    python3 -m http.server 8765 --bind 127.0.0.1 --directory /opt/vokio-site-repo &      # le site, en local
    /root/.pwtest/bin/python /opt/vokio-ads/videos/reputation/offre-qr/outils/affiche.py

L'outil refuse un lien qui n'est pas un lien Google (règle « lienAvisValide ») : on appelle donc SA propre fonction
QRCode.toString avec exactement ses réglages (marge 0, correction M, #262019 sur blanc), puis on remplit la zone
#qr-code comme il le fait ; nom et phrase passent par ses vrais champs. Toute requête hors 127.0.0.1 est bloquée (aucun
beacon, aucune écriture). Écrit assets/affiche.png (capture de #qr-affiche à 3×) et assets/affiche.json (taille, QR).
v2 : écrit d'abord assets/affiche-vide.png, l'état réel de l'affiche avant toute saisie (« Votre établissement »,
zone du QR code vide), même cadre et même taille ; le film la montre sous le champ puis la remplit au nom choisi.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
URL_QR = "https://vokio.fr/avis/qr-code/"
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
    pg = nav.new_page(viewport={"width": 1280, "height": 1600}, device_scale_factor=3)
    pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("http://127.0.0.1:8765/") else r.abort())
    pg.goto("http://127.0.0.1:8765/avis/qr-code/", wait_until="networkidle")
    pg.wait_for_function("!!window.QRCode", timeout=20000)
    vide = pg.locator("#qr-affiche"); vide.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
    vide.screenshot(path=str(ICI / "assets" / "affiche-vide.png"))     # l'état vide, tel que l'outil l'affiche
    pg.evaluate("document.getElementById('qr-texte').open = true")      # depuis la v2 du site, le nom est dans un volet repliable
    pg.fill("#qr-nom", "Institut Camélia")
    pg.evaluate("""(u) => new Promise((ok, ko) => QRCode.toString(u, {type: 'svg', margin: 0, errorCorrectionLevel: 'M',
        color: {dark: '#262019', light: '#ffffff'}}, (err, svg) => { if (err) return ko(err);
        const z = document.getElementById('qr-code'); z.innerHTML = svg; ok(); }))""", URL_QR)
    el = pg.locator("#qr-affiche"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
    el.screenshot(path=str(ICI / "assets" / "affiche.png"))
    b = el.bounding_box(); q = pg.locator("#qr-code svg").bounding_box()
    info = {"url_qr": URL_QR, "nom": pg.inner_text("#qr-affiche-nom"), "phrase": pg.inner_text("#qr-affiche-phrase"),
            "affiche_css": b, "qr_css": {k: q[k] - (b[k] if k in ("x", "y") else 0) for k in q}, "echelle": 3}
    (ICI / "assets" / "affiche.json").write_text(json.dumps(info, ensure_ascii=False, indent=1))
    print(json.dumps(info, ensure_ascii=False))
    nav.close()
