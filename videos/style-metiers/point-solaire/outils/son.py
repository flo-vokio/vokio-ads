#!/usr/bin/env python3
"""Bande son de l'ébauche « Le point solaire » (onglerie) : AUCUN appel payant.

    python3 outils/son.py films/<métier>                         → films/<métier>/son/{musique,bruitages,mix}.wav + mesures
    python3 outils/son.py films/<métier> --livrer muet.mp4 sortie.mp4
(films/<métier>/son/journal.json est écrit par outils/construire.py : mêmes instants que l'image.)

Musique : reputation/ticket/son/lit-1.wav (Rhodes, contrebasse, balais, 96 BPM, fa majeur), déjà payée, d'un seul
tenant depuis 1,13 s (intro sans batterie) : le GRAND ACCORD de la piste (attaque mesurée à 24,735 s) tombe sur
l'arrivée du point sur le compteur (13 → 14), puis l'accord se déroule jusqu'à la fin. Abaissée de 6 dB sous la
signature, fondu final.
Bruitages : synthèse numpy pour le point (impact feutré dont la hauteur et le niveau suivent l'appui et la vitesse
d'arrivée), la clochette de porte, le battant qui se referme, les tics de l'horloge et du compteur ; outils Réputation
(notification, montée des étoiles, tic) ; cache labo déjà payé (touches, clic, souffle, plume, éclosion).
Fin : signature Vokio v2 (la · sol · ré, /root/vokio-uploads/videos/showcase/point-solaire-signature-v2.wav), le ré
(0,655 s après le début du fichier) sur le contact du point avec le ı.
Sonie : gain vers -14 LUFS puis limiteur doux (crête vraie visée ≤ -1 dBTP).
"""
import glob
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
SIGNATURE = Path("/root/vokio-uploads/videos/showcase/point-solaire-signature-v2.wav")
RE_SIGNATURE = 0.655           # attaque du ré dans le fichier (mesurée)
ACCORD = 24.735                # attaque du grand accord de lit-1 (mesurée)
BPM, PHASE = 96, 0.011


def cache_sfx(texte, duree, influence=0.6):
    """Bruitage du cache labo SEULEMENT (jamais d'appel à l'API)."""
    corps = {"text": texte, "prompt_influence": influence, "duration_seconds": float(duree)}
    wav = labo._cache("sfx", corps).with_suffix(".wav")
    assert wav.exists(), f"absent du cache (refusé, il faudrait le payer) : {texte}"
    return B.el(texte, duree)


def fichier_cache(motif):
    f = sorted(glob.glob(str(CACHE / motif)))
    assert f, motif
    return labo.lire(f[0])


def coupe(sig, d, fondu=0.03):
    s = sig[:int(d * SR)].copy()
    n = int(fondu * SR)
    s[-n:] *= np.linspace(1, 0, n)[:, None]
    s[:int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))[:, None]
    return s


# ── synthèses ──
def pok(f0, graine=0):
    """Impact feutré d'un petit objet : sinus à hauteur qui retombe, transitoire de bruit, corps à l'octave basse."""
    d = 0.16
    t = np.arange(int(d * SR)) / SR
    f = f0 * (1 + 0.32 * np.exp(-t * 55))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 34)
    s += 0.35 * np.sin(ph / 2) * np.exp(-t * 26)
    r = np.random.default_rng(graine).standard_normal(len(t))
    r = np.convolve(r, np.ones(6) / 6, "same")
    s += 0.5 * r * np.exp(-t * 260)
    s[:48] *= np.linspace(0, 1, 48)
    return s / np.abs(s).max()


def clochette(graine=3):
    """Clochette de porte en laiton qui se balance : le battant frappe 5 fois, de moins en moins fort."""
    d = 1.6
    out = np.zeros(int(d * SR))
    for k, (dt, a) in enumerate([(0, 1.0), (0.105, 0.62), (0.215, 0.44), (0.34, 0.27), (0.47, 0.14)]):
        f = 2480 * (1 + 0.004 * ((k * 5) % 3 - 1))
        c = labo.cloche(f, d - dt, brillance=0.7, decroissance=5.5) + 0.35 * labo.cloche(f * 2.71, d - dt, brillance=0.4, decroissance=9)
        i = int(dt * SR)
        out[i:] += a * c[:len(out) - i]
    return out / np.abs(out).max()


def roulettes():
    """Les roulettes du tabouret qui recule : grondement bas et court, avec un petit cliquetis."""
    d = 0.5
    t = np.arange(int(d * SR)) / SR
    r = np.random.default_rng(11).standard_normal(len(t))
    r = np.convolve(r, np.ones(40) / 40, "same")
    env = np.clip(t / 0.05, 0, 1) * np.exp(-np.clip(t - 0.25, 0, None) * 14)
    s = r * env * (1 + 0.4 * np.sin(2 * np.pi * 23 * t))
    return s / np.abs(s).max()


def roulement(d):
    """Le point qui roule au sol : frottement très bas, qui faiblit avec la vitesse."""
    t = np.arange(int(max(0.2, d) * SR)) / SR
    r = np.random.default_rng(13).standard_normal(len(t))
    r = np.convolve(r, np.ones(60) / 60, "same")
    s = r * (1 - t / t[-1]) ** 1.5
    s[:480] *= np.linspace(0, 1, 480)
    return s / np.abs(s).max()


def souffle():
    """On souffle la bougie : une bouffée d'air courte, bande 600-3 000 Hz, attaque douce."""
    d = 0.4
    t = np.arange(int(d * SR)) / SR
    r = np.random.default_rng(21).standard_normal(len(t))
    r = np.convolve(r, np.ones(6) / 6, "same") - np.convolve(r, np.ones(40) / 40, "same")
    env = np.clip(t / 0.06, 0, 1) * np.exp(-np.clip(t - 0.08, 0, None) * 9)
    s = r * env
    return s / np.abs(s).max()


def tondeuse(d):
    """Tondeuse de barbier : ronronnement à 118 Hz (harmoniques impaires), léger bruit, arrêt net mais amorti."""
    t = np.arange(int(d * SR)) / SR
    s = sum((1 / k) * np.sin(2 * np.pi * 118 * k * t) for k in (1, 3, 5, 7, 9))
    s += 0.15 * np.random.default_rng(23).standard_normal(len(t))
    env = np.clip(t / 0.12, 0, 1) * np.clip((d - t) / 0.09, 0, 1)
    s *= env
    return s / np.abs(s).max()


def cles():
    """On prend le trousseau : quatre petits tintements métalliques."""
    out = np.zeros(int(0.6 * SR))
    for k, (dt, f, a) in enumerate([(0, 3900, 1.0), (0.05, 5200, 0.7), (0.11, 4400, 0.55), (0.19, 6100, 0.35)]):
        c = labo.cloche(f, 0.4, brillance=0.5, decroissance=16)
        i = int(dt * SR)
        out[i:i + len(c)] += a * c[:len(out) - i]
    return out / np.abs(out).max()


def moteur():
    """Dehors, une voiture démarre et s'éloigne : démarreur, ralenti grave qui monte, puis s'efface."""
    d = 2.6
    t = np.arange(int(d * SR)) / SR
    dem = np.sin(2 * np.pi * 9 * t) * (t < 0.45)                      # démarreur
    f = 32 + 18 * np.clip((t - 0.5) / 1.4, 0, 1)                         # régime qui monte
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph) + 0.2 * np.sin(4 * ph)) * (t >= 0.42)
    r = np.random.default_rng(29).standard_normal(len(t))
    r = np.convolve(r, np.ones(60) / 60, "same")
    s = s + 0.8 * r * (t < 0.45) * (0.5 + 0.5 * np.abs(dem))
    env = np.clip(t / 0.05, 0, 1) * np.exp(-np.clip(t - 0.9, 0, None) * 1.6)
    s *= env
    return s / np.abs(s).max()


def clac():
    """Le battant vitré qui revient contre l'huisserie (groom) : choc sourd, court."""
    d = 0.35
    t = np.arange(int(d * SR)) / SR
    s = np.sin(2 * np.pi * 92 * t) * np.exp(-t * 22) + 0.5 * np.sin(2 * np.pi * 180 * t) * np.exp(-t * 40)
    r = np.random.default_rng(7).standard_normal(len(t))
    r = np.convolve(r, np.ones(14) / 14, "same")
    s += 1.4 * r * np.exp(-t * 70)
    return s / np.abs(s).max()


def fabriquer(film):
    j = json.loads((film / "son" / "journal.json").read_text())
    me_ = j["fiche"]
    T, EV = j["T"], j["EV"]
    duree = T["duree"]
    # ── musique : lit-1 d'un seul tenant (après audit, film de 29,6 s : plus besoin de saut), prise de façon que son
    #    GRAND ACCORD tombe sur l'arrivée du point sur le compteur (13 → 14) ──
    x = labo.lire(MUSIQUE)
    pose_cpt = EV["cpt_pose"]
    a0 = ACCORD - pose_cpt
    assert a0 >= 0, a0
    J = None
    n = int(duree * SR)
    iA = int(a0 * SR)
    mus = x[iA:iA + n].copy()
    assert len(mus) == n, "la piste est trop courte"
    mus[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
    tt = np.arange(n) / SR
    ts = EV["fin_contact"] - RE_SIGNATURE
    duck = 1 - 0.5 * np.clip((tt - ts + 0.1) / 0.4, 0, 1)                      # -6 dB sous la signature
    fin = np.clip((duree - tt) / 0.3, 0, 1)                                     # fondu final court : du son jusqu'à la dernière image
    mus *= (duck * fin)[:, None]
    mono = mus.mean(axis=1)
    piste = np.zeros_like(mus)
    journal = []

    def niveau(t, plancher=-30.0):
        i, d = int(t * SR), int(0.2 * SR)
        z = mono[max(0, i - d):i + d]
        return max(plancher, 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))

    def poser(sig, t, genre, ecart, pan=0.0):
        labo.placer(piste, B.normal(sig), t, gain_db=niveau(t) + ecart, pan=pan)
        journal.append((round(t, 3), genre))

    # ── le point : un impact par appui ──
    HAUT = {"pose": 760, "rebond": 900, "lourd": 330, "bond": 1010, "prepare": 980, "vie": 1080, "i": None}
    for k, i in enumerate(j["impacts"]):
        if i["nom"] in ("i", "entre", "touche"):
            continue          # ı : le ré de la signature ; bulle : la notification ; lien et étoile : le toucher d'écran
        f0 = HAUT.get(i["nom"], 760) * (1 + 0.025 * ((k * 7) % 5 - 2))
        ec = 3.0 + 20 * np.log10(0.25 + i["f"] * 3.2)
        if i["nom"] == "lourd":
            ec += 3.0
        if i["nom"] == "bond":
            ec -= 10.0
        if i["nom"] == "prepare":
            ec -= 5.0
        if i["nom"] == "vie":
            ec -= 4.0
        poser(pok(f0, k), i["t"], "point-" + i["nom"], ec, pan=0.0)
    # ── le trait qui se dessine : la plume, très bas ──
    plume = fichier_cache("sfx-prise1-e01d4a0*.wav")
    for t, d in ((T["vois"]["fiche"], 0.8), (T["salon"]["dessin"], 1.1), (T["deux"]["horloge"], 0.7), (T["cpt"]["fiche"], 0.6)):
        poser(coupe(plume, d, 0.15), t, "plume", -7.0)
    # ── la fiche : les lignes s'échangent ──
    glisse = cache_sfx("very soft short airy whoosh, subtle swipe, clean", 0.7)
    poser(glisse, T["vois"]["echange"] - 0.05, "echange", -3.0)
    # ── la porte : clochette à l'ouverture (hors champ) et à la fermeture, battant ──
    # le départ de la cliente, propre au métier
    dep, sons = T["salon"]["depart"], me_["sons"]
    if "roulettes" in sons:
        poser(roulettes(), dep, "tabouret", -6.0, pan=-0.5)
    if "souffle" in sons:
        poser(souffle(), dep - 0.04, "bougie-soufflee", -4.0, pan=0.15)
    if "sechoir" in sons:                       # le sèche-cheveux souffle pendant le salon, puis se tait
        sech = fichier_cache("sfx-ea93e1c3279510.wav")[int(1.6 * SR):]
        d0 = T["salon"]["dessin"]; dd = dep - d0 + 0.05
        z = sech[:int(dd * SR)].copy(); z[:int(0.15 * SR)] *= np.linspace(0, 1, int(0.15 * SR))[:, None]
        z[-int(0.22 * SR):] *= np.linspace(1, 0, int(0.22 * SR))[:, None] ** 2
        poser(z, d0, "sechoir", -12.0, pan=0.2)
    if "tondeuse" in sons:                      # la tondeuse ronronne, puis s'arrête
        d0 = T["salon"]["dessin"]
        poser(tondeuse(dep - d0 + 0.05), d0, "tondeuse", -13.0, pan=0.2)
    if "pivot" in sons:
        poser(glisse[:int(0.5 * SR)], dep, "fauteuil-pivote", -10.0, pan=-0.4)
    if "cles" in sons:
        poser(cles(), dep, "cles", -5.0, pan=0.1)
    if me_["cloche"]:
        poser(clochette(), T["salon"]["ouvre"] + 0.02, "clochette", -1.0, pan=0.25)
        poser(clochette() * 0.8, T["salon"]["ferme1"], "clochette", -4.0, pan=0.1)
    if "moteur" in sons:                        # dehors, la voiture démarre et s'éloigne
        poser(moteur(), T["salon"]["ouvre"], "moteur", -6.0, pan=0.5)   # pendant que le point court vers la porte
    poser(clac(), T["salon"]["ferme1"], "battant", -4.0, pan=0.1)
    # ── la saisie ──
    touche = cache_sfx("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", 0.5)
    clic = cache_sfx("soft satisfying UI button click, clean, short, modern app", 0.5)
    g = T["geste"]
    numero = "06 39 98 41 78"                       # l'app met les espaces seule : une touche par CHIFFRE (10)
    for k, c in enumerate(numero):
        if c != " ":
            poser(touche * (0.85 + 0.15 * ((k * 7) % 3) / 2), g["numero"] + g["pas"] * k, "touche", -7.0, pan=0.12 if k % 2 else -0.12)
    for k in range(g["n_prenom"]):
        poser(touche, g["prenom"] + g["pas_prenom"] * k, "touche", -7.0, pan=0.12 if k % 2 else -0.12)
    poser(clic, g["presse"], "clic", 2.0)
    # ── l'horloge : un tic par graduation passée ──
    for t in j["tics"]:
        poser(B.tic(), t, "tic-horloge", -2.0)
    # ── l'iPhone ──
    tl = T["tel"]
    poser(glisse, tl["monte"] - 0.05, "tel", -3.0)
    # le point qui roule au sol vers la porte : frottement très bas
    poser(roulement(EV["seuil"] - EV["roule_sol"]), EV["roule_sol"], "roulement", -14.0, pan=0.1)
    poser(B.notification(), EV["bulle"] + 0.03, "notification", 2.0)
    poser(touche, tl["toucher"], "toucher", -1.0)
    # UN appui sur la 5e étoile : le toucher, puis une seule note claire pendant que les cinq se remplissent
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    poser(touche, tl["etoile"], "appui-etoile", 0.0)
    poser(B.note_etoile(698.5), tl["etoile"] + 0.04, "etoiles", -3.0)
    poser(glisse, tl["sortie"], "tel-sortie", -15.0)
    # ── le compteur : un tic par avis ──
    r0, r1 = T["cpt"]["roule0"], T["cpt"]["roule1"]
    A0, A1 = me_["avis"], me_["avis_fin"]
    lisse = lambda u: 0 if u <= 0 else 1 if u >= 1 else u * u * (3 - 2 * u)
    prec, tics = A0, []
    for tt_ in np.arange(pose_cpt - 0.01, r1 + 0.05, 0.001):
        nb = A0 + 1 if tt_ >= pose_cpt else A0
        u = (tt_ - r0 - 0.1) / (r1 - r0 - 0.1)
        if u > 0:
            nb = A0 + 1 + round((A1 - A0 - 1) * lisse(min(1, u)))
        if nb > prec:
            tics.append(round(float(tt_), 3)); prec = nb
    for k, t in enumerate(tics):
        poser(B.tic() * (1.0 if k == 0 else 0.7), t, "tic-compteur", -9.0 if k else -4.0)
    # ── la signature : le ré sur le contact du point avec le ı ──
    sig = labo.lire(SIGNATURE)
    sig = sig[:int((duree - ts) * SR)].copy()
    q = int(0.5 * SR)
    sig[-q:] *= np.linspace(1, 0, q)[:, None] ** 1.5
    i0 = int((ts + RE_SIGNATURE) * SR)
    ref = rms(mono[int((ts - 1.0) * SR):int(ts * SR)])
    labo.placer(piste, sig, ts, gain_db=ref + 2.0 - rms(sig[:int(1.5 * SR)].mean(axis=1)))
    journal.append((round(ts, 3), "signature (la)")); journal.append((round(ts + RE_SIGNATURE, 3), "signature (ré)"))

    d = film / "son"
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
    (d / "journal-sons.json").write_text(json.dumps({"saut_musique_film": None, "prise_musique": round(a0, 3),
                                                     "sons": sorted(journal)}, ensure_ascii=False, indent=0))
    return sortie, labo.mesurer(sortie), round(a0, 3)


def livrer(film, muet, sortie):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(muet), "-i", str(film / "son" / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(sortie)], check=True)
    return sortie


if __name__ == "__main__":
    film = Path(sys.argv[1]).resolve()
    if "--livrer" in sys.argv:
        i = sys.argv.index("--livrer")
        print(livrer(film, sys.argv[i + 1], sys.argv[i + 2]))
    else:
        print(*fabriquer(film))
