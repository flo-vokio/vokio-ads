#!/usr/bin/env python3
"""Bande son de la série nature morte par métier (12/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son_serie.py <metier>            → films/<metier>/son/
    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son_serie.py <metier> --mesurer  → gestes.txt
    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son_serie.py <metier> --livrer muet.mp4 sortie.mp4

Même recette que outils/son.py (onglerie auditée) : musique lit-1 (déjà payée) prise au temps 12, un saut en arrière de
k mesures pour que l'accord final tombe juste avant le wordmark et tienne jusqu'au bout ; bruitages du cache labo
(prises déjà payées) ou synthétisés (tondeuse, bip, tics, notification, montée, scintillement) ; musique baissée de
5 dB sous chaque geste ; sonie -14 LUFS, crête ≤ -1 dBTP. Instants : films/<metier>/minutage.json (même source que
l'image) ; sons du poste : outils/objets.py (POSTES[...]["sons"]).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/showcase/son")
sys.path.insert(0, "/opt/vokio-ads/videos/reputation/outils")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import labo  # noqa: E402
import bruitages as B  # noqa: E402
import objets as O  # noqa: E402

SR = labo.SR
CACHE = Path("/opt/vokio-ads/videos/showcase/son/cache")
MUSIQUE = Path("/opt/vokio-ads/videos/reputation/ticket/son/lit-1.wav")
BPM, PHASE, DEBUT, SAUT_DE, ACCORD = 96, 0.011, 12, 36, 41
ECARTS = dict(touche=1.5, toucher=2.0, clic=4.0, notif=3.0, logo=0.0, tic=-1.0, tic_fin=3.0, verre=5.0, papier=8.5,
              pose=4.0, part=7.5, souffle=-1.0, capsule=7.5, ticket=5.0, tel=3.0, souffle_geste=6.0, ciseaux=4.0,
              tondeuse=2.0, stylo=6.0, cles=4.0, seche=3.0, moteur=10.0)
DUCK_DB = 5.0


def prise(nom):
    f = CACHE / nom
    assert f.exists(), f"bruitage absent du cache (refusé) : {nom}"
    s = labo.lire(f)
    env = np.abs(s).max(axis=1)
    i = int(np.argmax(env > env.max() * 0.05))
    s = s[max(0, i - int(0.003 * SR)):]
    n = min(len(s), int(0.03 * SR))
    s[-n:] *= np.linspace(1, 0, n)[:, None]
    return B.normal(s)


def tondeuse(duree=0.9):
    """Tondeuse : moteur à ~120 Hz, harmoniques, léger battement ; démarrage 40 ms, arrêt qui ralentit 150 ms."""
    t = np.arange(int(duree * SR)) / SR
    f = 118 * np.where(t > duree - 0.15, 1 - 0.35 * (t - (duree - 0.15)) / 0.15, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(a * np.sign(np.sin(k * ph)) * 0.3 + a * np.sin(k * ph) for k, a in ((1, 1.0), (2, 0.5), (3, 0.35), (5, 0.2)))
    s *= 1 + 0.15 * np.sin(2 * np.pi * 9 * t)
    env = np.minimum(1, t / 0.04) * np.where(t > duree - 0.15, np.clip((duree - t) / 0.15, 0, 1), 1)
    s = np.convolve(s * env, np.ones(6) / 6, "same")
    return B.normal(np.stack([s, s], 1))


def moteur():
    """Voiture qui démarre et s'éloigne (synthèse, 13/12) : démarreur (trois tours, bruit filtré modulé à 11 Hz),
    le moteur prend (allumage ~26 Hz et harmoniques, bruit de combustion), un coup d'accélérateur, puis il s'éloigne
    (niveau qui baisse, aigus qui tombent) ; 2,4 s."""
    sr = SR
    t = np.arange(int(2.4 * sr)) / sr
    g = np.random.default_rng(17)
    bruit = g.standard_normal(len(t))
    # démarreur 0-0,5 s : grondement mécanique pulsé
    dem = np.convolve(bruit, np.ones(30) / 30, "same") * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 11 * t)))
    dem *= np.where(t < 0.5, np.minimum(1, t / 0.03), 0) * 1.6
    # moteur : fréquence d'allumage qui monte (coup d'accélérateur) puis se pose au ralenti
    f = np.where(t < 0.5, 0, 26 + 22 * np.exp(-((t - 0.95) / 0.22) ** 2))
    ph = 2 * np.pi * np.cumsum(f) / sr
    mot = sum(a * np.sin(k * ph) for k, a in ((1, 1.0), (2, 0.6), (3, 0.45), (4, 0.3), (6, 0.15)))
    mot += 0.35 * np.convolve(bruit, np.ones(12) / 12, "same") * (0.6 + 0.4 * np.sin(ph))
    env = np.where(t < 0.5, 0, np.minimum(1, (t - 0.5) / 0.06)) * np.where(t > 1.3, np.exp(-(t - 1.3) / 0.45), 1)
    s = dem + mot * env
    # éloignement : passe-bas qui se referme (moyenne glissante plus longue en fin)
    out = s.copy()
    for k, (a, b) in enumerate(((1.3, 1.7), (1.7, 2.4))):
        i, j = int(a * sr), int(b * sr)
        out[i:j] = np.convolve(s, np.ones(6 + 10 * k) / (6 + 10 * k), "same")[i:j]
    n = int(0.05 * sr)
    out[-n:] *= np.linspace(1, 0, n)
    return B.normal(np.stack([out, out * 0.96], 1))


def cles_son():
    """Trousseau ramassé : quatre petits tintements métalliques rapprochés."""
    s = np.zeros(int(0.6 * SR))
    for k, (f, d) in enumerate(((3150, 0.0), (4210, 0.05), (2830, 0.11), (3720, 0.17))):
        c = labo.cloche(f, 0.35, brillance=0.5, decroissance=14) * (0.9 - 0.12 * k)
        i = int(d * SR)
        s[i:i + len(c)] += c[:len(s) - i]
    return B.normal(np.stack([s, s], 1))


def musique(duree, mot):
    x = labo.lire(MUSIQUE)
    b = 60 / BPM
    # saut en arrière de J temps (multiple de 4) : l'accord final (temps ACCORD) tombe au plus 2,5 s avant le wordmark
    J = max(0, 4 * int(((mot / b) - (ACCORD - DEBUT)) // 4))
    n = int(duree * SR)
    if J == 0:
        i0 = int((PHASE + DEBUT * b) * SR)
        out = x[i0:i0 + n].copy()
    else:
        vers = SAUT_DE - J
        i0, i1, i2 = (int((PHASE + k * b) * SR) for k in (DEBUT, SAUT_DE, vers))
        n1 = i1 - i0
        xf = int(0.08 * SR)
        a, c = x[i0:i1 + xf], x[i2 - xf:i2 + (n - n1)]
        assert len(c) == n - n1 + xf, "la piste est trop courte"
        th = np.linspace(0, np.pi / 2, xf)[:, None]
        out = np.zeros((n, 2))
        out[:n1] = a[:n1]
        out[n1 - xf:n1] = a[n1 - xf:n1] * np.cos(th) + c[:xf] * np.sin(th)
        out[n1:] = c[xf:]
    f = int(0.5 * SR)
    out[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    a = int(0.25 * SR)
    out[:a] *= np.linspace(0, 1, a)[:, None] ** 0.5
    return out, J


def fabriquer(metier):
    F = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    T = json.loads((ICI / "films" / metier / "minutage.json").read_text())
    duree = T["duree"]
    mus, J = musique(duree, T["mot"])
    mono = mus.mean(axis=1)
    piste = np.zeros_like(mus)
    journal, canards = [], []

    def niveau(t, plancher=-30.0):
        i, d = int(t * SR), int(0.15 * SR)
        z = mono[max(0, i - d):i + d]
        return max(plancher, 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))

    def poser(sig, t, genre, pan=0.0, plus=0.0, duck=True):
        labo.placer(piste, B.normal(sig), t, gain_db=niveau(t) + ECARTS[genre] + 1.0 + plus, pan=pan)
        journal.append((round(t, 3), genre))
        if duck:
            canards.append(t)

    S = dict(papier=prise("sfx-prise3-b33fd35f273e61.wav"), tape=prise("sfx-prise2-64078d574e8786.wav"),
             objet=prise("sfx-prise1-49d349fe354dcc.wav"), tel=prise("sfx-prise2-1a64d190a5edf0.wav"),
             souffle=prise("sfx-7017ae2169bab3.wav"), ticket=prise("sfx-52d255ea48e357.wav"),
             touche=prise("sfx-6ccc6f5de6ac5b.wav"), clic=prise("sfx-bc74c7df3e870c.wav"),
             ciseaux=prise("sfx-eb1875baa36317.wav"), stylo=prise("sfx-prise1-e01d4a0b99b50d.wav")[:int(0.45 * SR)],
             tondeuse=tondeuse(), cles=cles_son(), moteur=moteur())
    # sèche-cheveux qui se tait : la fin de la prise du cache (souffle établi), coupée en 0,35 s
    sc = prise("sfx-ea93e1c3279510.wav")
    sc = sc[int(2.6 * SR):int(3.3 * SR)].copy()
    sc[-int(0.35 * SR):] *= np.linspace(1, 0, int(0.35 * SR))[:, None] ** 2
    S["seche"] = B.normal(sc)
    # une clé plate posée sur l'établi : le contact sourd + un tintement d'acier court
    ting = np.stack([labo.cloche(2400, 0.3, brillance=0.5, decroissance=16)] * 2, 1)
    metal = np.zeros((max(len(S["tape"]), len(ting)), 2))
    metal[:len(S["tape"])] += 0.8 * S["tape"]
    metal[:len(ting)] += 0.45 * B.normal(ting)
    S["metal"] = B.normal(metal)
    pose_d, leve = T["pose"], T["leve"]

    def posee(t0, contact, pan=0.0):
        poser(S["papier"][:int(0.45 * SR)], t0 + 0.05, "papier", pan)
        poser(S["tape"], contact - 0.01, "pose", pan)

    def reprise(t, pan=0.0):
        poser(S["papier"][:int(0.55 * SR)], t + leve - 0.03, "part", pan)

    K = T["contacts"]
    posee(T["b"], K["fiche_b"], 0.1)
    reprise(T["b_reprise"], 0.35)
    for p in ("pan1", "pan2"):
        poser(S["souffle"], T[p] + 0.1, "souffle")
    # le poste du métier
    for quand, dt, nom, genre in O.POSTES[F["poste"]]["sons"]:
        sig = S[nom]
        if nom in ("papier", "objet"):
            sig = sig[:int(0.45 * SR)]
        poser(sig, T[quand] + dt, genre, 0.1)
    # la caisse
    poser(S["cles"] if F["ticket"] is None else S["ticket"], T["ticket_pose"] + 0.02, "cles" if F["ticket"] is None else "ticket", 0.35)
    poser(S["tape"], K["ticket"] - 0.01, "pose", 0.35, plus=-3)
    posee(T["carte"], K["carte_app"], -0.1)
    for n in range(14):
        poser(S["touche"] * (0.85 + 0.15 * ((n * 7) % 3) / 2), T["numero"] + T["pas"] * n, "touche", 0.12 if n % 2 else -0.12, duck=False)
    for n in range(len(F["prenom"])):
        poser(S["touche"], T["prenom"] + T["pas_prenom"] * n, "touche", 0.12 if n % 2 else -0.12, duck=False)
    poser(S["cles"] if F["ticket"] is None else S["ticket"], T["ticket"] + 0.02, "cles" if F["ticket"] is None else "ticket", 0.3)
    poser(S["clic"], T["presse"], "clic")
    if F["ticket"] is None:                    # garage : le client repart, la voiture démarre et s'éloigne
        poser(S["moteur"], T["ticket"] + 0.45, "moteur", -0.2)
    reprise(T["carte_reprise"], -0.3)
    # le SMS
    poser(S["tel"][:int(0.6 * SR)], T["tel"] + 0.05, "tel")
    poser(S["tape"], T["tel"] + 0.55 - 0.01, "pose")
    poser(B.notification(), T["bulle"] + 0.03, "notif")
    poser(S["touche"], T["toucher"], "toucher")
    poser(S["touche"], T["etoiles"] - 0.02, "toucher")
    m = B.normal(B.montee())
    t0 = T["etoiles"] - 0.05
    canards.append(t0)
    ii, jj = int(t0 * SR), int((t0 + 1.2) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, m, t0, gain_db=rms(mono[ii:jj]) - DUCK_DB + 1.0 - rms(m[:int(1.2 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(S["tel"][:int(0.45 * SR)], T["sms_sortie"] + 0.1, "part")
    # le compteur
    posee(T["fiche"], K["fiche_retour"])
    canards.append(("plage", T["tics"][0] - 0.05, T["tics"][-1] + 0.2))
    for t in T["tics"][:-1]:
        poser(B.tic(), t, "tic", duck=False)
    poser(B.tic(), T["tics"][-1], "tic_fin", duck=False)
    reprise(T["reprise"], 0.1)
    poser(B.scintillement(), T["mot"] + 0.3, "logo")

    env = np.ones(len(mus))
    a, tenu, r = int(0.04 * SR), int(0.25 * SR), int(0.12 * SR)
    bas = 10 ** (-DUCK_DB / 20)
    for c in canards:
        i1, i2 = (int(c[1] * SR), int(c[2] * SR)) if isinstance(c, tuple) else (int(c * SR) - a, int(c * SR) + tenu)
        i1 = max(0, i1)
        g = np.ones(min(len(env), i2 + r) - i1)
        g[:a] = np.linspace(1, bas, a)[:len(g[:a])]
        g[a:i2 - i1] = bas
        g[i2 - i1:] = np.linspace(bas, 1, r)[:len(g) - (i2 - i1)]
        env[i1:i1 + len(g)] = np.minimum(env[i1:i1 + len(g)], g)
    mus = mus * env[:, None]

    d = ICI / "films" / metier / "son"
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
    return sortie, labo.mesurer(sortie), J


def mesurer_gestes(metier):
    d = ICI / "films" / metier / "son"
    s, m = labo.lire(d / "bruitages.wav").mean(axis=1), labo.lire(d / "musique.wav").mean(axis=1)
    j = json.loads((d / "journal-sons.json").read_text())
    db = lambda v: 20 * np.log10(v + 1e-9)
    lignes, mauvais = [], 0
    for t, genre in j:
        i0, i1 = int(t * SR), int((t + 0.15) * SR)
        cr, rb, rm = db(np.abs(s[i0:i1]).max()), db(np.sqrt((s[i0:i1] ** 2).mean())), db(np.sqrt((m[i0:i1] ** 2).mean()))
        seuil = -3 if genre in ("tic", "tic_fin", "touche") else -6 if genre == "souffle" else 3
        ok = cr - rm >= seuil
        mauvais += not ok
        lignes.append(f"{t:7.3f}  {genre:13} crête {cr - rm:+5.1f} dB  efficace {rb - rm:+5.1f} dB  {'ok' if ok else 'TROP BAS'}")
    texte = "\n".join(lignes) + f"\n{len(j)} gestes, {mauvais} sous le seuil\n"
    (d / "gestes.txt").write_text(texte)
    return texte


def livrer(metier, muet, sortie):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(muet), "-i", str(ICI / "films" / metier / "son" / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return sortie


if __name__ == "__main__":
    metier = sys.argv[1]
    if "--mesurer" in sys.argv:
        print(mesurer_gestes(metier).splitlines()[-1])
    elif "--livrer" in sys.argv:
        i = sys.argv.index("--livrer")
        print(livrer(metier, sys.argv[i + 1], sys.argv[i + 2]))
    else:
        print(*fabriquer(metier))
