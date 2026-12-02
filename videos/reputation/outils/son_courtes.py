#!/usr/bin/env python3
"""Bande son des pubs courtes Réputation n° 4, 5, 6 (02/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/reputation/outils/son_courtes.py <film>                    → <film>/son/mix.wav + mesures
    python3 /opt/vokio-ads/videos/reputation/outils/son_courtes.py <film> --livrer muet.mp4 sortie.mp4

Musique : une piste DÉJÀ produite pour les films 1 à 3, raccourcie sur la grille (corps pris quelques mesures avant
l'entrée du groove, puis saut, sur une mesure, vers la fin de la piste avec son accord final ; fondu enchaîné de 80 ms à
puissance constante) :
  addition → ticket/son/lit-1.wav (Rhodes, contrebasse, balais, 96 BPM : l'ambiance d'une salle de restaurant)
  question → son/contents-2.wav (pop chaleureuse, 100 BPM)
  nuancier → son/planity-0.wav (même famille, 100 BPM)
Bruitages : uniquement ceux déjà en cache du labo (ElevenLabs, payés les 24/10 et 25/11 : `cache()` REFUSE tout son
absent du cache) et la synthèse de outils/bruitages.py (notification, montée des étoiles, scintillement, tic).
Instants : <film>/minutage.json écrit par outils/courtes.py (la même source que l'image).
Sonie : gain linéaire vers -14 LUFS puis limiteur doux (crête visée ≤ -1 dBTP), comme « Le ticket ».
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import labo  # noqa: E402
import bruitages as B  # noqa: E402

SR = labo.SR
MUSIQUES = {
    # piste, BPM, phase (s), 1er temps pris, temps du saut dans le film, temps d'arrivée dans la piste
    "addition": (ICI / "ticket/son/lit-1.wav", 96, 0.011, 6, 24, 42),
    "question": (ICI / "son/contents-2.wav", 100, 0.03, 12, 20, 40),
    "nuancier": (ICI / "son/planity-0.wav", 100, 0.03, 12, 20, 40),
}
ECARTS = dict(B.ECARTS, tiroir=0.0, ciseaux=-2.0, rature=-8.0, goutte=-3.0, papier=-6.0, tic=-4.0, tel=-6.0)


def cache(texte, duree, influence=0.6):
    """Bruitage du cache labo SEULEMENT : jamais d'appel à l'API."""
    corps = {"text": texte, "prompt_influence": influence, "duration_seconds": float(duree)}
    wav = labo._cache("sfx", corps).with_suffix(".wav")
    assert wav.exists(), f"bruitage absent du cache (refusé : il faudrait le payer) : {texte}"
    return B.el(texte, duree)


def musique(film, duree):
    src, bpm, ph, debut, saut, arrivee = MUSIQUES[film]
    assert (debut + saut - arrivee) % 4 == 0, "le saut doit relier deux instants au même temps de la mesure"
    x = labo.lire(src)
    b = 60 / bpm
    i0, n1 = int((ph + debut * b) * SR), int(saut * b * SR)
    i2 = int((ph + arrivee * b) * SR)
    n2 = int(duree * SR) - n1
    xf = int(0.08 * SR)
    a = x[i0:i0 + n1 + xf].copy()
    c = x[i2 - xf:i2 + n2].copy()
    assert len(c) == n2 + xf, ("la piste est trop courte pour la fin", film, len(c), n2 + xf)
    th = np.linspace(0, np.pi / 2, xf)[:, None]
    out = np.zeros((int(duree * SR), 2))
    out[:n1] = a[:n1]
    out[n1 - xf:n1] = a[n1:n1 + xf] * 0 + a[n1 - xf:n1] * np.cos(th) + c[:xf] * np.sin(th)
    out[n1:] = c[xf:xf + len(out) - n1]
    # fondu final d'une seconde, fondu d'entrée de 10 ms (pas de clic à la 1re image)
    f = int(1.0 * SR)
    out[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    out[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
    return out


def fabriquer(film):
    M = json.loads((ICI / film / "minutage.json").read_text())
    duree = M["duree"]
    mus = musique(film, duree)
    mono = mus.mean(axis=1)
    piste = np.zeros_like(mus)
    journal = []

    def niveau(t, plancher=-30.0):
        i, d = int(t * SR), int(0.15 * SR)
        z = mono[max(0, i - d):i + d]
        return max(plancher, 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))

    def poser(sig, t, genre, pan=0.0):
        labo.placer(piste, B.normal(sig), t, gain_db=niveau(t) + ECARTS[genre] + 1.0, pan=pan)
        journal.append((round(t, 3), genre))

    touche = cache("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", 0.5)
    clic = cache("soft satisfying UI button click, clean, short, modern app", 0.5)
    glisse = cache("very soft short airy whoosh, subtle swipe, clean", 0.7)
    a, g, s, fin = M["accroche"], M["geste"], M["sms"], M["fin"]

    # l'accroche : le son du métier sur la 1re image
    if film == "addition":
        poser(cache("cash register drawer sliding open with a short metallic chunk, close, dry", 0.8), 0.02, "tiroir")
        poser(cache("a paper receipt sliding across a wooden counter, soft short swish, close, dry", 0.6), a["sortie"], "papier")
    elif film == "question":
        snip = cache("single crisp snip of hairdresser scissors cutting hair, close, dry", 0.5)
        poser(snip, 0.02, "ciseaux", -0.15)
        poser(snip * 0.8, 0.32, "ciseaux", 0.15)
        for k in range(3):                          # la rature : trois traits, le glissement très court sert de trait
            poser(glisse[:int(0.2 * SR)], a["swap"] + 0.14 * k, "rature", pan=(-0.2, 0, 0.2)[k])
    else:
        poser(glisse, 0.02, "papier")                # l'éventail qui s'ouvre
        poser(glisse, a["sortie"], "papier")
    # le geste
    for n in range(14):
        poser(touche * (0.85 + 0.15 * ((n * 7) % 3) / 2), g["numero"] + g["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    for n in range(6):
        poser(touche, g["prenom"] + g["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    poser(clic, g["presse"], "clic")
    # la nuit : un tic par colonne qui roule
    if "nuit" in M:
        for k in range(3):
            poser(B.tic(), M["nuit"]["roule"] + 0.08 * k + 0.68, "tic")   # quand chaque colonne se pose
    # l'iPhone
    poser(glisse, s["tel"] - 0.05, "tel")
    poser(B.notification(), s["bulle"] + 0.03, "notif")      # le SMS se voit une image après son départ
    poser(touche, s["toucher"], "toucher")
    m = B.normal(B.montee())
    t0 = s["etoiles"] - 0.05
    i, j = int(t0 * SR), int((t0 + 1.6) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, m, t0, gain_db=rms(mono[i:j]) - 6.0 - rms(m[:int(1.6 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(B.scintillement(), fin["mot"] + 0.9, "logo")

    d = ICI / film / "son"
    d.mkdir(exist_ok=True)
    labo.ecrire(d / "musique.wav", mus)
    labo.ecrire(d / "bruitages.wav", piste)
    mix = mus + piste
    brut = d / "mix-brut.wav"
    labo.ecrire(brut, mix / max(1.0, np.abs(mix).max() / 0.98))
    me = labo.mesurer(brut)
    sortie = d / "mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(brut), "-af",
                    f"volume={-14.0 - me['lufs']:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled",
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(sortie)], check=True)
    (d / "journal-sons.json").write_text(json.dumps(sorted(journal), ensure_ascii=False))
    return sortie, labo.mesurer(sortie)


def livrer(film, muet, sortie):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(muet), "-i", str(ICI / film / "son" / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return sortie


if __name__ == "__main__":
    film = sys.argv[1]
    if "--livrer" in sys.argv:
        i = sys.argv.index("--livrer")
        print(livrer(film, sys.argv[i + 1], sys.argv[i + 2]))
    else:
        print(*fabriquer(film))
