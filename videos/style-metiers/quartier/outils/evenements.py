#!/usr/bin/env python3
"""Instants calculés par la composition elle-même (même géométrie que l'image) : entrée de chaque passant dans une
épingle (son/<métier>/evenements.json, lu par outils/son.py) et zones de mesure de l'iPhone posé
(son/<métier>/mesures.json, lues par outils/controle.py).

    /root/.pwtest/bin/python outils/evenements.py <métier>      (après outils/decliner.py <métier>)
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
metier = sys.argv[1]
D = Path(f"/dev/shm/quartier-{metier}")
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--allow-file-access-from-files"])
    pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((D / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=100, timeout=20000)
    ev = pg.evaluate("window.__evenements()")
    mes = pg.evaluate("window.__mesures")
    nav.close()
(ICI / "son" / metier).mkdir(parents=True, exist_ok=True)
(ICI / "son" / metier / "evenements.json").write_text(json.dumps(ev, ensure_ascii=False, indent=1))
(ICI / "son" / metier / "mesures.json").write_text(json.dumps(mes, ensure_ascii=False, indent=1))
print(json.dumps(ev, ensure_ascii=False), mes)
