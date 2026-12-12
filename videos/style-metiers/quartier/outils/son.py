#!/usr/bin/env python3
"""Bande son de l'ébauche « C · Le quartier » : AUCUN appel payant.

    python3 outils/son.py                         → son/musique.wav, son/bruitages.wav, son/mix.wav + mesures
    python3 outils/son.py --livrer muet.mp4 sortie.mp4

Musique : reputation/ticket/son/lit-1.wav (Rhodes, contrebasse, balais, 96 BPM, fa majeur ; déjà payée le 25/11),
lue d'un trait avec un décalage de 3,0 s (minutage.js, clé « musique ») : groove à 3,26 s (Lys), tension à 18,26 s
(lecture du SMS), résolution à 22,0 s (étoiles), accord final jusqu'à la dernière image. Creux de 5 dB sous la saisie
et le compteur.
Bruitages : prises DÉJÀ en cache du labo (fichiers nommés, jamais l'API) et synthèse (reputation/outils/bruitages.py
et ci-dessous : clochette de porte). Instants : minutage.js (la même source que l'image) et son/evenements.json
(entrées des passants, calculées par la composition : outils/evenements.py).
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
          "compte": 2.0}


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


def lire_minutage():
    txt = (ICI / "minutage.js").read_text()
    return json.loads(txt[txt.index("{"):txt.rindex("}") + 1])


def musique(M):
    """lit-1 lue d'un trait, décalée (film t = piste t + décalage) : le groove entre sur l'arrivée de Lys, la « tension »
    (batterie coupée, contrebasse qui monte) tombe pendant la lecture du SMS, la « résolution » sur les étoiles, l'accord
    final finit le film. Puis nivellement lent, creux sous les gestes (saisie, compteur), fondu final court."""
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


def fabriquer():
    M = lire_minutage()
    ev = json.loads((ICI / "son" / "evenements.json").read_text())
    D = M["duree"]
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
    v, r, g, h, s, mo, fi = (M[k] for k in ("voisine", "ravies", "geste", "heures", "sms", "mois", "fin"))
    # 1 · accroche : l'épingle d'Ongles Garance (encre)
    poser(P["encre"], 0.0, "encre")
    # 2 · la voisine : la caméra recule (papier), Lys s'imprime (coup mat + encre)
    poser(P["papier"], v["camera"] + 0.05, "papier", pan=0.1)
    poser(P["coup"], v["lys"], "coup", pan=0.2)
    poser(P["encre"], v["lys"] + 0.01, "encre", pan=0.2)
    # 3 et 8 · chaque passant qui entre dans une épingle (chez Lys, puis deux mois plus tard chez Ongles Garance)
    for e in ev:
        if e["entree"] is not None:
            poser(P["feutre"][:int(0.3 * SR)], e["entree"], "entree", pan=0.25 if e["cible"] == "lys" else -0.15)
    # 4 · ravies : la caméra revient, la porte, la plume qui trace le chemin d'Inès
    poser(P["papier"], r["camera"] + 0.05, "papier", pan=-0.1)
    poser(porte(), r["porte"], "porte", pan=-0.15)
    plume = P["plume"].copy()
    m0, m1 = r["marche"]
    nn = min(len(plume), int((m1 - m0) * SR))
    plume = plume[:nn] * np.sin(np.linspace(0, np.pi, nn))[:, None] ** 0.6
    poser(plume, m0, "plume", pan=-0.2)
    # 5 · l'encaissement : coupe (papier), touches, clic
    poser(P["papier"], g["coupe"] - 0.04, "papier")
    for n in range(14):
        poser(P["touche"] * (0.85 + 0.15 * ((n * 7) % 3) / 2), g["numero"] + g["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    for n in range(4):
        poser(P["touche"], g["prenom"] + g["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    poser(P["clic"], g["presse"], "clic")
    # 6 · deux heures : l'horloge s'imprime, un tic à chaque quart d'heure parcouru
    poser(P["encre"], h["coupe"], "encre")
    a0, a1 = h["tourne"]
    for q in range(1, 9):                                      # 15, 30 … 120 minutes : inverse de power2.inOut
        x = q / 8
        u = np.sqrt(x / 2) if x <= 0.5 else 1 - np.sqrt((1 - x) / 2)
        poser(B.tic(), a0 + (a1 - a0) * u, "tic", pan=0.1 if q % 2 else -0.1)
    # 7 · l'iPhone (gabarit des films Réputation)
    poser(P["verre"], s["tel"] - 0.03, "verre")
    poser(B.notification(), s["bulle"] + 0.03, "notif")
    poser(P["touche"], s["toucher"], "toucher")
    m = B.normal(B.montee())
    t0 = s["etoiles"] - 0.05
    i, j = int(t0 * SR), int((t0 + 1.6) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, m, t0, gain_db=rms(mono[i:j]) - 3.0 - rms(m[:int(1.6 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(P["souffle"], s["sortie"], "souffle")
    # 8 · deux mois : coupe (papier), un tic par avis (inverse de power2.inOut)
    poser(P["papier"], mo["coupe"] - 0.04, "papier")
    c0, c1 = mo["compte"]
    for k in range(1, 29):
        x = (k - 1e-6) / 28
        u = np.sqrt(x / 2) if x <= 0.5 else 1 - np.sqrt((1 - x) / 2)
        poser(B.tic(), c0 + (c1 - c0) * u, "compte", pan=-0.15)
    # 9 · fin : l'épingle s'envole (souffle), se pose en point du ı (encre), le mot (scintillement)
    poser(P["souffle"], fi["coupe"], "souffle")
    poser(P["encre"], fi["coupe"] + fi["vol"] - 0.02, "encre")
    poser(B.scintillement(), fi["mot"], "logo")

    d = ICI / "son"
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
