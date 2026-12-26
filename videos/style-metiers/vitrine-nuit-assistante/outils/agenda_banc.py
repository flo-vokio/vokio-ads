#!/usr/bin/env python3
"""Agenda de app.vokio.fr pour « Vitrine de nuit · assistante » (garage, 24/12/2026) : la journée du vendredi 18 décembre,
avant et après le rendez-vous que l'assistante vient de poser.

    /root/.pwtest/bin/python /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/agenda_banc.py

Méthode (celle de vitrine-nuit/outils/saisie_ines.py, sans la production : aucune requête vers app.vokio.fr, aucune
écriture) : CSS et polices COMPILÉES de l'app copiées du conteneur `vokio_client` (`docker cp`, lecture seule) +
balisage de la vue « jour » de src/components/AgendaPro.tsx recopié classe pour classe (en-tête ‹ › date, « Revenir à
aujourd'hui » puisque le jour affiché n'est pas aujourd'hui, bascule JOUR / SEMAINE, colonne des heures, grille de
52 px par heure, blocs de rendez-vous : prénom en font-medium, « HH:MM · prestation » en opacity-70).
Données fictives : Garage du Rond-Point, prénoms d'exemple sans « Julie ».
Sorties (film/assets/captures/) : agenda-avant.png (sans le nouveau rendez-vous), agenda-apres.png (avec),
agenda-bloc.png (le bloc seul, pour l'animation de pose) et agenda-bloc.json (sa position dans l'image, en px).
"""
import json
import sys
import re
import subprocess
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chemins as C  # noqa: E402  (métier : VNA_METIER)

ICI = Path(__file__).resolve().parent.parent
SORTIE = C.FILM / "assets" / "captures"
L, HCSS, DPR = 487, 402, 1.75   # écran de la tablette : 852 × 704 px du film = 487 × 402 px CSS à 1,75× (la date tient sur une ligne)
HOUR_PX, DEBUT, FIN = 52, 8 * 60, 19 * 60 + 30   # AgendaPro : HOUR_PX 52 ; horaires du garage 8 h à 19 h 30
JOUR = "vendredi 15 janvier"   # audit série : campagne de janvier 2027 (jeudi 14 au soir → vendredi 15)       # frJour : « vendredi 18 décembre », capitale par first-letter:uppercase

# (début en minutes, durée, prénom, prestation, nouveau ?)
RDV = [(8 * 60, 60, "Karim", "Diagnostic freinage", True),
       (9 * 60 + 15, 75, "Sophie", "Vidange + filtres", False),
       (10 * 60 + 45, 90, "Thomas", "Pneus avant + géométrie", False),
       (14 * 60, 120, "Nadia", "Révision 60 000 km", False)]
HAUT = None                         # heure placée en haut de l'écran (None : le haut de la grille, comme le garage)
# déclinaisons : l'agenda du métier vient de sa fiche (fiche-<métier>.json, clé agenda_banc)
_F = json.loads(C.FICHE.read_text()) if C.FICHE.exists() else {}
if "agenda_banc" in _F:
    _A = _F["agenda_banc"]
    hm = lambda x: int(x.split(":")[0]) * 60 + int(x.split(":")[1])
    DEBUT, FIN, JOUR, HAUT = hm(_A["debut"]), hm(_A["fin"]), _A["jour"], _A.get("haut")
    RDV = [(hm(d), dur, nom, quoi, bool(neuf)) for d, dur, nom, quoi, neuf in _A["rdv"]]

fmt = lambda mn: f"{mn // 60:02d}:{mn % 60:02d}"


def carte(avec_nouveau):
    haut = (FIN - DEBUT) / 60 * HOUR_PX
    heures = list(range(DEBUT - DEBUT % 60 + (60 if DEBUT % 60 else 0), FIN + 1, 60))
    h_lab = "".join(f'<div class="absolute -translate-y-1/2 font-mono text-[10px] text-faint" style="top:{(h - DEBUT) / 60 * HOUR_PX}px">{fmt(h)}</div>' for h in heures)
    lignes = "".join(f'<div class="absolute left-0 right-0 border-t border-noir/[0.06]" style="top:{(h - DEBUT) / 60 * HOUR_PX}px"></div>' for h in heures)
    blocs = ""
    for s, d, nom, quoi, neuf in RDV:
        if neuf and not avec_nouveau:
            continue
        top, h = (s - DEBUT) / 60 * HOUR_PX, max(18, d / 60 * HOUR_PX - 2)
        blocs += (f'<div {"id=\"neuf\" " if neuf else ""}class="absolute rounded-md px-1.5 py-1 overflow-hidden text-[11px] leading-tight text-noir select-none cursor-grab" '
                  f'style="top:{top}px;height:{h}px;left:0%;width:calc(100% - 2px);background:rgba(239,164,36,0.20);border:1px solid rgba(239,164,36,0.55)">'
                  f'<span class="block truncate font-medium">{nom}</span><span class="block truncate opacity-70">{fmt(s)} · {quoi}</span></div>')
    return f"""<div class="card-v p-4 sm:p-5">
  <div class="flex items-center justify-between gap-3 mb-4 flex-wrap">
    <div class="flex items-center gap-1.5">
      <button type="button" class="w-11 h-11 rounded-lg flex items-center justify-center text-faint">‹</button>
      <button type="button" class="w-11 h-11 rounded-lg flex items-center justify-center text-faint">›</button>
      <span class="text-sm text-noir ml-1 first-letter:uppercase">{JOUR}</span>
      <button type="button" class="ml-1 inline-flex items-center min-h-[44px] font-mono text-[10px] uppercase tracking-wide px-2 rounded text-solaire-ink">Revenir à aujourd&apos;hui</button>
    </div>
    <div class="flex items-center gap-1 rounded-lg p-0.5" style="background:rgb(var(--ink) / 0.06)">
      <button type="button" class="min-h-[44px] px-4 rounded-md font-mono text-[10px] uppercase tracking-wide transition-colors" style="background:rgb(var(--solaire2) / 0.22);color:rgb(var(--ink));font-weight:500">jour</button>
      <button type="button" class="min-h-[44px] px-4 rounded-md font-mono text-[10px] uppercase tracking-wide transition-colors" style="color:rgb(var(--ink) / 0.74)">semaine</button>
    </div>
  </div>
  <div class="overflow-x-auto pb-3"><div class="flex">
    <div class="shrink-0 w-11 pt-6"><div class="relative" style="height:{haut}px">{h_lab}</div></div>
    <div class="flex-1 flex gap-1"><div class="flex-1 min-w-0">
      <div class="h-6 text-center font-mono text-[10px] uppercase tracking-wide text-faint"></div>
      <div class="relative rounded-lg cursor-cell" style="height:{haut}px;background:rgba(var(--ink-rgba),0.02)">{lignes}{blocs}</div>
    </div></div>
  </div></div>
</div>"""


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["docker", "cp", "vokio_client:/app/.next/static", t], check=True, capture_output=True)
        statique = Path(t) / "static"
        css = sorted(p.name for p in (statique / "css").glob("*.css"))
        tout = "".join((statique / "css" / c).read_text() for c in css)
        vars_ = " ".join(sorted(set(re.findall(r"\.(__variable_[a-z0-9]+)\{--font-", tout))))
        assert vars_.count("__variable_") == 3, vars_
        for cl in ("first-letter\\:uppercase", "border-noir\\/\\[0\\.06\\]", "text-\\[11px\\]", "card-v", "text-solaire-ink"):
            assert cl.replace("\\", "") in tout.replace("\\", ""), f"classe absente de la CSS de l'app : {cl}"
        liens = "".join(f'<link rel="stylesheet" href="http://banc.test/_next/static/css/{c}">' for c in css)
        with sync_playwright() as p:
            nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"])
            ctx = nav.new_context(viewport={"width": L, "height": HCSS}, device_scale_factor=DPR, locale="fr-FR",
                                  timezone_id="Europe/Paris", color_scheme="light", has_touch=True, is_mobile=False)

            def servir(route):
                u = route.request.url
                if "/_next/static/" in u:
                    f = statique / u.split("/_next/static/", 1)[1].split("?")[0]
                    route.fulfill(status=200, body=f.read_bytes(), content_type="text/css" if f.suffix == ".css" else "font/woff2")
                else:
                    route.abort()          # rien d'autre ne sort du navigateur
            ctx.route("**/*", servir)
            for nom, avec in (("avant", False), ("apres", True)):
                html = (f'<!doctype html><html lang="fr" class="{vars_}" data-theme="light"><head><meta charset="utf-8">'
                        f'<meta name="viewport" content="width=device-width, initial-scale=1">{liens}</head>'
                        f'<body class="bg-ground"><main class="p-3" style="min-height:1400px">{carte(avec)}</main></body></html>')
                pg = ctx.new_page()
                pg.set_content(html, wait_until="networkidle")
                pg.evaluate("document.fonts.ready")
                pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important}")
                pg.wait_for_timeout(300)
                # v10 : la page est défilée jusqu'à la grille (comme un agenda qu'on a fait glisser) : l'en-tête et le
                # bouton « Revenir à aujourd'hui » sont hors de l'écran, jamais coupés au bord du cadre
                # (v11 : décalage fixe de la page plutôt qu'un défilement : identique avant et après, au pixel)
                if HAUT:     # l'heure HAUT à la même place que le 08:00 du garage (22 px CSS sous le haut de l'écran)
                    pg.evaluate("""(h) => { window.scrollTo(0, 0); const lab = [...document.querySelectorAll('.font-mono.text-faint')].find(e => e.textContent.trim() === h);
                        const r = lab.getBoundingClientRect(); document.querySelector('main').style.marginTop = (-(r.top + r.height / 2 - 22)) + 'px'; }""", HAUT)
                else:
                    pg.evaluate("""() => { window.scrollTo(0, 0); const g = document.querySelector('.pt-6');
                        const top = g.getBoundingClientRect().top + 2; document.querySelector('main').style.marginTop = (-top) + 'px'; }""")
                pg.wait_for_timeout(100)
                pg.screenshot(path=str(SORTIE / f"agenda-{nom}.png"))
                if avec:
                    b = pg.locator("#neuf").bounding_box()
                    pg.locator("#neuf").screenshot(path=str(SORTIE / "agenda-bloc.png"))
                    (SORTIE / "agenda-bloc.json").write_text(json.dumps({k: round(v * DPR, 1) for k, v in b.items()}))
                    print("bloc", {k: round(v * DPR, 1) for k, v in b.items()})
                pg.close()
            nav.close()
    # v11 : la position du bloc est relevée SUR LES IMAGES (différence avant / après), pas par le navigateur : la boîte
    # renvoyée après le défilement était décalée de 23 px (la case de Karim tombait à 07:44 dans le film)
    import numpy as np
    from PIL import Image
    av = np.asarray(Image.open(SORTIE / "agenda-avant.png").convert("RGB")).astype(int)
    ap = Image.open(SORTIE / "agenda-apres.png").convert("RGB")
    m = np.abs(av - np.asarray(ap).astype(int)).max(axis=2) > 6
    ys, xs = np.where(m)
    x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
    ap.crop((x0, y0, x1, y1)).save(SORTIE / "agenda-bloc.png")
    (SORTIE / "agenda-bloc.json").write_text(json.dumps({"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}))
    print("bloc relevé sur les images", {"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0})
    print("ok", SORTIE)


if __name__ == "__main__":
    main()
