#!/usr/bin/env python3
"""Bande son de la série « C · Le quartier » (un film par métier) : AUCUN appel payant.

    python3 outils/son.py <métier>                         → son/<métier>/musique.wav, bruitages.wav, mix.wav + mesures
    python3 outils/son.py <métier> --livrer muet.mp4 sortie.mp4

Musique : reputation/ticket/son/lit-1.wav (Rhodes, contrebasse, balais, 96 BPM, fa majeur ; déjà payée le 25/11), lue
d'un trait avec le décalage calculé par outils/decliner.py : la « résolution » de la piste tombe sur l'appui des étoiles,
l'accord final sur la dernière image. Nivellement lent vers -17 dB efficaces, creux de 5 dB sous la saisie et le compteur.
Bruitages : prises DÉJÀ en cache du labo (fichiers nommés, jamais l'API) et synthèse (clochette de porte, moteur du
garage, et reputation/outils/bruitages.py). Instants : metiers/<métier>.minutage.json (la même source que l'image) et
son/<métier>/evenements.json (entrées des passants, outils/evenements.py).
Sonie : gain linéaire vers -14 LUFS puis limiteur doux (crête visée ≤ -1 dBTP).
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
# prises du cache, par nom de fichier (lecture seule : aucun appel)
PRISES = {
    "encre": "sfx-prise1-5b3b43ba342698",      # goutte d'encre sur papier épais
    "coup": "sfx-prise0-27ed934021a5a4",       # doigt sur un carnet cartonné : coup mat
    "papier": "sfx-prise0-a00337ad72f206",     # feuille épaisse qui glisse
    "plume": "sfx-prise0-037044078da1ce",      # plume sur papier coton (2 s)
    "verre": "sfx-prise0-b2819f6087ceff",      # téléphone dos verre qui glisse
    "feutre": "sfx-prise0-91d355529a833c",     # petit objet qui glisse sur du feutre
    "touche": "sfx-6ccc6f5de6ac5b",            # toucher d'écran
    "clic": "sfx-bc74c7df3e870c",              # clic de bouton
    "souffle": "sfx-7017ae2169bab3",           # souffle court
}
# écart visé (dB) entre la crête du bruitage et le niveau efficace de la musique autour de l'instant
ECARTS = {"encre": 4.0, "coup": 3.0, "papier": 6.0, "plume": -3.0, "porte": 3.0, "tic": 4.0, "entree": 6.0,
          "touche": 3.0, "clic": 5.0, "verre": 8.0, "notif": 4.0, "toucher": 3.0, "souffle": 4.0, "logo": 0.0,
          "compte": 2.0, "moteur": 2.0}


def prise(nom):
    wav = CACHE / (PRISES[nom] + ".wav")
    assert wav.exists(), f"prise absente du cache (refusé : il faudrait la payer) : {wav}"
    s = labo.lire(wav)
    env = np.abs(s).max(axis=1)
    i = int(np.argmax(env > env.max() * 0.05))            # silence de tête coupé
    s = s[max(0, i - int(0.003 * SR)):]
    f = min(len(s), int(0.03 * SR))
    s[-f:] *= np.linspace(1, 0, f)[:, None]
    return B.normal(s)


def porte():
    """Clochette de porte de boutique : petite cloche de laiton secouée, trois coups qui s'amortissent."""
    s = np.zeros(int(1.4 * SR))
    for k, (dt, g) in enumerate(((0.0, 1.0), (0.085, 0.7), (0.19, 0.45), (0.31, 0.25))):
        c = labo.cloche(2489.0 * (1 + 0.004 * k), 1.0, brillance=0.8, decroissance=6.0)
        h = labo.cloche(3729.0, 0.6, brillance=0.4, decroissance=9.0)
        c[:len(h)] += 0.45 * h
        i = int(dt * SR)
        s[i:i + len(c)] += g * c[:len(s) - i]
    return B.normal(labo.reverbe(np.stack([s, s], 1), secondes=0.9, mix=0.2))


def moteur(duree=2.4):
    """Voiture qui démarre et s'éloigne : quatre-cylindres au ralenti (~ 27 Hz d'allumage), montée en régime, puis
    éloignement (niveau et brillance qui baissent). Synthèse sobre, sous la musique."""
    n = int(duree * SR)
    t = np.arange(n) / SR
    regime = 27 + 18 * np.clip((t - 0.35) / 0.8, 0, 1) ** 0.7
    ph = 2 * np.pi * np.cumsum(regime) / SR
    rng = np.random.default_rng(5)
    s = sum((0.9 ** k) * np.sin(k * ph + rng.uniform(0, 6)) for k in range(1, 9))
    s += 0.25 * np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * (1 + np.sin(ph))
    env = np.clip(t / 0.12, 0, 1) * np.where(t < 0.9, 1.0, np.exp(-(t - 0.9) / 0.6))
    # éloignement : passe-bas à une pôle dont la coupure descend
    out = np.zeros(n)
    y = 0.0
    for i in range(n):
        fc = 2400 * (1 - 0.8 * min(1, max(0, (t[i] - 0.8) / 1.4)))
        a = 1 - np.exp(-2 * np.pi * fc / SR)
        y += a * (s[i] - y)
        out[i] = y
    out *= env
    return B.normal(np.stack([out, out * 0.96], 1))


def lire_minutage(metier):
    return json.loads((ICI / "metiers" / f"{metier}.minutage.json").read_text())


def musique(M):
    """lit-1 lue d'un trait, décalée (film t = piste t + décalage) : la « résolution » de la piste tombe sur l'appui des
    étoiles, l'accord final sur la dernière image. Puis nivellement lent, creux sous les gestes (saisie, compteur), fondu
    final court."""
    mu = M["musique"]
    x = labo.lire(mu["piste"])
    D, o = M["duree"], mu["decalage"]
    n = int(D * SR)
    out = x[int(o * SR):int(o * SR) + n].copy()
    assert len(out) == n, "la piste est trop courte pour la fin"
    # nivellement lent : la piste passe de -24 dB (Rhodes seul) à -12 dB (résolution) ; on la ramène vers -17 dB efficaces
    # (gain lissé sur ~1 s, borné à -6 / +8 dB) pour que l'accroche ne soit pas plus basse que le corps
    w = int(1.0 * SR)
    pw = np.convolve(out.mean(axis=1) ** 2, np.hanning(w) / np.hanning(w).sum(), "same")
    gdb = np.clip(-17.0 - 10 * np.log10(pw + 1e-12), -6, 8)
    # creux de 5 dB sous les gestes rapides (après audit : touches et tics étaient noyés), rampes de 0,15 s
    t = np.arange(n) / SR
    for a, b in mu["creux"]:
        gdb -= 5.0 * np.clip(np.minimum((t - a) / 0.15, (b - t) / 0.15), 0, 1)
    k = int(0.3 * SR)
    gdb = np.convolve(np.pad(gdb, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
    out *= (10 ** (gdb / 20))[:, None]
    f = int(0.6 * SR)
    out[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    out[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
    return out


def fabriquer(metier):
    M = lire_minutage(metier)
    F = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    ev = json.loads((ICI / "son" / metier / "evenements.json").read_text())
    mus = musique(M)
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

    P = {k: prise(k) for k in PRISES}
    sortie = (lambda t, k=0: poser(moteur(), t, "moteur", pan=-0.2 + 0.1 * k, plus=-3 * k)) if F["sortie"] == "moteur" \
        else (lambda t, k=0: poser(porte(), t, "porte", pan=-0.15, plus=-2 * k))
    v, r, g, h, s, mo, fi = (M[k] for k in ("voisine", "ravies", "geste", "heures", "sms", "mois", "fin"))
    poser(P["encre"], 0.0, "encre")                                      # l'épingle du client, image 0
    poser(P["papier"], v["camera"] + 0.05, "papier", pan=0.1)            # la caméra recule
    poser(P["coup"], v["stamp"], "coup", pan=0.2)                        # le concurrent s'imprime
    poser(P["encre"], v["stamp"] + 0.01, "encre", pan=0.2)
    for e in ev:                                                         # chaque passant qui entre dans une épingle
        if e["entree"] is not None:
            poser(P["feutre"][:int(0.3 * SR)], e["entree"], "entree", pan=0.25 if e["cible"] == "conc" else -0.15)
    poser(P["papier"], r["camera"] + 0.05, "papier", pan=-0.1)           # retour chez le client
    for k, t0 in enumerate(r["sorties"]):                                # des clientes sortent (porte) / des voitures partent
        sortie(t0, 1)
    poser(P["papier"], g["camera"] + 0.05, "papier")                     # la carte de saisie se pose
    for n in range(14):
        poser(P["touche"] * (0.85 + 0.15 * ((n * 7) % 3) / 2), g["numero"] + g["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    for n in range(len(F["prenom"])):
        poser(P["touche"], g["prenom"] + g["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    poser(P["clic"], g["presse"], "clic")
    poser(P["encre"], h["coupe"], "encre")                               # l'horloge s'imprime
    sortie(h["porte"], 0)                                                # le client de l'histoire s'en va
    a0, a1 = h["tourne"]
    for q in range(1, 9):                                                # un tic par quart d'heure (inverse de power2.inOut)
        x = q / 8
        u = np.sqrt(x / 2) if x <= 0.5 else 1 - np.sqrt((1 - x) / 2)
        poser(B.tic(), a0 + (a1 - a0) * u, "tic", pan=0.1 if q % 2 else -0.1)
    poser(P["verre"], s["tel"] - 0.03, "verre")
    poser(B.notification(), s["bulle"] + 0.03, "notif")
    poser(P["touche"], s["toucher"], "toucher")
    poser(P["touche"], s["etoiles"], "toucher")                          # l'appui sur la 5e étoile
    m = B.normal(B.montee())
    t0 = s["etoiles"] - 0.02
    i, j = int(t0 * SR), int((t0 + 1.6) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, m, t0, gain_db=rms(mono[i:j]) - 3.0 - rms(m[:int(1.6 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(P["souffle"], s["sortie"], "souffle")
    poser(P["papier"], mo["coupe"] - 0.04, "papier")
    c0, c1 = mo["compte"]
    nn = F["final_avis"] - F["avis"]
    for k in range(1, nn + 1):                                           # un tic par avis (inverse de power2.inOut)
        x = (k - 1e-6) / nn
        u = np.sqrt(x / 2) if x <= 0.5 else 1 - np.sqrt((1 - x) / 2)
        poser(B.tic(), c0 + (c1 - c0) * u, "compte", pan=-0.15)
    poser(P["souffle"], fi["coupe"], "souffle")
    poser(P["encre"], fi["coupe"] + fi["vol"] - 0.02, "encre")
    poser(B.scintillement(), fi["mot"], "logo")

    d = ICI / "son" / metier
    d.mkdir(parents=True, exist_ok=True)
    labo.ecrire(d / "musique.wav", mus)
    labo.ecrire(d / "bruitages.wav", piste)
    mix = mus + piste
    brut = d / "mix-brut.wav"
    labo.ecrire(brut, mix / max(1.0, np.abs(mix).max() / 0.98))
    me = labo.mesurer(brut)
    sortie_ = d / "mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(brut), "-af",
                    f"volume={-14.0 - me['lufs']:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled",
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(sortie_)], check=True)
    (d / "journal-sons.json").write_text(json.dumps(sorted(journal), ensure_ascii=False))
    return sortie_, labo.mesurer(sortie_)


def livrer(metier, muet, sortie):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(muet), "-i", str(ICI / "son" / metier / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return sortie


if __name__ == "__main__":
    metier = sys.argv[1]
    if "--livrer" in sys.argv:
        i = sys.argv.index("--livrer")
        print(livrer(metier, sys.argv[i + 1], sys.argv[i + 2]))
    else:
        print(*fabriquer(metier))
