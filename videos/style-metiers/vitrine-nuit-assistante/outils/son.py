#!/usr/bin/env python3
"""Bande son de « Vitrine de nuit · assistante » (garage, 24/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/son.py                → son/mix.wav
    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/son.py --livrer muet.mp4 sortie.mp4

Reprend vitrine-nuit/outils/son.py (importé : mêmes synthèses, même musique « lit-1 », même rumeur de rue, même
sonie -14 LUFS / crête ≤ -1 dBTP), avec les sons de CETTE histoire, tous au minutage de film/minutage.js :
- tonalité d'appel française (440 Hz) entendue « dans le téléphone » du client, chez le voisin puis chez nous ;
- bip de messagerie chez le voisin, déclic du raccroché ;
- le déclic du décroché, puis la VRAIE voix de la ligne de démonstration garage du site (/opt/vokio-site/assets/
  appel-garage.mp3, 0 à 4,6 s : « Bonjour, je suis Sarah, l'assistante vocale du Garage du Rond-Point ! Comment
  puis-je vous aider ? »), filtrée bande téléphone, la musique s'efface sous elle ;
- la tablette, la pose du rendez-vous (clic), l'iPhone (glissé, notification synthétique) ;
- le matin : les feux, la portière, le verrouillage (deux bips), le rideau, les réglettes ;
- la fin : la lumière monte, le point se pose.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils")
import son as VN  # noqa: E402  (vitrine-nuit/outils/son.py : synthèses et musique, lecture seule)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chemins as C  # noqa: E402  (métier : VNA_METIER)

labo, B, SR = VN.labo, VN.B, VN.SR
ECARTS = dict(VN.ECARTS, tonalite=-4.0, messagerie=-3.0, declic=-6.0, clic=-6.0, phare=-8.0, portiere=-4.0, verrou=-7.0)


def minutage():
    s = (C.FILM / "minutage.js").read_text()
    return json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])


def fiche():
    return json.loads(C.FICHE.read_text())


def bande_tel(sig, bas=320.0, haut=3400.0):
    """Bande téléphone : passe-haut puis passe-bas d'ordre 2 (son entendu dans un combiné)."""
    x = np.asarray(sig, float)
    hp = x - VN.passe_bas(x, bas)
    return VN.passe_bas(hp, haut)


def tonalite(d=1.0):
    """Tonalité de retour d'appel française : 440 Hz continu, attaque et extinction de 15 ms, bande téléphone."""
    n = int(d * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 440 * t) * np.minimum(1, t / 0.015) * np.minimum(1, (d - t) / 0.015)
    return bande_tel(s)


def bip_messagerie():
    """Bip de messagerie : 1 000 Hz, 0,35 s."""
    d = 0.35; n = int(d * SR); t = np.arange(n) / SR
    return bande_tel(np.sin(2 * np.pi * 1000 * t) * np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.02))


def declic():
    """Déclic de ligne (décroché, raccroché) : petit choc filtré."""
    n = int(0.05 * SR); t = np.arange(n) / SR
    r = np.random.default_rng(31).standard_normal(n) * np.exp(-t / 0.004)
    return bande_tel(r + 0.4 * np.sin(2 * np.pi * 900 * t) * np.exp(-t / 0.01))


def bips_verrou():
    """Verrouillage d'une voiture à distance : deux bips brefs (2,7 kHz), entendus dehors."""
    s = np.zeros(int(0.6 * SR))
    for d in (0.0, 0.32):
        n = int(0.07 * SR); t = np.arange(n) / SR
        b = np.sin(2 * np.pi * 2700 * t) * np.minimum(1, t / 0.004) * np.minimum(1, (0.07 - t) / 0.01)
        i = int(d * SR); s[i:i + n] += b
    return VN.passe_bas(s, 5000)


def voix(f, duree):
    """v10 : les répliques de la VRAIE démo garage (fiche.json voix_extraits), chacune posée à son départ (voix_departs,
    calculés par outils/minutage.py avec les sous-titres) : accueil (2 morceaux), client (2 morceaux), assistante,
    assistante. Fondus de 20 ms à chaque coupe, bande téléphone. Renvoie la piste entière (mono)."""
    src = labo.lire(f["voix"]).mean(axis=1)
    e = f.get("voix_extraits", [])
    groupes = f["voix_groupes"] if "voix_groupes" in f else [e[0:2], e[2:4], e[4:5], e[5:6]]
    out = np.zeros(int(duree * SR))
    for depart, morceaux in zip(f["voix_departs"], groupes):
        bouts = []
        xf = f.get("voix_fondu_croise")
        if xf:   # audit série (garage) : morceaux d'une même réplique raccordés en fondu croisé, sans trou ni silence
            kx, k = int(xf * SR), int(0.04 * SR); g = None
            for a, b in morceaux:
                m = src[int(a * SR):int(b * SR)].copy()
                if g is None:
                    ki = int(f.get("voix_fondu_entree", 0.04) * SR); m[:ki] *= np.linspace(0, 1, ki); g = m
                else:
                    m[:kx] *= np.linspace(0, 1, kx); g[-kx:] *= np.linspace(1, 0, kx); g[-kx:] += m[:kx]; g = np.concatenate([g, m[kx:]])
            g[-k:] *= np.linspace(1, 0, k)
        else:
            for j, (a, b) in enumerate(morceaux):
                m = src[int(a * SR):int(b * SR)].copy(); k = int(0.04 * SR)   # 40 ms partout (audit v1 des déclinaisons, puis garage v12)
                ki = int(f.get("voix_fondu_entree", 0.04) * SR) if j == 0 else k   # barbier : attaque de « seize » préservée (20 ms)
                m[:ki] *= np.linspace(0, 1, ki); m[-k:] *= np.linspace(1, 0, k)
                bouts += [m, np.zeros(int(0.02 * SR))]
            g = np.concatenate(bouts)
        i = int(depart * SR)
        out[i:i + len(g)] += g[:len(out) - i]
    return bande_tel(out, 280, 3600)


def musique(duree):
    """La piste « lit-1 » de la série, jouée sans saut, fondu final de 1 s."""
    x = labo.lire(VN.MUS); n = int(duree * SR)
    assert len(x) >= n, "piste trop courte"
    out = x[:n].copy(); fd = int(1.0 * SR)          # v10 : fondu final normal (1 s), comme la série
    out[-fd:] *= np.linspace(1, 0, fd)[:, None] ** 1.5
    out[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
    return out


def fabriquer():
    m, f = minutage(), fiche()
    duree = m["duree"]
    mus = musique(duree)
    v, r, c, s, T, R, F = m["voisine"], m["retour"], m["comptoir"], m["sortie"], m["tel"], m["resultat"], m["fin"]
    # la musique s'efface sous la voix (-10 dB, rampes de 0,25 s)
    t = np.arange(len(mus)) / SR
    # v12 : la musique remonte après la VRAIE fin de la dernière réplique (extraits de la fiche), jamais pendant
    g = f["voix_groupes"] if "voix_groupes" in f else [f["voix_extraits"][5:6]]
    fin_reelle = f["voix_departs"][-1] + sum(b - a for a, b in g[-1]) + 0.02 * (len(g[-1]) - 1)
    d0, d1 = r["decroche"] - 0.1, max(r["voix_fin"], fin_reelle) + 0.1
    creux = 1 - (1 - 10 ** (-10 / 20)) * np.clip((t - d0) / 0.25, 0, 1) * np.clip((d1 - t) / 0.25, 0, 1)
    mus = mus * creux[:, None]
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

    touche = VN.cache("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", 0.5)
    clic = VN.cache("soft satisfying UI button click, clean, short, modern app", 0.5)
    glisse = VN.cache("very soft short airy whoosh, subtle swipe, clean", 0.7)

    # P1 · le voisin : tonalité, messagerie, raccroché ; les panoramiques
    poser(glisse, v["pan"] - 0.05, "souffle", pan=0.25)
    poser(tonalite(0.85), v["tonalite"], "tonalite", plus=8.0)   # audit : la 1re tonalité se perdait dans le Rhodes
    poser(bip_messagerie(), v["bip"], "messagerie")
    poser(declic(), v["raccroche"], "declic", plus=-2)
    poser(VN.inter() * 0.4, v["vie"], "inter", pan=0.3, plus=-6)        # un tube du caisson du voisin clignote une fois
    # P2 · chez nous : l'iPhone de l'appel monte, tonalité, le décroché, la voix ; il redescend
    poser(glisse, r["pan"] - 0.05, "souffle", pan=-0.25)
    A = m["appel"]
    poser(glisse, A["tel"] - 0.05, "tel", plus=-2)
    poser(glisse, A["sortie"], "tel", plus=-4)
    poser(tonalite(1.5), r["tonalite"], "tonalite")                    # v10 : la tonalité dès l'image 0 (cadence française : 1,5 s)
    poser(declic(), r["decroche"] - 0.06, "declic", plus=-2)
    vx = voix(f, duree)
    pk = np.abs(vx).max() + 1e-9; vx = vx / pk
    rms_vx = 20 * np.log10(np.sqrt((vx[np.abs(vx) > 0.02] ** 2).mean()) + 1e-9)
    labo.placer(piste, vx, 0.0, gain_db=niveau(r["decroche"] + 1.0) + 15.0 - rms_vx)   # 15 dB au-dessus de la musique effacée
    journal.append((round(r["decroche"], 3), "voix"))
    poser(glisse, r["vitre"] + 0.3, "vitre", plus=-6)             # audit : discret, et après « Sarah »
    # P3 · la tablette, le rendez-vous se pose, la tablette redescend
    poser(glisse, c["entre"], "souffle", pan=0.2, plus=-3)
    poser(clic, c["pose"] + 0.02, "clic")
    poser(touche, c["pose"] + 0.12, "touche", plus=-4)
    poser(glisse, c["sortie"], "souffle", pan=-0.2, plus=-5)
    poser(glisse, s["vitre"], "vitre", plus=-2)
    # P5 · l'iPhone
    poser(glisse, T["tel"] - 0.05, "tel")
    poser(B.notification(), T["bulle"] + 0.03, "notif")
    poser(glisse, T["sortie"], "tel", plus=-3)
    if C.G:
        # P6 · le lendemain matin : les feux s'éteignent, la portière, le verrouillage, le rideau, les réglettes
        poser(VN.inter() * 0.6, R["phares"], "phare", pan=-0.3)
        poser(VN.portiere(), R["phares"] + 0.22, "portiere", pan=-0.25)
        poser(bips_verrou(), R["verrou"], "verrou", pan=-0.25)
        poser(VN.rideau(), R["rideau"], "rideau")
        poser(VN.rideau()[: int(0.5 * SR)] * 0.7, R["rideau"] + 0.45, "rideau", plus=-2)   # le rideau monte en 0,9 s : deux passes de lames
        for k in range(3):
            poser(VN.inter(), R["reglettes"] + 0.1 * k, "inter", pan=0.2 * (k - 1), plus=-2)
        poser(VN.inter(), R["lampe2"], "inter", pan=0.0, plus=-2)
    else:
        # déclinaisons (audit v1) : la porte ne bouge plus, donc ni clochette ni loquet ; le lendemain n'a que la rue
        pass
    # P7 · la fin
    lueur = labo.lire(VN.BANQUE_TSE / "lueur-montee.wav")
    poser(lueur, F["pousse"] + 0.25, "lueur")
    poser(B.scintillement(), F["ivoire"] - 0.02, "logo")

    # rumeur de rue : dehors seulement (dedans de la traversée de la porte jusqu'à la sortie)
    n = len(mus)
    rr = labo.bruit_rose(n, graine=4)
    rr = VN.passe_bas(rr[::4], 90); rr = np.repeat(rr, 4)[:n]
    dehors = np.ones(n)
    for a, b in ((r["vitre"], s["recul"] + 0.35), (F["pousse_fin"] - 0.4, duree + 1)):
        dehors *= 1 - np.clip((t - a) / 0.4, 0, 1) * np.clip((b - t) / 0.4, 0, 1)
    rr = rr / (np.abs(rr).max() + 1e-9) * dehors
    amb = np.stack([rr, np.roll(rr, int(0.013 * SR))], 1)
    rue = amb * 10 ** ((niveau(1.0) - 16 - 20 * np.log10(np.sqrt((amb[:SR * 2] ** 2).mean()) + 1e-9)) / 20)

    d = C.SON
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
    mix = C.SON / "mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", muet, "-i", str(mix), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sortie], check=True)
    print("livré :", sortie)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--livrer":
        livrer(sys.argv[2], sys.argv[3])
    else:
        print(fabriquer())
