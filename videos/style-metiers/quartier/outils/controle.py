#!/usr/bin/env python3
"""Mesure RÉELLE des durées lisibles sur le MP4 rendu (images extraites une à une, jamais toute la vidéo en mémoire).

    python3 outils/controle.py <métier> <film.mp4>      → son/<métier>/controle.json + tableau imprimé

Ce qui est mesuré, image par image (30 i/s) :
  · chaque titre : de la première à la dernière image où la zone des titres (y 270-490) est identique à elle-même
    (plage immobile la plus longue de chaque titre attendu) ;
  · « C’est noté » : images où la ligne verte de la confirmation est présente (y 1160-1195) ;
  · SMS : arrivée de la bulle (le gris #E9E9EB remplace le blanc dans la bulle), toucher (le surlignage gris d'iOS
    apparaît sur la partie gauche du lien), 5e étoile pleine (jaune), départ de l'iPhone ;
  · « en 2 mois. » : présent (encre) dans sa zone ; fin : « Dès 19,99 € » présent jusqu'à la dernière image.
Les zones de l'iPhone viennent de son/<métier>/mesures.json (posées par la composition, outils/evenements.py).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30


def images(mp4):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", mp4, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def main():
    metier, mp4 = sys.argv[1], sys.argv[2]
    M = json.loads((ICI / "metiers" / f"{metier}.minutage.json").read_text())
    Z = json.loads((ICI / "son" / metier / "mesures.json").read_text())
    lx, ly, lw, lh = Z["lien"]
    bx, by, bw, bh = Z["bulle"]
    ex, ey, ew, eh = Z["etoile5"]
    titres, prec = [], None
    bulle = toucher = etoile = None
    note, ital, prix = [], [], []
    tel_y = []
    for i, im in enumerate(images(mp4)):
        g = im[270:490:2, 100:940:2].mean(axis=2)
        if prec is None or (np.abs(g - prec) > 25).sum() > 30:          # (un seuil sur la moyenne voyait le bruit d'encodage)
            titres.append([i, i])
        else:
            titres[-1][1] = i
        prec = g
        # bulle : gris d'iOS dans le coin bas droit de la bulle (la dernière ligne, le lien, est plus courte)
        zb = im[by + bh - 14:by + bh - 8, bx + bw - 50:bx + bw - 30].astype(int)
        if bulle is None and abs(zb.mean(axis=(0, 1)) - [233, 233, 235]).max() < 6:
            bulle = i
        # toucher : surlignage gris sur les 12 premiers % du lien (hors du disque et de l'ombre du doigt)
        if bulle is not None and toucher is None and i > bulle + 5:
            fond = im[ly + 2:ly + 6, lx + 4:lx + int(lw * 0.12)].astype(int).mean(axis=(0, 1))
            if fond.mean() < 222:                       # #E9E9EB (233) assombri de 13 % : ~ 203
                toucher = i
        ze = im[ey + eh // 2 - 6:ey + eh // 2 + 6, ex + ew // 2 - 6:ex + ew // 2 + 6].astype(int).mean(axis=(0, 1))
        if etoile is None and i > M["sms"]["safari"] * FPS and ze[0] > 220 and ze[2] < 80:
            etoile = i
        zn = im[1160:1195, 120:700].astype(int)
        if ((zn[:, :, 1] - zn[:, :, 0] > 25) & (zn[:, :, 1] < 140)).sum() > 200:
            note.append(i)
        if ((im[565:660, 106:600].min(axis=2) < 80).sum() > 800) and M["mois"]["coupe"] * FPS < i < M["fin"]["coupe"] * FPS:
            ital.append(i)
        if (im[905:965, 300:780].min(axis=2) < 90).sum() > 500 and i > M["fin"]["coupe"] * FPS:
            prix.append(i)
        n = i
    total = n + 1
    # titres attendus : la plus longue plage immobile qui commence dans la fenêtre de chacun
    res = []
    for T in M["titres"]:
        a, b = round(T["de"] * FPS), round(T["a"] * FPS)
        plages = [(s, e) for s, e in titres if a - 1 <= s < b]
        s, e = max(plages, key=lambda p: p[1] - p[0]) if plages else (None, None)
        res.append(dict(titre=" / ".join(T["lignes"]).replace("<span id='note'>", "").replace("<span id='compte'>", "").replace("</span>", ""),
                        debut=round(s / FPS, 3) if s is not None else None, immobile=round((e - s + 1) / FPS, 2) if s is not None else None,
                        regle=round(min(2.4, max(1.2, 0.25 * len([m for l in T["lignes"] for m in l.split() if any(c.isalnum() for c in m)]) + 0.6)), 2)))
    sortie_tel = round(M["sms"]["sortie"] * FPS)
    out = dict(images=total, duree=round(total / FPS, 3), titres=res,
               note_visible=round(len(note) / FPS, 2),
               sms=dict(bulle=round(bulle / FPS, 3) if bulle is not None else None, toucher=round(toucher / FPS, 3) if toucher is not None else None,
                        toucher_apres_bulle=round((toucher - bulle) / FPS, 2) if bulle is not None and toucher is not None else None,
                        etoile5=round(etoile / FPS, 3) if etoile is not None else None,
                        etoiles_tenues=round((sortie_tel - etoile) / FPS, 2) if etoile is not None else None,
                        scene_iphone=round((sortie_tel + 0.45 * FPS - M["sms"]["tel"] * FPS) / FPS, 2)),
               en_2_mois=round(len(ital) / FPS, 2), fin_prix_adresse=round(len(prix) / FPS, 2))
    (ICI / "son" / metier / "controle.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
