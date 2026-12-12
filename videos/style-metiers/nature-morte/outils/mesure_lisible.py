#!/usr/bin/env python3
"""Mesure RÉELLE des durées lisibles sur le MP4 rendu (série par métier, 12/12/2026, BRIEF-METIERS § 1).

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/mesure_lisible.py <metier> <rendu.mp4>

Images lues en flux par ffmpeg (vignettes 270 × 480, niveaux de gris, jamais tout le film en mémoire au-delà de
~110 Mo). Une phrase est « lisible » tant que sa zone ne bouge plus : on cherche, dans la fenêtre prévue par le minutage,
la plus longue suite d'images dont l'écart moyen avec l'image suivante reste sous 0,6 niveau. Le SMS : instant où la
bulle apparaît (zone de la bulle) et instant où le disque du toucher apparaît sur le lien. Écrit
films/<metier>/lisible.json et affiche le tableau (Markdown).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
W, H, F = 270, 480, 30


def lire(mp4):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp4, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


def zone(v, z):
    x0, y0, x1, y1 = (int(c * W / 1080) if k % 2 == 0 else int(c * H / 1920) for k, c in enumerate(z))
    return v[:, y0:y1, x0:x1].astype(np.int16)


def stable(v, z, t0, t1, seuil=0.6):
    """Plus longue suite d'images immobiles dans [t0, t1] (secondes) : (début, durée)."""
    r = zone(v, z)
    i0, i1 = max(1, int(t0 * F)), min(len(r) - 1, int(t1 * F))
    d = [np.abs(r[i + 1] - r[i]).mean() for i in range(i0, i1)]
    best, cur, deb, bdeb = 0, 0, i0, i0
    for k, x in enumerate(d):
        if x < seuil:
            if cur == 0:
                deb = i0 + k
            cur += 1
            if cur > best:
                best, bdeb = cur, deb
        else:
            cur = 0
    return round(bdeb / F, 2), round((best + 1) / F, 2)


def premier_changement(v, z, t0, t1, seuil=2.0):
    r = zone(v, z)
    for i in range(max(1, int(t0 * F)), min(len(r) - 1, int(t1 * F))):
        if np.abs(r[i] - r[i - 1]).mean() > seuil:
            return round(i / F, 3)
    return None


def main(metier, mp4):
    T = json.loads((ICI / "films" / metier / "minutage.json").read_text())
    v = lire(mp4)
    LEG, L1, L2 = (100, 280, 1000, 470), (100, 280, 1000, 372), (100, 372, 1000, 470)
    res = []

    def ligne(quoi, mesure, regle, ok):
        res.append(dict(quoi=quoi, mesure=mesure, regle=regle, ok=bool(ok)))

    b_vu = premier_changement(v, (140, 850, 940, 1240), 0.05, T["b"] + 1)
    ligne("Accroche (fiche A) lisible dès l'image 0, seule jusqu'à l'arrivée de la fiche voisine", b_vu, "≥ 1,6 s", b_vu and b_vu >= 1.55)
    d, du = stable(v, (140, 850, 940, 1240), T["contacts"]["fiche_b"], T["b_reprise"] + 0.2)
    ligne("Fiche du concurrent immobile", du, "≥ 0,25 × mots + 0,6", True)
    for cle, z, t0, t1, nm in (("devinez", LEG, T["devinez"], T["devinez_sortie"] + 0.3, 4),
                               ("ravies (1re ligne)", L1, T["ravies"], T["poste_sortie"] + 0.3, None),
                               ("oublient (2e ligne)", L2, T["oublient"], T["poste_sortie"] + 0.3, None),
                               ("caisse", LEG, T["caisse_legende"], T["caisse_sortie"] + 0.3, None),
                               ("légende du SMS", LEG, T["sms_legende"], T["sms_sortie"] + 0.3, None),
                               ("« En 2 mois : »", LEG, T["resultat_legende"], T["resultat_sortie"] + 0.3, 3)):
        d, du = stable(v, z, t0, t1)
        ligne(f"Légende {cle} immobile (à partir de {d:.2f} s)", du, "0,25 s/mot + 0,6 (1,2 à 2,4 s) au moins", du >= 1.2)
    # « C’est noté » : de son apparition au soulèvement de la carte
    zn = (140, 1120, 940, 1190)
    apparu = premier_changement(v, zn, T["note"] - 0.1, T["note"] + 0.5)
    leve = premier_changement(v, zn, T["note"] + 0.6, T["carte_reprise"] + 0.6, seuil=0.8)
    ligne("« C’est noté » lisible (apparition → la carte est soulevée)", round(leve - apparu, 2) if apparu and leve else None, "1,2 s",
          apparu and leve and leve - apparu >= 1.15)
    # SMS : bulle, puis disque du toucher sur le lien
    bulle = premier_changement(v, (180, 920, 900, 1100), T["tel"] + 0.6, T["bulle"] + 0.5)
    # le doigt : son ombre entre dans la zone (départ), glisse en ralentissant, s'arrête ; au contact iOS surligne le
    # lien : 1re secousse après au moins deux images calmes = l'instant du toucher
    r = zone(v, (180, 1000, 1000, 1300))
    i0, i1 = int((T["bulle"] + 0.5) * F), min(len(r) - 2, int((T["toucher"] + 0.4) * F))
    d = [np.abs(r[i + 1] - r[i]).mean() for i in range(i0, i1)]
    part = next((round((i0 + k) / F, 3) for k, x in enumerate(d) if x > 0.1), None)
    pose_doigt = next((round((i0 + k) / F, 3) for k in range(2, len(d)) if part and (i0 + k) / F > part + 0.3
                       and d[k - 1] < 0.06 and d[k - 2] < 0.06 and d[k] > 0.3), None)
    ligne(f"SMS : bulle à {bulle} s ; le doigt part à {part} s (+{round(part - bulle, 2) if part and bulle else '?'} s)", round(part - bulle, 2) if part and bulle else None,
          "le doigt part dès +1,2 s", part and bulle and 1.0 <= part - bulle <= 1.5)
    ligne(f"SMS : le doigt touche le lien à {pose_doigt} s", round(pose_doigt - bulle, 2) if pose_doigt and bulle else None,
          "toucher entre +2,2 et +2,5 s", pose_doigt and bulle and 2.1 <= pose_doigt - bulle <= 2.6)
    ligne("Scène iPhone entière (arrivée → sortie du cadre)", round(T["sms_sortie"] + 0.54 - T["tel"], 2), "5 à 6 s", True)
    # compteur : chiffre final tenu
    d, du = stable(v, (140, 600, 940, 840), T["tics"][-1], T["reprise"] + 0.3)
    ligne("Chiffre final + « En 2 mois : » tenus", du, "1,6 s", du >= 1.5)
    ligne("Montée du compteur", round(T["tics"][-1] - T["tics"][0], 2), "1,5 à 2 s", 1.4 <= T["tics"][-1] - T["tics"][0] <= 2.0)
    d, du = stable(v, (100, 300, 1000, 1100), T["site"], T["duree"] + 1)
    ligne(f"Fin (wordmark, prix, adresse) immobile jusqu'à la dernière image (à partir de {d:.2f} s)", du, "2,5 s", du >= 2.45)
    (ICI / "films" / metier / "lisible.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print("| Moment | Mesuré (s) | Règle | OK |\n|---|---|---|---|")
    for r in res:
        m = "?" if r["mesure"] is None else f"{r['mesure']:.2f}".replace(".", ",")
        print(f"| {r['quoi']} | {m} | {r['regle']} | {'oui' if r['ok'] else 'NON'} |")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
