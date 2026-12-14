#!/usr/bin/env python3
"""Vitesses des mouvements MESURÉES SUR LES IMAGES DU MP4 (15/12/2026, après les contrôles indépendants).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/vitesse_mp4.py <metier> [film.mp4] [--json sortie.json]

Pourquoi : outils/vitesse.py mesurait la caméra de la composition, pas ce qu'on voit (un départ lent caché derrière la
tablette ou un verre sablé n'existe pas pour le spectateur). Ici, pour chaque paire d'images consécutives (30 i/s), sur
l'image entière réduite à 360 × 640 (gris, fenêtre de Hann) :
- translation : corrélation de phase → déplacement en px par image, ramené à la pleine résolution (1080 × 1920) ;
- échelle : Fourier-Mellin (spectres d'amplitude en coordonnées log-polaires, corrélation de phase sur l'axe log-rayon)
  → |ln(échelle)| en % par image ; c'est le grossissement que l'œil perçoit, quel que soit le plan qui le porte ;
- image « uniforme » : écart-type < 6 niveaux sur 90 % de la surface (aplat gris, verre sablé plein cadre).
Chaque mouvement est borné par le minutage du film ; « départ » = moyenne des 3 premières images où quelque chose bouge.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
W, H, K = 360, 640, 3            # réduction ×3
FPS = 30


def images(film):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(film), "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    n = W * H
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W).astype(np.float32)


HANN = np.outer(np.hanning(H), np.hanning(W)).astype(np.float32)


def phase(a, b):
    """Décalage (dy, dx) de b par rapport à a, sous-pixel (parabole autour du pic)."""
    Fa, Fb = np.fft.fft2(a), np.fft.fft2(b)
    R = Fa * np.conj(Fb); R /= np.abs(R) + 1e-9
    c = np.fft.ifft2(R).real
    i, j = np.unravel_index(np.argmax(c), c.shape)
    def fin(v, m, n, axe):
        a0 = c[(i - 1) % c.shape[0], j] if axe == 0 else c[i, (j - 1) % c.shape[1]]
        a2 = c[(i + 1) % c.shape[0], j] if axe == 0 else c[i, (j + 1) % c.shape[1]]
        d = a0 - 2 * c[i, j] + a2
        return v + (0.5 * (a0 - a2) / d if abs(d) > 1e-12 else 0)
    dy, dx = fin(i, 0, 0, 0), fin(j, 0, 0, 1)
    if dy > c.shape[0] / 2: dy -= c.shape[0]
    if dx > c.shape[1] / 2: dx -= c.shape[1]
    return dy, dx, c.max()


NA, NR = 180, 256
RMIN, RMAX = 4.0, min(W, H) / 2 - 2
LOGR = np.linspace(np.log(RMIN), np.log(RMAX), NR)
_ang = np.linspace(0, np.pi, NA, endpoint=False)
_YY = (H / 2 + np.exp(LOGR)[None, :] * np.sin(_ang)[:, None])
_XX = (W / 2 + np.exp(LOGR)[None, :] * np.cos(_ang)[:, None])


def logpolaire(m):
    y0, x0 = np.floor(_YY).astype(int), np.floor(_XX).astype(int)
    fy, fx = _YY - y0, _XX - x0
    y0 = np.clip(y0, 0, H - 2); x0 = np.clip(x0, 0, W - 2)
    return (m[y0, x0] * (1 - fy) * (1 - fx) + m[y0 + 1, x0] * fy * (1 - fx) + m[y0, x0 + 1] * (1 - fy) * fx + m[y0 + 1, x0 + 1] * fy * fx)


def spectre(a):
    m = np.abs(np.fft.fftshift(np.fft.fft2(a * HANN)))
    yy, xx = np.mgrid[-H // 2:H // 2, -W // 2:W // 2].astype(np.float32)
    m *= np.hypot(yy / H, xx / W)               # passe-haut doux (le continu écraserait la mesure)
    return np.log1p(m)


def echelle(a, b):
    """|ln(échelle)| entre a et b, par Fourier-Mellin (le spectre d'amplitude est insensible à la translation)."""
    la, lb = logpolaire(spectre(a)), logpolaire(spectre(b))
    la -= la.mean(); lb -= lb.mean()
    dy, dx, _ = phase(la * np.hanning(NA)[:, None] * np.hanning(NR)[None, :], lb * np.hanning(NA)[:, None] * np.hanning(NR)[None, :])
    pas = LOGR[1] - LOGR[0]
    return abs(dx * pas)          # un grossissement de l'image ÉTRÉCIT le spectre : seul le module compte ici


def mouvements(M):
    v, r, c, so, T, F = (M[k] for k in ("voisine", "retour", "comptoir", "sortie", "tel", "fin"))
    return [
        ("panoramique vers le voisin", v["pan"], v["pan_fin"]),
        ("retour vers la boutique", r["pan"], r["pan_fin"]),
        ("poussée à travers la vitrine", r["pousse"], r.get("descente_fin", r["pousse_fin"] + 0.2)),
        ("montée de la tablette", c["entre"], c["entre"] + c.get("monte", 0.4)),
        ("recadrage « C’est noté »", c["zoom"], c["zoom"] + c.get("zoom_d", 0.3)),
        ("sortie de la tablette (sortie de cadre)", c["sortie"], c["sortie"] + c.get("descend", 0.3)),
        # la tablette quitte le cadre ≈ 0,4 s après son départ ; ses 1-2 dernières images peuvent chevaucher le tout début
        # (très lent) du recul : on mesure le recul à partir de l'image où la tablette est sortie
        ("SORTIE : recul de la caméra", max(so["recul"], c["sortie"] + 0.5), so["recul_fin"]),
        ("montée de l'iPhone (entrée de cadre)", T["tel"], T["tel"] + T.get("monte", 0.75)),
        ("descente de l'iPhone (sortie de cadre)", T["sortie"], T["sortie"] + T.get("descend", 0.45)),
        ("poussée finale dans l'ampoule", F["pousse"], min(F["pousse_fin"], F["eclat"] + 0.25)),
        ("carte de fin", F["mot"] + 0.5, M["duree"] - 0.05),
    ]


def main(metier, film=None, sortie=None):
    film = film or f"/root/vokio-uploads/videos/style-metiers/vitrine-nuit/{metier}.mp4"
    s = (ICI / "films" / metier / "minutage.js").read_text()
    M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    mv = mouvements(M)
    besoin = set()
    for _, a, b in mv:
        besoin.update(range(max(0, int(a * FPS) - 1), int(b * FPS) + 2))
    prec, mes = None, {}
    for k, im in enumerate(images(film)):
        if prec is not None and k in besoin:
            dy, dx, q = phase(prec * HANN, im * HANN)
            z = echelle(prec, im)
            bl = im.reshape(H // 20, 20, W // 20, 20).std(axis=(1, 3))
            mes[k] = (float(np.hypot(dx, dy) * K), float(z * 100), bool((bl < 6).mean() > 0.9), float(np.abs(im - prec).mean()))
        prec = im
    res, lignes = [], []
    for nom, a, b in mv:
        ks = [k for k in range(int(round(a * FPS)) + 1, int(round(b * FPS)) + 1) if k in mes]
        v = [mes[k][0] for k in ks]; z = [mes[k][1] for k in ks]; u = sum(mes[k][2] for k in ks)
        bouge = [k for k in ks if mes[k][0] > 1.0 or mes[k][1] > 0.3 or mes[k][3] >= 0.15]   # 0,15 : seuil « image figée » de mesure.py
        dep_v = float(np.mean([mes[k][0] for k in bouge[:3]])) if bouge else 0.0
        dep_z = float(np.mean([mes[k][1] for k in bouge[:3]])) if bouge else 0.0
        e = {"mouvement": nom, "debut": round(a, 2), "duree": round(b - a, 2), "v_max": round(max(v), 1) if v else 0,
             "zoom_max": round(max(z), 2) if z else 0, "depart_v": round(dep_v, 1), "depart_zoom": round(dep_z, 2),
             "images_uniformes": int(u), "duree_qui_bouge": round(len(bouge) / FPS, 2),
             "zoom_median": round(float(np.median([mes[k][1] for k in bouge])), 2) if bouge else 0,
             "images_zoom_sup_3_5": int(sum(1 for k in bouge if mes[k][1] > 3.5))}
        res.append(e)
        lignes.append(f"  {nom:<44} {a:6.2f} s {b - a:4.2f} s · bouge {e['duree_qui_bouge']:4.2f} s · v max {e['v_max']:6.1f} px/i · "
                      f"zoom max {e['zoom_max']:5.2f} %/i · départ {dep_v:5.1f} px/i {dep_z:4.2f} %/i · uniformes {u}")
    print(f"{metier} · vitesses MESURÉES SUR LE MP4 ({film})")
    print("\n".join(lignes))
    if sortie:
        Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    return res


if __name__ == "__main__":
    a = sys.argv[1:]
    j = a[a.index("--json") + 1] if "--json" in a else None
    a = [x for i, x in enumerate(a) if x != "--json" and (i == 0 or a[i - 1] != "--json")]
    main(a[0], a[1] if len(a) > 1 else None, j)
