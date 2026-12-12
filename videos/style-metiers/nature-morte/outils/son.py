#!/usr/bin/env python3
"""Bande son de la nature morte (12/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son.py                       → son/mix.wav + mesures
    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son.py --livrer muet.mp4 sortie.mp4

Musique : reputation/ticket/son/lit-1.wav (Rhodes, contrebasse, balais, 96 BPM, fa majeur), déjà payée le 25/11,
prise d'un seul tenant à partir du temps 11 : le groove entre au temps 16 de la piste (film 3,1 s, sur « Devinez qui
on choisit. ») et l'accord final tenu commence au temps 41 (film 18,75 s, sur la carte de fin). Aucun saut.
Bruitages : prises déjà en cache du labo (ElevenLabs, payées pour d'autres films : papier épais qui glisse, doigt qui
tape sur un carnet, petit objet qui glisse sur un feutre, téléphone à dos de verre qui glisse, ticket qui glisse,
souffle d'air, bulle douce) ; `prise()` REFUSE un fichier absent. Synthèse : bip de la lampe, notification, montée des
étoiles, tics du compteur, scintillement (reputation/outils/bruitages.py).
Instants : minutage.json écrit par outils/fabriquer.py (la même source que l'image). Chaque bruitage est calé sur le
niveau de la musique à son instant ; sonie : gain linéaire vers -14 LUFS puis limiteur doux (crête ≤ -1 dBTP).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
sys.path.insert(0, "/opt/vokio-ads/videos/reputation/outils")
import labo  # noqa: E402
import bruitages as B  # noqa: E402

SR = labo.SR
CACHE = Path("/opt/vokio-ads/videos/showcase/son/cache")
MUSIQUE = Path("/opt/vokio-ads/videos/reputation/ticket/son/lit-1.wav")
BPM, PHASE, DEBUT = 96, 0.011, 11

# Écart (dB) entre la crête du bruitage et le niveau efficace de la musique autour de l'instant
ECARTS = dict(touche=-6.0, toucher=-1.0, clic=3.0, notif=3.0, logo=-2.0, tic=-9.0, tic_fin=-3.0,
              verre=0.0, papier=-1.0, pose=-3.0, part=-6.0, souffle=-12.0, bip=-2.0, mousse=-6.0, ticket=-3.0,
              tel=-3.0)


def prise(nom):
    """Bruitage du cache labo SEULEMENT (fichier wav déjà payé), début de silence coupé, fin adoucie."""
    f = CACHE / nom
    assert f.exists(), f"bruitage absent du cache (refusé) : {nom}"
    s = labo.lire(f)
    env = np.abs(s).max(axis=1)
    i = int(np.argmax(env > env.max() * 0.05))
    s = s[max(0, i - int(0.003 * SR)):]
    n = min(len(s), int(0.03 * SR))
    s[-n:] *= np.linspace(1, 0, n)[:, None]
    return B.normal(s)


def bip():
    """Bip de fin de minuteur d'une lampe LED : deux bips courts de buzzer (onde presque carrée douce, 2,7 kHz)."""
    t = np.arange(int(0.09 * SR)) / SR
    env = np.minimum(1, t / 0.004) * np.minimum(1, (0.09 - t) / 0.01)
    f = 2700
    b = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 3 * f * t)) * env
    s = np.zeros(int(0.42 * SR))
    s[:len(b)] += b
    k = int(0.16 * SR)
    s[k:k + len(b)] += b
    return B.normal(labo.reverbe(np.stack([s, s], 1), secondes=0.5, mix=0.12))


def musique(duree):
    x = labo.lire(MUSIQUE)
    i0 = int((PHASE + DEBUT * 60 / BPM) * SR)
    out = x[i0:i0 + int(duree * SR)].copy()
    assert len(out) == int(duree * SR), "la piste est trop courte"
    f = int(1.0 * SR)
    out[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    a = int(0.25 * SR)                       # entrée adoucie : la piste est coupée au milieu d'une mesure
    out[:a] *= np.linspace(0, 1, a)[:, None] ** 0.5
    return out


def fabriquer():
    M = json.loads((ICI / "minutage.json").read_text())
    duree = M["duree"]
    mus = musique(duree)
    mono = mus.mean(axis=1)
    piste = np.zeros_like(mus)
    journal = []

    def niveau(t, plancher=-30.0):
        i, d = int(t * SR), int(0.15 * SR)
        z = mono[max(0, i - d):i + d]
        return max(plancher, 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))

    def poser(sig, t, genre, pan=0.0, plus=0.0):
        labo.placer(piste, B.normal(sig), t, gain_db=niveau(t) + ECARTS[genre] + 1.0 + plus, pan=pan)
        journal.append((round(t, 3), genre))

    papier = prise("sfx-prise3-b33fd35f273e61.wav")      # une feuille de papier épais qui glisse sur un bureau
    tape = prise("sfx-prise2-64078d574e8786.wav")        # un doigt tape une fois sur un carnet : contact sourd
    objet = prise("sfx-prise1-49d349fe354dcc.wav")       # petit objet lisse qui glisse sur un feutre
    tel = prise("sfx-prise2-1a64d190a5edf0.wav")         # téléphone à dos de verre qui glisse sur un bureau verni
    souffle = prise("sfx-7017ae2169bab3.wav")            # souffle d'air très doux
    mousse = prise(next(p.name for p in sorted(CACHE.glob("sfx-prise1-62a82fb9ddf*.wav"))))  # bulle douce qui se gonfle
    ticket = prise("sfx-52d255ea48e357.wav")             # un ticket qui glisse sur un comptoir
    touche = prise("sfx-6ccc6f5de6ac5b.wav")             # toucher d'écran
    clic = prise("sfx-bc74c7df3e870c.wav")               # clic de bouton

    F, C, S, R, Fi, K = M["fiches"], M["caisse"], M["sms"], M["resultat"], M["fin"], M["contacts"]
    pose, leve = M["pose"], M["leve"]

    def posee(t0, contact, genre="papier", pan=0.0):
        """Objet posé : le glissement accompagne le trajet, le contact sourd tombe sur l'image du contact."""
        poser(papier[:int(0.55 * SR)], t0 + 0.05, genre, pan)
        poser(tape, contact - 0.01, "pose", pan)

    def reprise(t, pan=0.0):
        poser(papier[:int(0.45 * SR)], t + leve - 0.03, "part", pan)

    # 1 · le flacon : glisse, puis le petit « toc » du verre au contact
    poser(objet[:int(0.4 * SR)], F["flacon"] + 0.08, "part", 0.3)
    poser(tape, K["flacon"] - 0.01, "verre", 0.3)
    poser(objet[:int(0.3 * SR)], F["flacon_reprise"] + leve - 0.03, "part", 0.35)
    # 2 · fiche B posée, puis reprise
    posee(F["b"], K["fiche_b"], pan=0.1)
    reprise(F["b_reprise"], pan=0.25)
    # panoramiques : un souffle à peine audible
    for p in ("pan1", "pan2"):
        poser(souffle, M[p]["debut"] + 0.1, "souffle")
    # 4 · le bip de la lampe, la mousse du repose-main qui se regonfle
    poser(bip(), M["poste"]["bip"], "bip")
    poser(mousse, M["poste"]["creux"], "mousse")
    # 5 · la carte de l'app posée, le numéro, le prénom, le bouton, le ticket qui part, la carte reprise
    posee(C["carte"], K["carte_app"], pan=-0.1)
    for n in range(14):
        poser(touche * (0.85 + 0.15 * ((n * 7) % 3) / 2), C["numero"] + C["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    for n in range(4):
        poser(touche, C["prenom"] + C["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    poser(clic, C["presse"], "clic")
    poser(ticket, C["ticket"] + 0.02, "ticket", 0.3)
    reprise(C["carte_reprise"], pan=-0.3)
    # 6 · l'iPhone posé à plat (contact à 0,55 s), le SMS, le toucher, les étoiles, l'iPhone repris
    poser(tel[:int(0.6 * SR)], S["tel"] + 0.05, "tel")
    poser(tape, S["tel"] + 0.55 - 0.01, "pose", plus=-3)
    poser(B.notification(), S["bulle"] + 0.03, "notif")
    poser(touche, S["toucher"], "toucher")
    m = B.normal(B.montee())
    t0 = S["etoiles"] - 0.05
    i, j = int(t0 * SR), int((t0 + 1.6) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, m, t0, gain_db=rms(mono[i:j]) - 6.0 - rms(m[:int(1.6 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(tel[:int(0.45 * SR)], S["sortie"] + 0.1, "part")
    # 7 · la fiche revient, le compteur : un tic par avis (le dernier plus présent)
    posee(R["fiche"], K["fiche_retour"])
    for t in M["tics"][:-1]:
        poser(B.tic(), t, "tic")
    poser(B.tic(), M["tics"][-1], "tic_fin")
    reprise(R["reprise"])
    # 8 · la fin
    poser(B.scintillement(), Fi["mot"] + 0.9, "logo")

    d = ICI / "son"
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


def livrer(muet, sortie):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(muet), "-i", str(ICI / "son" / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return sortie


if __name__ == "__main__":
    if "--livrer" in sys.argv:
        i = sys.argv.index("--livrer")
        print(livrer(sys.argv[i + 1], sys.argv[i + 2]))
    else:
        print(*fabriquer())
