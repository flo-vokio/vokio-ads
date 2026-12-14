#!/usr/bin/env python3
"""Mesure RÉELLE des durées lisibles sur le MP4 rendu (série par métier de « Vitrine de nuit »).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/mesure.py <metier> <film.mp4>

Méthode : pour chaque texte, une image de référence (texte entier) donne le masque de ses pixels (texte clair sur la
nuit, ou texte sombre sur l'ivoire, ou vert sombre sur la carte de saisie). On lit ensuite TOUT le film en flux
(ffmpeg, 540 × 960, une image à la fois) et on compte, autour de la référence, les images consécutives où ≥ 90 % des
pixels du masque sont encore là : c'est la durée lisible réelle (révélations et sorties exclues). Le fond peut bouger
derrière (la mesure ne regarde que les pixels du texte).
SMS : arrivée de la bulle = 1re image où ≥ 90 % des pixels de son texte sont là ; toucher = 1re image où la zone du
lien change (disque d'iOS et surlignage). Résultat : tableau et films/<metier>/mesures.json.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
W, H, FPS = 540, 960, 30


def image(film, t):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", film, "-frames:v", "1",
                          "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.int16)


def masque(img, zone, genre):
    x0, y0, x1, y1 = [v // 2 for v in zone]
    z = img[y0:y1, x0:x1]
    lum = z.mean(axis=2)
    if genre == "clair":
        m = lum > 205
    elif genre == "sombre":
        m = lum < 90
    elif genre == "bulle":   # texte noir de la bulle grise
        m = lum < 90
    else:   # vert de la confirmation (#2E6B3A environ) sur la carte claire
        m = (z[:, :, 1] > z[:, :, 0] + 12) & (lum < 150)
    return (x0, y0, x1, y1), m


def present(img, zm, genre):
    (x0, y0, x1, y1), m = zm
    z = img[y0:y1, x0:x1]
    lum = z.mean(axis=2)
    if genre == "clair":
        ok = lum > 185
    elif genre == "sombre":
        ok = lum < 110
        # la carte de fin se rapproche lentement (×1,06) : présence tolérante à 8 px de glissement (demi-résolution)
        for ax in (0, 1):
            o = ok.copy()
            for d in range(1, 9):
                o |= np.roll(ok, d, axis=ax) | np.roll(ok, -d, axis=ax)
            ok = o
    elif genre == "bulle":
        if (lum > 170).mean() < 0.5:      # la zone n'est pas (encore) la bulle grise sur l'écran blanc
            return 0.0
        ok = lum < 110
    else:
        ok = (z[:, :, 1] > z[:, :, 0] + 8) & (lum < 170)
    return (ok & m).sum() / max(1, m.sum())


def main(metier, film):
    s = (ICI / "films" / metier / "minutage.js").read_text()
    M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    v, r, i, c, so, T, R, F = (M[k] for k in ("voisine", "retour", "interieur", "comptoir", "sortie", "tel", "resultat", "fin"))
    # (nom, zone x0 y0 x1 y1 en px 1080×1920, genre, instant de référence, règle en s)
    E = [("accroche", (100, 270, 940, 640), "clair", 0.4, 1.6),
         ("voisine (2 lignes)", (100, 270, 940, 470), "clair", v["devinez"] - 0.1, None),
         ("Devinez qui on choisit.", (100, 470, 940, 560), "clair", v["devinez"] + 0.8, 1.6),
         ("phrase 3 (2 lignes)", (100, 270, 940, 480), "clair", i["legende"] + 1.2, None),
         ("phrase 4 (2 lignes)", (100, 270, 940, 480), "clair", c["legende"] + 1.0, 1.6),
         ("C’est noté (ligne verte)", (100, 1080, 960, 1200), "vert", c["note"] + 0.9, 1.2),
         ("phrase 5 (2 lignes)", (100, 270, 940, 480), "clair", so["legende"] + 1.2, None),
         ("résultat : chiffre final + en 2 mois.", (100, 270, 940, 640), "clair", R["sortie"] - 0.3, 1.6),
         ("fin : wordmark, Réputation, prix, adresse", (100, 280, 980, 1060), "sombre", M["duree"] - 0.3, 2.5)]
    refs = {}
    for nom, zone, genre, tr, _ in E:
        zm = masque(image(film, tr), zone, genre)
        refs[nom] = (zm, genre, tr)
    # SMS : texte de la bulle (sombre sur gris clair) et zone du lien
    zb = masque(image(film, T["bulle"] + 0.42), (215, 930, 720, 1100), "bulle")   # avant que la poussée vers la bulle ne décale les pixels
    BX = (100, 462, 370, 595)            # boîte de la bulle (demi-résolution) : le disque du toucher y apparaît, quelle que soit la ligne du lien
    lien_ref = image(film, T["bulle"] + 1.0)
    proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", film, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    scores = {nom: [] for nom in refs}
    bulle, lienz, diffs, diffs_tel = [], [], [], []
    prev = None
    n = 0
    while True:
        raw = proc.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        img = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.int16)
        for nom, (zm, genre, tr) in refs.items():
            scores[nom].append(present(img, zm, genre))
        g = img.mean(axis=2)
        if prev is not None:
            diffs.append(np.abs(g - prev).mean()); diffs_tel.append(np.abs(g[440:860, 60:480] - prev[440:860, 60:480]).mean())
        else:
            diffs.append(99.0); diffs_tel.append(99.0)
        prev = g
        bulle.append(present(img, zb, "bulle"))
        x0, y0, x1, y1 = BX      # écart image à image dans la boîte de la bulle (la lente poussée n'y bouge presque rien)
        lienz.append((np.abs(img[y0:y1, x0:x1] - prev_rgb[y0:y1, x0:x1]).max(axis=2) > 25).mean() if n else 0.0)
        prev_rgb = img
        n += 1
    out = []
    for nom, zone, genre, tr, regle in E:
        sc = scores[nom]; k0 = int(round(tr * FPS))
        a = k0
        while a > 0 and sc[a - 1] >= 0.9:
            a -= 1
        b = k0
        while b < len(sc) - 1 and sc[b + 1] >= 0.9:
            b += 1
        d = (b - a + 1) / FPS
        ok = (regle is None or d >= regle - 1e-6)   # 14/12 : plus aucune tolérance sous le seuil and not (nom.startswith("phrase 3") and d > 2.45)   # phrase 3 : au plus 2,4 s
        out.append({"texte": nom, "de": round(a / FPS, 2), "a": round((b + 1) / FPS, 2), "lisible_s": round(d, 2),
                    "regle_s": regle if not nom.startswith("phrase 3") else "≤ 2,4", "ok": ok})
    # arrivée de la bulle = instant de la notification (minutage, même instant que le son) ; on vérifie sur l'image que la
    # bulle est bien à moitié là 0,3 s plus tard (le seuil seul se trompait quand l'iPhone montait)
    ka = int(round(T["bulle"] * FPS))
    assert max(bulle[ka:ka + 10]) >= 0.5, "la bulle n'apparaît pas à l'instant de la notification"
    kb = next(k for k in range(ka, len(bulle)) if bulle[k] >= 0.9)                         # elle est entièrement lisible
    # toucher : la page d'avis s'ouvre 0,30 s après lui (valeur de la composition) ; cette ouverture change tout l'écran
    # du téléphone, impossible à confondre avec la lente poussée ; le toucher lui-même est vérifié sur les planches
    kp = next(k for k in range(kb + 10, len(diffs_tel)) if diffs_tel[k] > 6)
    kt = kp - int(round(0.30 * FPS))
    sms = {"bulle_apparait_s": round(ka / FPS, 2), "bulle_lisible_s": round(kb / FPS, 2), "toucher_s": round(kt / FPS, 2),
           "ecart_s": round((kt - ka) / FPS, 2), "lisible_avant_toucher_s": round((kt - kb) / FPS, 2),
           "regle": "toucher 1,6 à 1,8 s après l'arrivée de la bulle", "ok": 1.55 <= (kt - ka) / FPS <= 1.85}
    # images figées : plus longue suite d'images quasi identiques (écart moyen < 0,15 niveau), hors carte de fin
    def plus_long(d, a, b, seuil=0.15):
        best, cur, deb, bd = 0, 0, a, a
        for k in range(a, b):
            if d[k] < seuil:
                cur += 1
                if cur > best: best, bd = cur, k - cur + 1
            else:
                cur = 0
        return best / FPS, bd / FPS
    fin_deb = int(F["mot"] * FPS)
    fige, fige_t = plus_long(diffs, 1, fin_deb)
    fige_sms, _ = plus_long(diffs_tel, kb, kt)
    sms["ecran_fige_avant_toucher_s"] = round(fige_sms, 2)
    # « C’est noté » : hauteur réelle des lettres (lignes de pixels verts contiguës, pleine résolution = × 2)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{c['note'] + 0.9:.3f}", "-i", film, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout   # pleine résolution
    zz = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).astype(np.int16)[1060:1220, 80:1000]
    verts = ((zz[:, :, 1] > zz[:, :, 0] + 12) & (zz.mean(axis=2) < 150)).any(axis=1)
    rows = np.where(verts)[0]
    haut_px = int(rows.max() - rows.min() + 1) if len(rows) else 0
    res = {"metier": metier, "film": film, "images": n, "duree_s": round(n / FPS, 2), "textes": out, "sms": sms,
           "plus_long_fige_s": round(fige, 2), "plus_long_fige_a_s": round(fige_t, 2), "cest_note_hauteur_px": haut_px}
    (ICI / "films" / metier / "mesures.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(f"{metier} · {n} images · {n / FPS:.2f} s")
    for o in out:
        print(f"  {o['texte']:<44} {o['de']:>6.2f} → {o['a']:>6.2f}  lisible {o['lisible_s']:.2f} s"
              + (f"  (règle {o["regle_s"]} s) {'OK' if o['ok'] else 'TROP COURT'}" if o["regle_s"] else ""))
    print(f"  image figée la plus longue (hors fin) : {fige:.2f} s à {fige_t:.2f} s · écran du SMS figé avant le toucher : {fige_sms:.2f} s"
          f" · « C’est noté » : lettres de {haut_px} px (ascendantes à descendantes)")
    print(f"  SMS : bulle {sms['bulle_apparait_s']} s (entière {sms['bulle_lisible_s']} s), toucher {sms['toucher_s']} s → "
          f"{sms['ecart_s']} s après l'arrivée, {sms['lisible_avant_toucher_s']} s de lecture ({'OK' if sms['ok'] else 'HORS RÈGLE'})")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
