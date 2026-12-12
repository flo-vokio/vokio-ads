#!/usr/bin/env python3
"""Bande son de « Vitrine de nuit » (12/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/son.py                 → son/mix.wav + mesures + journal
    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/son.py --livrer muet.mp4 sortie.mp4

Musique : « lit-1 » déjà produite pour « Le ticket » (Rhodes, contrebasse, balais, 96 BPM, fa majeur) : l'ambiance d'un
soir de semaine. Les 6,25 premières secondes sont sans batterie (la rue), les balais entrent à 6,25 s (l'intérieur).
Saut sur la grille au temps 30 du film (18,75 s) vers le temps 42 de la piste (accord final), comme son_courtes.py.
Bruitages : cache labo SEULEMENT (cache() refuse tout son absent : il faudrait le payer) et synthèse (bips de la
lampe LED, clochette de porte, interrupteurs, tics du compteur, notification, montée des étoiles, scintillement) ;
« lueur-montee » vient de la banque Tout s'explique (synthèse). Rumeur de rue : bruit rose filtré, sous la musique.
Instants : minutage.js (le même que l'image). Sonie : gain vers -14 LUFS puis limiteur doux (crête ≤ -1 dBTP).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
sys.path.insert(0, "/opt/vokio-ads/videos/reputation/outils")
import labo  # noqa: E402
import bruitages as B  # noqa: E402
from son_courtes import cache  # noqa: E402  (refuse tout son hors cache)

SR = labo.SR
MUS = Path("/opt/vokio-ads/videos/reputation/ticket/son/lit-1.wav")
BPM, PHASE, DEBUT, SAUT, ARRIVEE = 96, 0.011, 0, 30, 42
BANQUE_TSE = Path("/opt/studio-video/projets/tout-s-explique/son")
# écart (dB) entre la crête du bruitage et le niveau efficace de la musique autour de l'instant
ECARTS = dict(B.ECARTS, souffle=-6.0, bip=-4.0, clochette=-1.0, loquet=-4.0, inter=-5.0, compte=-9.0, vitre=-8.0, lueur=-3.0, tel=-6.0)


def minutage():
    s = (ICI / "minutage.js").read_text()
    return json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])


def musique(duree):
    assert (DEBUT + SAUT - ARRIVEE) % 4 == 0, "le saut doit relier deux instants au même temps de la mesure"
    x = labo.lire(MUS)
    b = 60 / BPM
    i0, n1 = int((PHASE + DEBUT * b) * SR), int(SAUT * b * SR)
    i2 = int((PHASE + ARRIVEE * b) * SR)
    n2 = int(duree * SR) - n1
    xf = int(0.08 * SR)
    a = x[i0:i0 + n1 + xf].copy()
    c = x[i2 - xf:i2 + n2].copy()
    assert len(c) == n2 + xf, "piste trop courte pour la fin"
    th = np.linspace(0, np.pi / 2, xf)[:, None]
    out = np.zeros((int(duree * SR), 2))
    out[:n1] = a[:n1]
    out[n1 - xf:n1] = a[n1 - xf:n1] * np.cos(th) + c[:xf] * np.sin(th)
    out[n1:] = c[xf:xf + len(out) - n1]
    # l'accord d'arrivée (temps 42 de la piste) sort 14 dB au-dessus de ce qui précède : adouci de 5 dB autour du saut
    t = np.arange(len(out)) / SR
    ts = SAUT * b
    env = 1 - (1 - 10 ** (-5 / 20)) * np.clip((t - (ts - 0.15)) / 0.15, 0, 1) * np.clip(((ts + 1.2) - t) / 0.6, 0, 1)
    out *= env[:, None]
    f = int(1.0 * SR)
    out[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    out[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
    return out


def passe_bas(sig, fc):
    """Filtre passe-bas d'ordre 1 appliqué deux fois (son entendu à travers une vitre)."""
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.asarray(sig, float).copy()
    for _ in range(2):
        z = np.zeros_like(y)
        acc = 0.0 if y.ndim == 1 else np.zeros(y.shape[1])
        for i in range(len(y)):
            acc = (1 - a) * y[i] + a * acc
            z[i] = acc
        y = z
    return y


def bip():
    """Bip de minuteur d'une lampe LED : sinus aigu bref (do 7), attaque nette, 90 ms, entendu à travers la vitrine."""
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.004) * np.minimum(1, (0.09 - t) / 0.012)
    s = np.sin(2 * np.pi * 2093.0 * t) * env
    return passe_bas(s, 3000)


def clochette():
    """Clochette de porte en laiton : 3 frappes qui s'espacent et s'éteignent (balancement amorti), partiels inharmoniques."""
    s = np.zeros(int(1.8 * SR))
    for k, (d, g) in enumerate(((0.0, 1.0), (0.21, 0.62), (0.44, 0.38), (0.69, 0.2))):
        c = np.zeros(int(1.2 * SR))
        for f, a in ((2310.0, 1.0), (3160.0, 0.55), (4720.0, 0.3), (1480.0, 0.25)):
            x = labo.cloche(f * (1 + 0.004 * k), 1.2, brillance=0.6, decroissance=4.5 + k)
            c[:len(x)] += a * x[:len(c)]
        i = int(d * SR)
        s[i:i + len(c)] += g * c[:len(s) - i]
    return labo.reverbe(np.stack([s, s], 1), secondes=0.9, mix=0.16)


def loquet():
    """Pêne de la porte qui retombe : choc sourd + petit claquement métallique."""
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    choc = np.sin(2 * np.pi * 95 * t) * np.exp(-t / 0.025)
    cl = np.random.default_rng(11).standard_normal(n) * np.exp(-t / 0.006) * 0.5
    return choc + np.convolve(cl, np.ones(3) / 3, "same")


def inter():
    """Interrupteur mural : deux petits contacts à 12 ms."""
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    r = np.random.default_rng(5).standard_normal(n)
    a = r * np.exp(-t / 0.003)
    b = np.roll(r * np.exp(-t / 0.002), int(0.012 * SR)) * 0.6
    return np.convolve(a + b, np.ones(4) / 4, "same")


def rumeur(duree, m):
    """Rumeur lointaine de la rue (bruit rose très filtré), seulement quand on est dehors."""
    n = int(duree * SR)
    r = labo.bruit_rose(n, graine=4)
    r = passe_bas(r[::4], 90)                           # calcul à SR/4 (rapide) : coupure effective ~360 Hz
    r = np.repeat(r, 4)[:n]
    t = np.arange(n) / SR
    dehors = np.ones(n)
    for a, b in ((m["retour"]["vitre"], m["sortie"]["recul"] + 0.35), (m["fin"]["pousse_fin"] - 0.4, duree + 1)):
        dehors *= 1 - np.clip((t - a) / 0.4, 0, 1) * np.clip((b - t) / 0.4, 0, 1)
    r = r / (np.abs(r).max() + 1e-9) * dehors
    return np.stack([r, np.roll(r, int(0.013 * SR))], 1)


def instants_compteur(R):
    """Instants où le compteur change de valeur (power2.inOut de GSAP, arrondi)."""
    d0, d1, a, b = R["compte"], R["compte_fin"], R["de"], R["a"]
    ts = np.linspace(d0, d1, 4000)
    p = (ts - d0) / (d1 - d0)
    e = np.where(p < 0.5, 2 * p * p, 1 - (-2 * p + 2) ** 2 / 2)
    n = np.round(a + (b - a) * e)
    return [float(ts[i]) for i in range(1, len(ts)) if n[i] != n[i - 1]]


def fabriquer():
    m = minutage()
    duree = m["duree"]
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

    touche = cache("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", 0.5)
    clic = cache("soft satisfying UI button click, clean, short, modern app", 0.5)
    glisse = cache("very soft short airy whoosh, subtle swipe, clean", 0.7)
    v, r, c, s, T, R, F = m["voisine"], m["retour"], m["comptoir"], m["sortie"], m["tel"], m["resultat"], m["fin"]

    # la rue : panoramiques
    poser(glisse, v["pan"] - 0.05, "souffle", pan=0.25)
    poser(glisse, r["pan"] - 0.05, "souffle", pan=-0.25)
    # la lampe LED : 3 bips de fin de minuteur, puis elle s'éteint ; on passe la vitre
    for k, tb in enumerate(r["bips"]):
        poser(bip(), tb, "bip", pan=-0.1)
    poser(inter() * 0.5, r["lampe_off"], "inter", pan=-0.1, plus=-4)
    poser(glisse, r["vitre"], "vitre")
    # le comptoir : la vraie saisie (touches), le bouton
    poser(glisse, c["pan"], "souffle", pan=0.2, plus=-3)
    for n in range(14):
        poser(touche * (0.85 + 0.15 * ((n * 7) % 3) / 2), c["numero"] + c["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    for n in range(4):
        poser(touche, c["prenom"] + c["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    poser(clic, c["presse"], "clic")
    # la sortie : la clochette (elle sonne quand la porte bouge), le pêne, la boutique ferme
    poser(clochette(), s["clochette"], "clochette", pan=0.35)
    poser(loquet(), s["loquet"], "loquet", pan=0.35)
    poser(clochette()[: int(0.6 * SR)] * 0.5, s["loquet"] + 0.01, "clochette", pan=0.35, plus=-7)
    poser(inter(), s["plafonnier"], "inter", pan=-0.15)
    poser(inter(), s["enseigne"], "inter", pan=0.15)
    # l'iPhone
    poser(glisse, T["tel"] - 0.05, "tel")
    poser(B.notification(), T["bulle"] + 0.03, "notif")
    poser(touche, T["toucher"], "toucher")
    mt = B.normal(B.montee())
    t0 = T["etoiles"] - 0.05
    i, j = int(t0 * SR), int((t0 + 1.6) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, mt, t0, gain_db=rms(mono[i:j]) - 6.0 - rms(mt[:int(1.6 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(glisse, T["sortie"], "tel", plus=-3)
    # le résultat : un tic par avis (28), le deuxième poste s'allume
    for k, tc in enumerate(instants_compteur(R)):
        poser(B.tic(), tc, "compte", pan=0.08 if k % 2 else -0.08)
    poser(inter(), R["lampe2"], "inter", pan=0.1)
    poser(bip(), R["lampe2"] + 0.15, "bip", pan=0.1, plus=-3)
    # la fin : la lumière monte, le point se pose
    lueur = labo.lire(BANQUE_TSE / "lueur-montee.wav")
    poser(lueur, F["pousse"] + 0.25, "lueur")
    poser(B.scintillement(), F["ivoire"] - 0.02, "logo")

    amb = rumeur(duree, m)
    rue = amb * 10 ** ((niveau(1.0) - 16 - 20 * np.log10(np.sqrt((amb[:SR * 2] ** 2).mean()) + 1e-9)) / 20)

    d = ICI / "son"
    d.mkdir(exist_ok=True)
    labo.ecrire(d / "musique.wav", mus)
    labo.ecrire(d / "bruitages.wav", piste + rue)
    mix = mus + piste + rue
    brut = d / "mix-brut.wav"
    labo.ecrire(brut, mix / max(1.0, np.abs(mix).max() / 0.98))
    me = labo.mesurer(brut)
    sortie = d / "mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(brut), "-af",
                    f"volume={-14.0 - me['lufs']:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled",
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(sortie)], check=True)
    (d / "journal-sons.json").write_text(json.dumps(sorted(journal), ensure_ascii=False))
    return sortie, labo.mesurer(sortie), len(journal)


def livrer(muet, sortie):
    mix = ICI / "son" / "mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", muet, "-i", str(mix), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sortie], check=True)
    print("livré :", sortie)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--livrer":
        livrer(sys.argv[2], sys.argv[3])
    else:
        print(fabriquer())
