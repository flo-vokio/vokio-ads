#!/usr/bin/env python3
"""Instants calculés par la composition elle-même (même géométrie que l'image) : entrée de chaque passant dans une
épingle. Écrit son/evenements.json, lu par outils/son.py.

    /root/.pwtest/bin/python outils/evenements.py
"""
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--disable-gpu", "--allow-file-access-from-files"])
    pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((ICI / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=100)
    ev = pg.evaluate("window.__evenements()")
    nav.close()
(ICI / "son").mkdir(exist_ok=True)
(ICI / "son" / "evenements.json").write_text(json.dumps(ev, ensure_ascii=False, indent=1))
print(json.dumps(ev, ensure_ascii=False))
