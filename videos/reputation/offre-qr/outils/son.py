#!/usr/bin/env python3
"""Bande son de l'offre QR code (aucun appel payant, aucune voix) : la musique « lit-1 » de la série et des bruitages
discrets de la banque (cache seulement) ou synthétisés, posés sur minutage.json ; −14 LUFS, crête ≤ −1 dBTP.

    python3 /opt/vokio-ads/videos/reputation/offre-qr/outils/son.py commentaire|publicite
    python3 /opt/vokio-ads/videos/reputation/offre-qr/outils/son.py commentaire|publicite --livrer muet.mp4 sortie.mp4
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils")
import son as VN  # noqa: E402  (synthèses, musique, cache des bruitages : lecture seule)

labo, B, SR = VN.labo, VN.B, VN.SR
ECARTS = dict(VN.ECARTS, tel=-6.0, clic=-6.0, touche=-4.0)


def fabriquer(fin):
    m = json.loads((ICI / "minutage.json").read_text()); duree = m["duree_" + fin]
    x = labo.lire(VN.MUS); n = int(duree * SR); mus = x[:n].copy(); fd = int(1.0 * SR)
    mus[-fd:] *= np.linspace(1, 0, fd)[:, None] ** 1.5; mus[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
    mono = mus.mean(axis=1); piste = np.zeros_like(mus); journal = []

    def niveau(t, plancher=-30.0):
        i, d = int(t * SR), int(0.15 * SR); z = mono[max(0, i - d):i + d]
        return max(plancher, 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))

    def poser(sig, t, genre, pan=0.0, plus=0.0):
        labo.placer(piste, B.normal(sig), t, gain_db=niveau(t) + ECARTS[genre] + 1.0 + plus, pan=pan); journal.append((round(t, 3), genre))

    touche = VN.cache("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", 0.5)
    clic = VN.cache("soft satisfying UI button click, clean, short, modern app", 0.5)
    glisse = VN.cache("very soft short airy whoosh, subtle swipe, clean", 0.7)
    # le scan (commun)
    poser(glisse, m["tel"] - 0.05, "tel")                       # l'iPhone monte
    poser(touche, m["toucher"], "touche", plus=-2)              # le doigt sur la pastille du lien
    poser(glisse, m["web"], "tel", plus=-6)                     # la page d'avis s'ouvre depuis la pastille
    poser(B.montee(), m["etoiles"] - 0.02, "etoile", plus=-2)   # les 5 étoiles
    poser(touche, m["publier"], "touche", plus=-2)              # appui sur « Publier »
    poser(glisse, m["tel_sortie"], "tel", plus=-3)              # il redescend
    # la création de l'affiche (commun)
    poser(glisse, m["flou"], "tel", plus=-5)                    # changement de plan sous le flou
    nom = "Institut Camélia"
    for i in range(len(nom)):                                   # la frappe, une touche par lettre, très bas
        if nom[i] != " ":
            poser(touche, m["frappe"] + i * m["pas"], "touche", pan=(-0.12 if i % 2 else 0.12), plus=-9 - (i % 3))
    poser(clic, m["trouver"], "clic", plus=-2)                  # « Trouver »
    poser(clic, m["choisi"], "clic", plus=-1)                   # l'établissement choisi
    poser(B.scintillement(), m["choisi"] + 0.12, "logo", plus=-4)   # l'affiche se remplit à son nom
    if fin == "commentaire":
        poser(touche, m["touche1"], "touche"); poser(touche, m["touche2"], "touche")
        poser(clic, m["envoi"], "clic")
    else:
        poser(glisse, m["recul"], "tel", plus=-6)               # le recul vers la fin
        poser(clic, m["g_cta"] + 0.05, "clic", plus=-3)         # le bouton « Créer la mienne »
    d = ICI / "son"; d.mkdir(exist_ok=True)
    mix = mus + piste; brut = d / f"{fin}-brut.wav"
    labo.ecrire(brut, mix / max(1.0, np.abs(mix).max() / 0.98)); me = labo.mesurer(brut)
    sortie = d / f"{fin}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(brut), "-af",
                    f"volume={-13.6 - me['lufs']:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled",
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(sortie)], check=True)
    (d / f"{fin}-journal.json").write_text(json.dumps(sorted(journal), ensure_ascii=False))
    return sortie, labo.mesurer(sortie)


if __name__ == "__main__":
    fin = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--livrer":
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sys.argv[3], "-i", str(ICI / "son" / f"{fin}.wav"), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sys.argv[4]], check=True)
        print("livré :", sys.argv[4])
    else:
        print(fabriquer(fin))
