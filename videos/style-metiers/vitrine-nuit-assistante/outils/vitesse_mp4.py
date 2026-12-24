#!/usr/bin/env python3
"""Vitesses des mouvements MESURÉES SUR LES IMAGES DU MP4 (« Vitrine de nuit · assistante », garage).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/vitesse_mp4.py <film.mp4> [--json sortie.json]

Même mesure que vitrine-nuit/outils/vitesse_mp4.py (importé, lecture seule) : translation par corrélation de phase
(px par image, pleine résolution) et grossissement par Fourier-Mellin (% par image) sur chaque paire d'images
consécutives ; seuls les mouvements de CE film changent (poussée par la porte de l'accueil, agenda, matin).
Repères de la série : panoramique de la v1 jugé bon ≈ 193 px/i ; sortie de boutique 0,9 à 1,2 s.
"""
import json
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils")
import vitesse_mp4 as VN  # noqa: E402

FPS = VN.FPS


def mouvements(M):
    v, r, c, so, T, R, F = (M[k] for k in ("voisine", "retour", "comptoir", "sortie", "tel", "resultat", "fin"))
    return [
        ("accroche : lente poussée", 0.0, v["pan"]),
        ("panoramique vers le voisin", v["pan"], v["pan_fin"]),
        ("retour vers notre garage", r["pan"], r["pan_fin"]),
        ("poussée : porte puis comptoir (un seul travelling)", r["pousse"], c["entre"]),
        ("  dont le passage de la porte (± 0,4 s)", r["vitre"] - 0.4, r["vitre"] + 0.4),
        ("entrée dans l'écran de la tablette", c["entre"], c["entre"] + c["monte"]),
        ("pose du rendez-vous + lente approche", c["pose"], c["zoom"]),
        ("recadrage sur le bloc", c["zoom"], c["zoom"] + c["zoom_d"]),
        ("SORTIE : de l'écran à la rue (un seul travelling)", so["recul"], so["recul_fin"]),
        ("  dont la traversée de la boutique (porte ± 0,5 s)", so["vitre"] - 0.5, so["recul_fin"]),
        ("montée de l'iPhone (entrée de cadre)", T["tel"], T["tel"] + T["monte"]),
        ("SMS : lente approche ×1,03", T["bulle"] + 0.4, T["recadre"]),
        ("SMS : recadrage ×1,20", T["recadre"], T["recadre"] + T["recadre_d"]),
        ("SMS : dérive ×1,23", T["recadre"] + T["recadre_d"], T["sortie"]),
        ("descente de l'iPhone (sortie de cadre)", T["sortie"], T["sortie"] + T["descend"]),
        ("le matin : rideau qui se lève", R["rideau"], R["rideau_fin"]),
        ("poussée finale dans l'ampoule", F["pousse"], min(F["pousse_fin"], F["eclat"] + 0.25)),
        ("carte de fin", F["mot"] + 0.5, M["duree"] - 0.05),
    ]


def main(film, sortie=None):
    s = (ICI / "film" / "minutage.js").read_text()
    M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    mv = mouvements(M)
    besoin = set()
    for _, a, b in mv:
        besoin.update(range(max(0, int(a * FPS) - 1), int(b * FPS) + 2))
    prec, mes = None, {}
    for k, im in enumerate(VN.images(film)):
        if prec is not None and k in besoin:
            dy, dx, q = VN.phase(prec * VN.HANN, im * VN.HANN)
            z = VN.echelle(prec, im)
            bl = im.reshape(VN.H // 20, 20, VN.W // 20, 20).std(axis=(1, 3))
            mes[k] = (float(np.hypot(dx, dy) * VN.K), float(z * 100), bool((bl < 6).mean() > 0.9), float(np.abs(im - prec).mean()))
        prec = im
    res, lignes = [], []
    for nom, a, b in mv:
        ks = [k for k in range(int(round(a * FPS)) + 1, int(round(b * FPS)) + 1) if k in mes]
        v = [mes[k][0] for k in ks]; z = [mes[k][1] for k in ks]; u = sum(mes[k][2] for k in ks)
        bouge = [k for k in ks if mes[k][0] > 1.0 or mes[k][1] > 0.3 or mes[k][3] >= 0.15]
        dep_v = float(np.mean([mes[k][0] for k in bouge[:3]])) if bouge else 0.0
        dep_z = float(np.mean([mes[k][1] for k in bouge[:3]])) if bouge else 0.0
        e = {"mouvement": nom, "debut": round(a, 2), "duree": round(b - a, 2), "v_max": round(max(v), 1) if v else 0,
             "zoom_max": round(max(z), 2) if z else 0, "depart_v": round(dep_v, 1), "depart_zoom": round(dep_z, 2),
             "images_uniformes": int(u), "duree_qui_bouge": round(len(bouge) / FPS, 2)}
        res.append(e)
        lignes.append(f"  {nom:<44} {a:6.2f} s {b - a:4.2f} s · bouge {e['duree_qui_bouge']:4.2f} s · v max {e['v_max']:6.1f} px/i · "
                      f"zoom max {e['zoom_max']:5.2f} %/i · départ {dep_v:5.1f} px/i {dep_z:4.2f} %/i · uniformes {u}")
    print(f"vitesses MESURÉES SUR LE MP4 ({film})")
    print("\n".join(lignes))
    if sortie:
        Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    return res


if __name__ == "__main__":
    a = sys.argv[1:]
    j = a[a.index("--json") + 1] if "--json" in a else None
    a = [x for i, x in enumerate(a) if x != "--json" and (i == 0 or a[i - 1] != "--json")]
    main(a[0], j)
