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
    "acc_sortie": 2.05,                         # « Votre QR code / d'avis Google. / Gratuit. » entière dès l'image 0
    "tel": 2.25,                                # l'iPhone monte (0,75 s), viseur flou puis mise au point
    "leg1": 2.55, "leg1_sortie": 4.45,          # « Votre client scanne. »
    "reconnu": 3.30, "toucher": 4.10, "web": 4.40,
    "leg2": 4.85, "leg2_sortie": 6.95,          # « Il laisse son avis. »
    "etoiles": 5.15, "publier": 6.15, "tel_sortie": 6.55,
    "flou": 6.85, "flou_mi": 7.05, "flou_fin": 7.35,                  # changement de plan sous un court flou
    "tapez": 7.25, "tapez_sortie": 9.15,        # « Tapez votre nom. »
    "outil": 7.35, "frappe": 7.75, "pas": 0.055, "trouver": 8.80, "resultat": 9.00, "choisi": 9.40,
    "prete": 9.50,                              # « Votre affiche est prête. »
    "recul": 11.40, "fin": 11.55,         # recul : la caméra part vers la fin pendant la sortie de « prête »
    
    "com": 11.90, "com_txt": 11.90, "touche1": 12.60, "touche2": 12.80, "envoi": 13.10,   # fin « commentaire »
    "g_titre": 11.90, "g_cta": 12.50, "g_pied": 12.70,                                    # fin « publicité »
    "duree_commentaire": 16.2, "duree_publicite": 16.8,
}
for fin in ("commentaire", "publicite"):
    d = ICI / f"film-{fin}"
    (d / "assets").mkdir(parents=True, exist_ok=True)
    for a in ("fonts",):
        if (d / "assets" / a).exists(): shutil.rmtree(d / "assets" / a)
        shutil.copytree(ICI / "source" / "assets" / a, d / "assets" / a)
    for a in ("gsap.min.js", "affiche.png", "affiche-vide.png"):
        shutil.copy(ICI / "source" / "assets" / a, d / "assets" / a)
    h = (ICI / "source" / "index.html").read_text()
    h = re.sub(r'data-duration="[0-9.]+"', f'data-duration="{M["duree_" + fin]}"', h)
    (d / "index.html").write_text(h)
    (d / "fin.js").write_text("window.FIN = " + json.dumps({"fin": fin, "minutage": M}, ensure_ascii=False, indent=1) + ";\n")
(ICI / "minutage.json").write_text(json.dumps(M, ensure_ascii=False, indent=1) + "\n")
print("ok", M["duree_commentaire"], M["duree_publicite"])
