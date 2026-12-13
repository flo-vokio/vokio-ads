#!/usr/bin/env python3
"""Construit le film d'un métier (série « Le point solaire ») depuis le gabarit commun et la fiche du métier.

    python3 outils/construire.py <métier>            → films/<métier>/ (index.html, minutage.js, ancres.js, assets, son/journal.json)

Étapes : gabarit.html + metiers/<métier>.json + outils/decors.py → index.html (instants des plans provisoires) ;
polices et captures copiées (planche du prénom : outils/prenom.py, à lancer avant si elle manque) ; outils/mesurer.py
(ancres) ; node outils/journal.js (instants calculés) ; puis les fenêtres des plans (data-start/data-duration) sont
recalées sur ces instants. Les fichiers de films/<métier>/ sont GÉNÉRÉS : ne pas les éditer.
"""
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI / "outils"))
import decors  # noqa: E402

FINE = " "


def slug(s):
    return unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()


def html(s):
    return s.replace(FINE + ":", "&#8239;:").replace(" ", "&nbsp;")


def construire(code):
    m = json.loads((ICI / "metiers" / f"{code}.json").read_text())
    svg, mur_porte, anims, sons, rayures = decors.decor(m["decor"], m["cloche"])
    film = ICI / "films" / code
    (film / "son").mkdir(parents=True, exist_ok=True)
    (film / "assets" / "captures").mkdir(parents=True, exist_ok=True)
    shutil.copytree(ICI / "assets" / "fonts", film / "assets" / "fonts", dirs_exist_ok=True)
    planche = f"saisie-planche-{slug(m['prenom'])}.png"
    for f in (planche, "note-ligne.png"):
        src = ICI / "assets" / "captures" / f
        assert src.exists(), f"capture absente : {src} (lancer outils/prenom.py {m['prenom']})"
        shutil.copy2(src, film / "assets" / "captures" / f)
    shutil.copy2(ICI / "minutage.js", film / "minutage.js")
    shutil.copy2(ICI / "assets" / "gsap.min.js", film / "assets" / "gsap.min.js")   # GSAP local : le rendu ne dépend pas du réseau

    v1_l1 = f"{m['conc_intro']}{FINE}: {m['conc_note']}"
    v1_l2 = f"et {m['conc_avis']} avis."
    meta = dict(m, v1=f"{v1_l1} {v1_l2}", anims=anims, sons=sons, rayures=rayures)
    rempl = {
        "CODE": code, "NOTE": m["note"], "AVIS": str(m["avis"]), "V1_L1": html(v1_l1), "V1_L2": v1_l2, "V2": m["v2"],
        "ETAB": m["etab"], "CONC_NOM": m["conc_nom"], "CONC_NOTE": m["conc_note"], "CONC_AVIS": str(m["conc_avis"]),
        "C1_L1": m["p3"][0], "C1_L2": m["p3"][1], "D1_L1": m["p4"][0], "D1_L2": m["p4"][1],
        "E1_L1": m["p5"][0], "E1_L2": html(m["p5"][1]), "PLANCHE": planche, "DECOR": svg, "MUR_PORTE": mur_porte,
        "SMS": m["sms"], "LIEN": m["lien"], "INITIALE": m["prenom"][0], "CLIENT": m["client"],
        "METIER_JSON": json.dumps(meta, ensure_ascii=False),
    }
    g = (ICI / "gabarit.html").read_text()
    for k, v in rempl.items():
        g = g.replace("{{" + k + "}}", v)
    assert "{{" not in g, re.findall(r"\{\{\w+\}\}", g)
    (film / "index.html").write_text(g)
    (film / "ancres.js").write_text("window.ANCRES = {};\n") if not (film / "ancres.js").exists() else None

    subprocess.run(["/root/.pwtest/bin/python", str(ICI / "outils" / "mesurer.py"), str(film)], check=True)
    j = subprocess.run(["node", str(ICI / "outils" / "journal.js"), str(film)], check=True, capture_output=True, text=True).stdout
    (film / "son" / "journal.json").write_text(j)
    d = json.loads(j)
    T = d["T"]
    D = round(T["duree"], 4)
    sec = {"s-mention": (0, D), "s-acc": (0, T["acc"]["sortie"] + 0.3),
           "s-vois": (T["vois"]["p1"] - 0.05, T["vois"]["sortie"] + 0.35),
           "s-salon": (T["salon"]["dessin"] - 0.05, T["salon"]["sortie"] + 0.35),
           "s-geste": (T["geste"]["p"] - 0.05, T["geste"]["sortie"] + 0.35),
           "s-deux": (T["deux"]["horloge"] - 0.05, T["tel"]["sortie"] + 0.4),
           "s-tel": (T["tel"]["monte"] - 0.05, T["tel"]["sortie"] + 0.55),
           "s-cpt": (T["cpt"]["fiche"] - 0.05, T["cpt"]["sortie"] + 0.4),
           "s-fin": (T["fin"]["mot"] - 0.05, D)}
    g = (film / "index.html").read_text()
    g = re.sub(r'(<div id="root" data-composition-id="main" data-start="0" data-duration=")[^"]*"', lambda x: x.group(1) + f'{D}"', g)
    for k, (a, b) in sec.items():
        g, n = re.subn(rf'(<section id="{k}" class="scene clip" data-start=")[^"]*(" data-duration=")[^"]*"',
                       lambda x: f"{x.group(1)}{a:.4f}{x.group(2)}{min(b, D) - a:.4f}\"", g)
        assert n == 1, k
    (film / "index.html").write_text(g)
    subprocess.run(["python3", str(ICI / "outils" / "minutage_md.py"), str(film)], check=True, capture_output=True)
    print(code, "durée", D, "s ·", round(D * 30), "images ·", "durées lisibles prévues :",
          {k: round(v, 2) for k, v in d["LU"].items()})
    return film


if __name__ == "__main__":
    for c in sys.argv[1:]:
        construire(c)
