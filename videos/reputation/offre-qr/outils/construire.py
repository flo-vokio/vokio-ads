#!/usr/bin/env python3
"""Fabrique les deux films à partir de source/index.html : film-commentaire/ et film-publicite/ (même film jusqu'à la
fin), avec le minutage UNIQUE ci-dessous, écrit aussi dans minutage.json (lu par outils/son.py).

    python3 /opt/vokio-ads/videos/reputation/offre-qr/outils/construire.py
"""
import json
import re
import shutil
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
# minutage (secondes) : 0-2 s accroche ; l'iPhone ; deux arguments ; la fin
M = {
    "acc_sortie": 2.05,            # « Votre QR code / d'avis Google. / Gratuit. » entière dès l'image 0
    "tel": 2.15,                   # l'iPhone monte (0,75 s), l'appareil photo cadre déjà l'affiche
    "reconnu": 3.25,               # cadre jaune autour du QR code, puis la pastille du lien
    "toucher": 4.10, "web": 4.40,  # le doigt sur la pastille, la page d'avis s'ouvre
    "etoiles": 5.15,               # 5 étoiles, une toutes les 0,17 s, puis Publier s'active
    "tel_sortie": 6.65,            # l'iPhone redescend (0,45 s)
    "arg1": 7.20, "arg1_sortie": 9.00,     # « Sans inscription. »
    "arg2": 9.40, "arg2_sortie": 11.40,    # « Il n'expire jamais. »
    "fin": 11.75,
    "com": 12.30, "touche1": 12.70, "touche2": 12.92, "envoi": 13.15, "com_txt": 13.35,   # fin « commentaire »
    "blanc": 11.80, "mot": 12.25,                                                        # fin « publicité »
    "duree": 15.9,
}
for fin in ("commentaire", "publicite"):
    d = ICI / f"film-{fin}"
    (d / "assets").mkdir(parents=True, exist_ok=True)
    for a in ("fonts",):
        if (d / "assets" / a).exists(): shutil.rmtree(d / "assets" / a)
        shutil.copytree(ICI / "source" / "assets" / a, d / "assets" / a)
    for a in ("gsap.min.js", "affiche.png"):
        shutil.copy(ICI / "source" / "assets" / a, d / "assets" / a)
    h = (ICI / "source" / "index.html").read_text()
    h = re.sub(r'data-duration="[0-9.]+"', f'data-duration="{M["duree"]}"', h)
    (d / "index.html").write_text(h)
    (d / "fin.js").write_text("window.FIN = " + json.dumps({"fin": fin, "minutage": M}, ensure_ascii=False, indent=1) + ";\n")
(ICI / "minutage.json").write_text(json.dumps(M, ensure_ascii=False, indent=1) + "\n")
print("ok", M["duree"])
