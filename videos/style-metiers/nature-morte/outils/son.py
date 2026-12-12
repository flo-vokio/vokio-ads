#!/usr/bin/env python3
"""Bande son de la nature morte (12/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son.py                       → son/mix.wav + mesures
    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/son.py --livrer muet.mp4 sortie.mp4

Musique : reputation/ticket/son/lit-1.wav (Rhodes, contrebasse, balais, 96 BPM, fa majeur), déjà payée le 25/11,
prise à partir du temps 12 (le groove entre au temps 16, film 2,5 s), un seul saut en arrière de 3 mesures (temps 36 →
24, film 15,0 s, fondu de 80 ms à puissance constante) pour que l'accord final tenu (temps 41) tombe sur le wordmark
(film 25,6 s) et se prolonge jusqu'à la fin (29 s).
12/12, après audit (C1 : gestes inaudibles) : la musique est BAISSÉE de 5 dB autour de chaque geste (40 ms avant,
tenue 0,25 s, retour en 0,12 s) et les bruitages sont remontés ; `--mesurer` vérifie que chaque geste ressort.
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
BPM, PHASE, DEBUT, SAUT_DE, SAUT_VERS = 96, 0.011, 12, 36, 24

# Écart (dB) entre la crête du bruitage et le niveau efficace de la musique autour de l'instant
ECARTS = dict(touche=0.0, toucher=2.0, clic=4.0, notif=3.0, logo=0.0, tic=-1.0, tic_fin=3.0,
              verre=5.0, papier=7.0, pose=4.0, part=6.0, souffle=-1.0, capsule=5.0, ticket=5.0, tel=3.0)
DUCK_DB = 5.0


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
    b = 60 / BPM
    assert (SAUT_DE - SAUT_VERS) % 4 == 0, "le saut doit relier deux instants au même temps de la mesure"
    i0, i1, i2 = (int((PHASE + k * b) * SR) for k in (DEBUT, SAUT_DE, SAUT_VERS))
    n1, n = i1 - i0, int(duree * SR)
    xf = int(0.08 * SR)
    a, c = x[i0:i1 + xf], x[i2 - xf:i2 + (n - n1)]
    assert len(c) == n - n1 + xf, "la piste est trop courte"
    th = np.linspace(0, np.pi / 2, xf)[:, None]
    out = np.zeros((n, 2))
    out[:n1] = a[:n1]
    out[n1 - xf:n1] = a[n1 - xf:n1] * np.cos(th) + c[:xf] * np.sin(th)
    out[n1:] = c[xf:]
    f = int(0.5 * SR)                        # fondu court : l'accord final s'entend jusqu'à la dernière image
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

    canards = []

    def poser(sig, t, genre, pan=0.0, plus=0.0, duck=True):
        labo.placer(piste, B.normal(sig), t, gain_db=niveau(t) + ECARTS[genre] + 1.0 + plus, pan=pan)
        journal.append((round(t, 3), genre))
        if duck:
            canards.append(t)

    papier = prise("sfx-prise3-b33fd35f273e61.wav")      # une feuille de papier épais qui glisse sur un bureau
    tape = prise("sfx-prise2-64078d574e8786.wav")        # un doigt tape une fois sur un carnet : contact sourd
    objet = prise("sfx-prise1-49d349fe354dcc.wav")       # petit objet lisse qui glisse sur un feutre
    tel = prise("sfx-prise2-1a64d190a5edf0.wav")         # téléphone à dos de verre qui glisse sur un bureau verni
    souffle = prise("sfx-7017ae2169bab3.wav")            # souffle d'air très doux
    ticket = prise("sfx-52d255ea48e357.wav")             # un ticket qui glisse sur un comptoir
    touche = prise("sfx-6ccc6f5de6ac5b.wav")             # toucher d'écran
    clic = prise("sfx-bc74c7df3e870c.wav")               # clic de bouton

    F, P, C, S, R, Fi, K = M["fiches"], M["poste"], M["caisse"], M["sms"], M["resultat"], M["fin"], M["contacts"]
    leve = M["leve"]

    def posee(t0, contact, pan=0.0, genre="pose"):
        """Objet posé : le glissement accompagne le trajet, le contact sourd tombe sur l'image du contact."""
        poser(papier[:int(0.45 * SR)], t0 + 0.05, "papier", pan)
        poser(tape, contact - 0.01, genre, pan)

    def reprise(t, pan=0.0):
        poser(papier[:int(0.55 * SR)], t + leve - 0.03, "part", pan)

    # 2 · fiche voisine posée, puis emportée
    posee(F["b"], K["fiche_b"], pan=0.1)
    reprise(F["b_reprise"], pan=0.35)
    # panoramiques : un souffle discret
    for p in ("pan1", "pan2"):
        poser(souffle, M[p]["debut"] + 0.1, "souffle")
    # 4 · le poste : la capsule choisie glisse hors de l'éventail, le flacon de sa couleur est posé (toc de verre),
    #     l'éventail se referme (glissement de papier puis petit contact)
    poser(objet[:int(0.35 * SR)], P["choisie"], "capsule", 0.1)
    poser(objet[:int(0.4 * SR)], P["flacon"] + 0.05, "papier", 0.3)
    poser(tape, K["flacon"] - 0.01, "verre", 0.3)
    poser(papier[:int(0.5 * SR)], P["ferme"] + 0.2, "part", -0.1, plus=2)
    poser(tape, P["ferme"] + 0.2 + 0.6 - 0.01, "pose", -0.1, plus=-4)
    # 5 · la carte de l'app posée, le numéro, le prénom, le ticket qui part, le bouton, la carte reprise
    poser(ticket, C["ticket_pose"] + 0.02, "ticket", 0.35)          # le ticket posé par la droite
    poser(tape, C["ticket_pose"] + M["pose"] - 0.01, "pose", 0.35, plus=-3)
    posee(C["carte"], K["carte_app"], pan=-0.1)
    for n in range(14):
        poser(touche * (0.85 + 0.15 * ((n * 7) % 3) / 2), C["numero"] + C["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12, duck=False)
    for n in range(4):
        poser(touche, C["prenom"] + C["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12, duck=False)
    poser(ticket, C["ticket"] + 0.02, "ticket", 0.3)
    poser(clic, C["presse"], "clic")
    reprise(C["carte_reprise"], pan=-0.3)
    # 6 · l'iPhone posé à plat (contact à 0,55 s), le SMS, le toucher, l'appui sur la 5e étoile, l'iPhone repris
    poser(tel[:int(0.6 * SR)], S["tel"] + 0.05, "tel")
    poser(tape, S["tel"] + 0.55 - 0.01, "pose")
    poser(B.notification(), S["bulle"] + 0.03, "notif")
    poser(touche, S["toucher"], "toucher")
    poser(touche, S["etoiles"] - 0.04, "toucher")
    m = B.normal(B.montee())
    t0 = S["etoiles"] - 0.05
    canards.append(t0)
    ii, jj = int(t0 * SR), int((t0 + 1.2) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, m, t0, gain_db=rms(mono[ii:jj]) - DUCK_DB + 1.0 - rms(m[:int(1.2 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(tel[:int(0.45 * SR)], S["sortie"] + 0.1, "part")
    # 7 · la fiche revient, le compteur : un tic par avis (le dernier plus présent)
    posee(R["fiche"], K["fiche_retour"])
    canards.append(("plage", M["tics"][0] - 0.05, M["tics"][-1] + 0.2))
    for t in M["tics"][:-1]:
        poser(B.tic(), t, "tic", duck=False)
    poser(B.tic(), M["tics"][-1], "tic_fin", duck=False)
    reprise(R["reprise"], pan=0.1)
    # 8 · la fin : le scintillement sur le battement du point solaire
    poser(B.scintillement(), Fi["mot"] + 0.35, "logo")

    # la musique baisse sous chaque geste (appliqué APRÈS le placement : les niveaux de référence restent ceux de la
    # musique pleine, l'écart réel bruitage / musique gagne donc DUCK_DB)
    env = np.ones(len(mus))
    a, tenu, r = int(0.04 * SR), int(0.25 * SR), int(0.12 * SR)
    bas = 10 ** (-DUCK_DB / 20)
    for c in canards:
        if isinstance(c, tuple):
            _, t1, t2 = c
            i1, i2 = int(t1 * SR), int(t2 * SR)
        else:
            i1, i2 = int(c * SR) - a, int(c * SR) + tenu
        i1 = max(0, i1)
        g = np.ones(min(len(env), i2 + r) - i1)
        g[:a] = np.linspace(1, bas, a)[:len(g[:a])]
        g[a:i2 - i1] = bas
        g[i2 - i1:] = np.linspace(bas, 1, r)[:len(g) - (i2 - i1)]
        env[i1:i1 + len(g)] = np.minimum(env[i1:i1 + len(g)], g)
    mus = mus * env[:, None]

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


def mesurer_gestes():
    """Pour chaque geste du journal : crête du bruitage et niveau efficace de la musique (déjà baissée) sur 150 ms
    à partir du geste, et leur écart. Critère : crête ≥ +3 dB au-dessus de la musique (tics ≥ -3 dB)."""
    d = ICI / "son"
    s, m = labo.lire(d / "bruitages.wav").mean(axis=1), labo.lire(d / "musique.wav").mean(axis=1)
    j = json.loads((d / "journal-sons.json").read_text())
    db = lambda v: 20 * np.log10(v + 1e-9)
    lignes, mauvais = [], 0
    for t, genre in j:
        i0, i1 = int(t * SR), int((t + 0.15) * SR)
        cr, rb, rm = db(np.abs(s[i0:i1]).max()), db(np.sqrt((s[i0:i1] ** 2).mean())), db(np.sqrt((m[i0:i1] ** 2).mean()))
        # tics et touches en rafale : -3 dB ; souffle des panoramiques (mouvement de caméra, pas un geste) : -6 dB
        seuil = -3 if genre in ("tic", "tic_fin", "touche") else -6 if genre == "souffle" else 3
        ok = cr - rm >= seuil
        mauvais += not ok
        lignes.append(f"{t:7.3f}  {genre:9} crête {cr - rm:+5.1f} dB  efficace {rb - rm:+5.1f} dB  {'ok' if ok else 'TROP BAS'}")
    texte = "\n".join(lignes) + f"\n{len(j)} gestes, {mauvais} sous le seuil\n"
    (d / "gestes.txt").write_text(texte)
    return texte


def livrer(muet, sortie):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(muet), "-i", str(ICI / "son" / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return sortie


if __name__ == "__main__":
    if "--mesurer" in sys.argv:
        print(mesurer_gestes())
    elif "--livrer" in sys.argv:
        i = sys.argv.index("--livrer")
        print(livrer(sys.argv[i + 1], sys.argv[i + 2]))
    else:
        print(*fabriquer())
