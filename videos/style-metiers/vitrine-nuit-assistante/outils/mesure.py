#!/usr/bin/env python3
"""Mesure RÉELLE des durées lisibles sur le MP4 rendu (« Vitrine de nuit · assistante », garage).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/mesure.py <film.mp4>

Méthode de vitrine-nuit/outils/mesure.py : pour chaque texte, une image de référence (texte entier) donne le masque de
ses pixels (clair sur la nuit, sombre sur l'ivoire, sombre dans le bloc de l'agenda ou la bulle du SMS) ; on lit tout
le film en flux (540 × 960) et on compte, autour de la référence, les images consécutives où ≥ 90 % des pixels du
masque sont là : la durée lisible réelle (révélation et sortie exclues).
Règle de la série pour une phrase : 0,25 s par mot + 0,6 s, entre 1,2 et 2,4 s ; tolérance mesurée −0,1 / +0,25 s.
Images figées : plus longue suite d'images quasi identiques (écart moyen < 0,15 niveau), hors carte de fin.
Sortie : tableau + images/mesures.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils")
import mesure as VN  # noqa: E402  (image, masque, present : lecture seule)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chemins as C  # noqa: E402  (métier : VNA_METIER)

W, H, FPS = 540, 960, 30


def mots(*l):
    return sum(len([w for w in x.replace(" :", "").split() if re.search(r"\w", w)]) for x in l)


def tenue(n):
    return min(2.4, max(1.2, 0.25 * n + 0.6))


def present(img, zm, genre):
    """Comme vitrine-nuit (clair : sans tolérance) ; texte SOMBRE (bloc de l'agenda, bulle du SMS, carte de fin) : la zone
    doit être surtout claire (sinon c'est la nuit, pas le fond du texte) et chaque pixel du texte est cherché à 8 px
    près (demi-résolution) : la lente approche (×1,08 sur l'iPhone, ×1,025 sur la tablette) déplace les lettres."""
    if genre == "clair":
        return VN.present(img, zm, genre)
    if genre == "sombre_jour":             # v3 : encre sombre sur la façade de jour (texte DOM immobile : 1 px de tolérance)
        (x0, y0, x1, y1), m = zm
        ok = img[y0:y1, x0:x1].mean(axis=2) < 90
        for ax in (0, 1):
            o = ok.copy()
            for d in range(1, 2):
                o |= np.roll(ok, d, axis=ax) | np.roll(ok, -d, axis=ax)
            ok = o
        return (ok & m).sum() / max(1, m.sum())
    if genre == "clair_mobile":            # texte clair sur un objet qui s'approche lentement (l'écran d'appel ×1,035)
        (x0, y0, x1, y1), m = zm
        ok = img[y0:y1, x0:x1].mean(axis=2) > 185
        for ax in (0, 1):
            o = ok.copy()
            for d in range(1, 9):
                o |= np.roll(ok, d, axis=ax) | np.roll(ok, -d, axis=ax)
            ok = o
        return (ok & m).sum() / max(1, m.sum())
    (x0, y0, x1, y1), m = zm
    z = img[y0:y1, x0:x1]; lum = z.mean(axis=2)
    if (lum > 170).mean() < 0.5:
        return 0.0
    ok = lum < 110
    for ax in (0, 1):
        o = ok.copy()
        for d in range(1, 9):
            o |= np.roll(ok, d, axis=ax) | np.roll(ok, -d, axis=ax)
        ok = o
    return (ok & m).sum() / max(1, m.sum())


def main(film):
    s = (C.FILM / "minutage.js").read_text()
    M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    f = json.loads(C.FICHE.read_text())
    v, r, c, so, T, R, F = (M[k] for k in ("voisine", "retour", "comptoir", "sortie", "tel", "resultat", "fin"))
    # (nom, zone x0 y0 x1 y1 en px 1080 × 1920, genre, instant de référence, règle (s) ou None)
    A = M["appel"]; DL = M["dialogue"]
    E = [("accroche « %s %s »" % tuple(f["accroche"]), (100, 270, 940, 640), "clair", 0.4, 1.6),
         ("écran d'appel : « %s »" % f["nom"], (200, 790, 880, 880), "clair_mobile", A["decroche"] + 1.0, 1.2),
         ("« À sa place, Vokio décroche. »", (100, 270, 940, 480), "clair", r["legende"] + 1.0, tenue(mots(*f["decroche"]))),
         ("sous-titre 1 « %s »" % " ".join(f["dialogue"][0]), (100, 270, 940, 520), "clair", DL[0]["t"] + 1.0, tenue(mots(*f["dialogue"][0]))),
         ("sous-titre 2 « %s »" % " ".join(f["dialogue"][1]), (100, 270, 940, 520), "clair", DL[1]["t"] + 1.0, tenue(mots(*f["dialogue"][1]))),
         ("sous-titre 3 « %s »" % " ".join(f["dialogue"][2]), (100, 270, 940, 520), "clair", DL[2]["t"] + 1.0, tenue(mots(*f["dialogue"][2]))),
         ("bloc de l'agenda en gros plan (%s)" % f["client"], (290, int(547 + 1.7 * c["bloc"]["y"]), 760, int(547 + 1.7 * c["bloc"]["y"] + min(140, 1.7 * c["bloc"]["height"] - 20))), "sombre", c["pose"] + 0.8, 1.2),
         ("SMS (texte de la bulle)", (190, 860, 800, 1300), "bulle", T["tel"] + 2.5, 4.5),
         ("« %s %s »" % tuple(f["matin"]), (100, 270, 720, 475) if f.get("jour_lendemain") else (100, 270, 940, 520),
          "sombre_jour" if f.get("jour_lendemain") else "clair", R["legende"] + 1.2, tenue(mots(*f["matin"]))),   # v3 : encre sombre de jour
         ("fin : wordmark, décroche., prix, adresse", (100, 280, 980, 1060), "sombre", M["duree"] - 0.3, 2.9)]
    refs = {}
    for nom, zone, genre, tr, _ in E:
        refs[nom] = (VN.masque(VN.image(film, tr), zone, {"clair_mobile": "clair", "sombre_jour": "sombre"}.get(genre, genre)), genre)
    proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", film, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    scores = {nom: [] for nom in refs}
    diffs, prev, n = [], None, 0
    while True:
        raw = proc.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        img = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.int16)
        for nom, (zm, genre) in refs.items():
            scores[nom].append(present(img, zm, genre))
        g = img.mean(axis=2)
        diffs.append(99.0 if prev is None else float(np.abs(g - prev).mean()))
        prev = g
        n += 1
    out = []
    for nom, zone, genre, tr, regle in E:
        sc = scores[nom]; k0 = int(round(tr * FPS)); a = b = k0
        while a > 0 and sc[a - 1] >= 0.9:
            a -= 1
        while b < len(sc) - 1 and sc[b + 1] >= 0.9:
            b += 1
        d = (b - a + 1) / FPS
        phrase = nom.startswith("«")
        ok = regle is None or (d >= regle - 0.1 - 1e-6 and (not phrase or d <= regle + 0.25 + 1e-6))
        out.append({"texte": nom, "de": round(a / FPS, 2), "a": round((b + 1) / FPS, 2), "lisible_s": round(d, 2),
                    "regle_s": regle, "ok": ok})

    def plus_long(d, a, b, seuil=0.15):
        best, cur, bd = 0, 0, a
        for k in range(a, b):
            if d[k] < seuil:
                cur += 1
                if cur > best:
                    best, bd = cur, k - cur + 1
            else:
                cur = 0
        return best / FPS, bd / FPS
    fige, fige_t = plus_long(diffs, 1, int(F["mot"] * FPS))
    fige_fin, _ = plus_long(diffs, int(F["mot"] * FPS), n)
    res = {"film": film, "images": n, "duree_s": round(n / FPS, 2), "textes": out,
           "plus_long_fige_s": round(fige, 2), "plus_long_fige_a_s": round(fige_t, 2), "plus_long_fige_fin_s": round(fige_fin, 2)}
    (C.IMAGES / "mesures.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(f"{n} images · {n / FPS:.2f} s")
    for o in out:
        print(f"  {o['texte']:<64} {o['de']:>6.2f} → {o['a']:>6.2f}  lisible {o['lisible_s']:.2f} s"
              + (f"  (règle {o['regle_s']:.2f} s) {'OK' if o['ok'] else 'HORS RÈGLE'}" if o["regle_s"] else ""))
    print(f"  image figée la plus longue (hors fin) : {fige:.2f} s à {fige_t:.2f} s · sur la carte de fin : {fige_fin:.2f} s")


if __name__ == "__main__":
    main(sys.argv[1])
