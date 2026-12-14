#!/usr/bin/env python3
"""Bande son de « Vitrine de nuit » (12/12/2026) : AUCUN appel payant.

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/son.py <metier>                → films/<metier>/son/mix.wav
    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/son.py <metier> --livrer muet.mp4 sortie.mp4
(série par métier, 12/12 soir : instants lus dans films/<metier>/minutage.js, événements propres au métier synthétisés)

Musique : « lit-1 » déjà produite pour « Le ticket » (Rhodes, contrebasse, balais, 96 BPM, fa majeur) : l'ambiance d'un
soir de semaine. Les 6,25 premières secondes sont sans batterie (la rue), les balais entrent à 6,25 s (l'intérieur).
v2 (30 s) : piste jouée sans saut (voir musique()).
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
BPM = 96
BANQUE_TSE = Path("/opt/studio-video/projets/tout-s-explique/son")
# écart (dB) entre la crête du bruitage et le niveau efficace de la musique autour de l'instant
ECARTS = dict(B.ECARTS, souffle=-6.0, bip=-4.0, clochette=-1.0, loquet=-4.0, inter=-5.0, compte=-9.0, vitre=-8.0, lueur=-3.0, tel=-6.0,
              metier=-3.0, vie=-6.0, moteur=-2.0, rideau=-4.0)
METIER = None


def fiche():
    return json.loads((ICI / "metiers" / f"{METIER}.json").read_text())


def minutage():
    s = (ICI / "films" / METIER / "minutage.js").read_text()
    return json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])


def musique(duree):
    """v2 (30 s) : la piste jouée d'un bout à l'autre, sans saut. Sa structure tombe sur le film : Rhodes seul dans la
    rue (0-6,25 s), balais à l'intérieur, montée pendant l'iPhone, chute à 25,0 s quand le compteur atteint 41, accord
    final sous la carte de fin. Fondu final de 1 s, fondu d'entrée de 10 ms."""
    x = labo.lire(MUS)
    n = int(duree * SR)
    assert len(x) >= n, "piste trop courte"
    out = x[:n].copy()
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


def env_ar(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-3)) * np.minimum(1, (n / SR - t) / max(r, 1e-3))


def bol():
    """Bol chantant (institut) : partiels inharmoniques qui battent lentement, longue extinction."""
    n = int(3.2 * SR); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * t) * (1 + 0.25 * np.sin(2 * np.pi * b * t)) * np.exp(-t / d)
            for f, a, b, d in ((392.0, 1.0, 0.9, 1.6), (1062.0, 0.5, 1.7, 1.1), (2010.0, 0.22, 2.3, 0.7)))
    s *= np.minimum(1, t / 0.006)
    return labo.reverbe(np.stack([s, s], 1), secondes=1.8, mix=0.3)


def moteur_continu(duree, f0, harm, arret):
    """Moteur électrique (séchoir, tondeuse) qui tourne puis s'arrête : à `arret` s, la vitesse chute en 0,5 s."""
    n = int(duree * SR); t = np.arange(n) / SR
    v = np.where(t < arret, 1.0, np.exp(-(t - arret) / 0.18))
    ph = 2 * np.pi * np.cumsum(f0 * (0.4 + 0.6 * v)) / SR
    s = sum(a * np.sin(k * ph) for k, a in harm)
    bruit = np.random.default_rng(9).standard_normal(n)
    return (s + 0.35 * passe_bas(bruit[::4], 400).repeat(4)[:n]) * v * np.minimum(1, t / 0.05)


def cle_chocs():
    """Clé à chocs pneumatique (garage) : deux rafales courtes."""
    n = int(1.1 * SR); t = np.arange(n) / SR
    s = np.zeros(n); rng = np.random.default_rng(4)
    for d0, d1 in ((0.0, 0.32), (0.55, 0.95)):
        m = (t >= d0) & (t < d1)
        s[m] = rng.standard_normal(m.sum()) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t[m])))
    return passe_bas(s, 2500)


def hydraulique():
    """Pont élévateur qui redescend : sifflement de valve, 1,2 s."""
    n = int(1.3 * SR); t = np.arange(n) / SR
    b = np.random.default_rng(6).standard_normal(n) * env_ar(n, 0.08, 0.25)
    return passe_bas(b[::2], 1500).repeat(2)[:n] * 0.8 + 0.2 * np.sin(2 * np.pi * 140 * t) * env_ar(n, 0.1, 0.3)


def grincement():
    """Fauteuil à pompe qui pivote : léger frottement montant."""
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = 380 + 120 * t
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ar(n, 0.15, 0.3) * (0.6 + 0.4 * np.random.default_rng(2).random(n))


def souffle_bougie():
    n = int(0.35 * SR)
    b = np.random.default_rng(12).standard_normal(n) * env_ar(n, 0.04, 0.2)
    return passe_bas(b, 900)


def moteur_voiture():
    """Une voiture démarre devant le garage et s'éloigne (4 s) : démarreur, ralenti, accélération, lointain."""
    n = int(4.2 * SR); t = np.arange(n) / SR
    rpm = np.where(t < 0.5, 18 + 10 * t, np.where(t < 1.6, 26 + 4 * np.sin(t * 3), 26 + 30 * np.clip((t - 1.6) / 1.2, 0, 1)))
    ph = 2 * np.pi * np.cumsum(rpm) / SR
    s = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph) + 0.2 * np.sin(4.5 * ph)
    dem = (t < 0.5) * np.sign(np.sin(2 * np.pi * 14 * t)) * 0.4
    loin = np.clip(1 - (t - 2.0) / 2.2, 0.0, 1.0) ** 1.6
    s = (s + dem) * np.where(t < 2.0, 1.0, loin) * np.minimum(1, t / 0.05)
    return passe_bas(s, 900)


# ---- BRIEF-METIERS-2 (14/12) : sons des cinq nouveaux métiers (synthèse, à graine fixe, aucun appel payant) ----
def couverts():
    """Couverts reposés dans une assiette : trois tintements métalliques brefs, inharmoniques."""
    s = np.zeros(int(0.7 * SR)); rng = np.random.default_rng(21)
    for k, d in enumerate((0.0, 0.11, 0.27)):
        n = int(0.25 * SR); t = np.arange(n) / SR
        c = sum(a * np.sin(2 * np.pi * f * (1 + 0.03 * k) * t) for f, a in ((3150, 1.0), (4870, 0.6), (6900, 0.3))) * np.exp(-t / 0.045)
        c += 0.3 * rng.standard_normal(n) * np.exp(-t / 0.004)
        i = int(d * SR); s[i:i + n] += (0.9 - 0.2 * k) * c[:len(s) - i]
    return s


def clignotant(n=4, periode=0.42):
    """Relais de clignotant : tic (allumage) et tac plus sourd (extinction), n cycles."""
    s = np.zeros(int((n * periode + 0.2) * SR)); m = int(0.03 * SR); t = np.arange(m) / SR
    r = np.random.default_rng(22).standard_normal(m)
    tic = np.convolve(r * np.exp(-t / 0.002), np.ones(3) / 3, "same") + 0.4 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t / 0.004)
    tac = passe_bas(r * np.exp(-t / 0.003), 1500) * 0.7
    for k in range(n):
        i = int(k * periode * SR); s[i:i + m] += tic; j = int((k * periode + periode / 2) * SR); s[j:j + m] += tac
    return s


def portiere():
    """Portière de voiture qui se ferme : choc grave + cliquetis de la serrure."""
    n = int(0.35 * SR); t = np.arange(n) / SR
    choc = (np.sin(2 * np.pi * 62 * t) + 0.5 * np.sin(2 * np.pi * 124 * t)) * np.exp(-t / 0.06)
    cl = np.random.default_rng(23).standard_normal(n) * np.exp(-np.maximum(t - 0.02, 0) / 0.004) * (t > 0.02) * 0.4
    return passe_bas(choc + cl, 3000)


def haltere():
    """Haltère reposé sur son rack : choc sourd puis tintement de fonte."""
    n = int(0.6 * SR); t = np.arange(n) / SR
    choc = np.sin(2 * np.pi * 80 * t) * np.exp(-t / 0.05)
    fonte = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((610, 0.5), (1430, 0.35), (2270, 0.2))) * np.exp(-t / 0.16)
    return choc + 0.6 * fonte


def medaille():
    """Médaille de collier qui tinte contre l'anneau (deux petits chocs aigus)."""
    s = np.zeros(int(0.4 * SR))
    for d, g in ((0.0, 1.0), (0.09, 0.55)):
        n = int(0.2 * SR); t = np.arange(n) / SR
        c = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((5200, 1.0), (7600, 0.5))) * np.exp(-t / 0.03)
        i = int(d * SR); s[i:i + n] += g * c
    return s


def etui():
    """Étui à lunettes qui se referme : claquement du ressort, amorti par le feutre."""
    n = int(0.12 * SR); t = np.arange(n) / SR
    r = np.random.default_rng(24).standard_normal(n)
    return passe_bas(r * np.exp(-t / 0.006), 2200) + 0.5 * np.sin(2 * np.pi * 220 * t) * np.exp(-t / 0.02)


def rideau():
    """Rideau métallique qui descend (garage) : cliquetis des lames, 0,7 s."""
    n = int(0.8 * SR); t = np.arange(n) / SR
    s = np.zeros(n); rng = np.random.default_rng(8)
    for k in range(18):
        i = int((0.03 + k * 0.038) * SR); m = min(n - i, int(0.02 * SR))
        s[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (0.004 * SR))
    return s + 0.25 * passe_bas(rng.standard_normal(n), 300) * env_ar(n, 0.05, 0.2)


def instants_compteur(R):
    """Instants où le compteur change de valeur (même courbe que la composition : moitié linéaire, moitié sinus)."""
    d0, d1, a, b = R["compte"], R["compte_fin"], R["de"], R["a"]
    ts = np.linspace(d0, d1, 4000)
    p = (ts - d0) / (d1 - d0)
    w = R.get("w", 0.5)
    e = w * p + (1 - w) * (1 - np.cos(np.pi * p)) / 2
    n = np.round(a + (b - a) * e)
    return [float(ts[i]) for i in range(1, len(ts)) if n[i] != n[i - 1]]


# instants des nouveaux métiers (retour.evt = e, interieur.vie = vi ; s = minutage de la sortie) ; à régler sur les dessins
EVT_NOUVEAUX = {
    # le néon « OUVERT » grésille et s'éteint (5,92-6,07) ; couverts rangés juste avant, au loin
    "restaurant": lambda poser, e, m: (poser(couverts(), e - 0.3, "metier", plus=-4), poser(inter() * 0.5, e, "inter", plus=-6),
                                       poser(inter(), e + 0.12, "inter", plus=-2)),
    # portière, puis les feux et le clignotant de la voiture-école garée devant (1,6 Hz), étouffé une fois dedans
    "auto-ecole": lambda poser, e, m: (poser(portiere(), e - 0.37, "loquet", pan=0.4), poser(clignotant(3, 0.625), e, "metier", pan=0.4, plus=-4)),
    # la console du tapis du milieu passe en veille : double bip
    "salle-de-sport": lambda poser, e, m: (poser(bip(), e, "bip", plus=-3), poser(bip(), e + 0.14, "bip", plus=-3)),
    # la lampe au-dessus de la table s'éteint ; le séchoir tourne, étouffé derrière la vitre, jusqu'à interieur.vie
    "toiletteur": lambda poser, e, m: (poser(inter(), e, "inter", plus=-2),
                                       poser(passe_bas(moteur_continu(m["interieur"]["vie"] - m["retour"]["pousse"] + 0.9, 210,
                                             ((1, 0.35), (2, 0.25), (4, 0.12)), m["interieur"]["vie"] - m["retour"]["pousse"]), 2800),
                                             m["retour"]["pousse"], "vie", plus=-8)),
    # la colonne lumineuse de la vitrine s'éteint (relais)
    "opticien": lambda poser, e, m: poser(inter(), e, "inter", plus=-2),
}
VIE_NOUVEAUX = {
    "restaurant": lambda poser, vi, m: [poser(inter(), vi + 0.45 * k, "inter", pan=0.2 * (k - 1), plus=-2) for k in range(3)],
    "auto-ecole": lambda poser, vi, m: (poser(inter(), vi, "inter", plus=-1), poser(bip(), vi + 0.02, "bip", plus=-8)),
    "salle-de-sport": lambda poser, vi, m: [poser(inter(), vi + 0.32 * k, "inter", pan=0.2 * (k - 1), plus=-1) for k in range(3)],
    "toiletteur": lambda poser, vi, m: poser(medaille(), m["sortie"]["porte"] + 0.1, "vie", pan=0.3, plus=-4),
    "opticien": lambda poser, vi, m: ([poser(inter(), vi + 0.35 * k, "inter", pan=0.2 * (k - 1), plus=-1) for k in range(3)],
                                      poser(etui(), m["comptoir"]["legende"], "metier", plus=-3)),
}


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

    f = fiche()
    MET = f["metier"]
    # la rue : panoramiques
    poser(glisse, v["pan"] - 0.05, "souffle", pan=0.25)
    poser(glisse, r["pan"] - 0.05, "souffle", pan=-0.25)
    # la vitrine du voisin vit : un tube du caisson clignote une fois
    poser(inter() * 0.4, v["vie"], "inter", pan=0.3, plus=-6)
    # l'événement du métier, devant la vitrine (retour.evt)
    e = r["evt"]
    if MET == "onglerie":
        for k in range(3):
            poser(bip(), e + 0.15 * k, "bip", pan=-0.1)                 # le minuteur de la lampe LED (elle s'éteint dedans)
    elif MET == "institut":
        poser(bol(), e, "metier", pan=-0.1)                              # le bol chantant marque la fin du soin
    elif MET == "coiffure":
        poser(passe_bas(moteur_continu(e + 0.8, 160, ((1, 0.3), (2, 0.2), (5, 0.15)), e), 2500), 0.0, "metier", plus=-8)   # le séchoir se tait
    elif MET == "barbier":
        poser(moteur_continu(e + 0.8, 118, ((1, 0.6), (2, 0.4), (3, 0.3), (4, 0.15)), e), 0.0, "metier", plus=-8)       # la tondeuse s'arrête
    elif MET == "garage":
        poser(cle_chocs(), e - 0.3, "metier", plus=-4)                   # clé à chocs dans l'atelier
    elif MET in EVT_NOUVEAUX:
        EVT_NOUVEAUX[MET](poser, e, m)
    poser(glisse, r["vitre"], "vitre")
    poser(glisse, s["vitre"], "vitre", plus=-2)                        # la traversée de sortie a aussi son souffle
    # le détail de sortie, à l'intérieur (interieur.vie)
    vi = m["interieur"]["vie"]
    {"onglerie": lambda: poser(inter(), vi, "inter", plus=-1),           # la lampe LED s'éteint (la cliente a retiré ses mains)
     "institut": lambda: poser(souffle_bougie(), vi, "vie", plus=2),     # la bougie est soufflée
     "coiffure": lambda: (poser(inter(), vi, "inter", pan=-0.2, plus=-1), poser(inter(), vi + 0.4, "inter", pan=0.2, plus=-1),
                          poser(grincement(), vi + 0.1, "vie", plus=-2)),   # les deux réglettes du miroir s'éteignent, le fauteuil grince
     "barbier": lambda: poser(glisse[: int(0.45 * SR)], vi, "vie", plus=2),   # la serviette glisse du dossier
     "garage": lambda: poser(hydraulique(), vi, "vie", plus=2)}.get(MET, lambda: VIE_NOUVEAUX[MET](poser, vi, m))()    # le pont redescend
    # le comptoir : la vraie saisie (touches), le bouton
    poser(glisse, c["entre"], "souffle", pan=0.2, plus=-3)        # la tablette entre
    for n in range(14):
        poser(touche * (0.85 + 0.15 * ((n * 7) % 3) / 2), c["numero"] + c["pas"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    for n in range(c["n_prenom"]):
        poser(touche, c["prenom"] + c["pas_prenom"] * n, "touche", pan=0.12 if n % 2 else -0.12)
    poser(clic, c["presse"], "clic")
    # la sortie : la clochette (elle sonne quand la porte bouge), le pêne, la boutique ferme
    if MET != "garage":
        poser(clochette(), s["clochette"], "clochette", pan=0.35)
        poser(clochette()[: int(0.6 * SR)] * 0.5, s["loquet"] + 0.01, "clochette", pan=0.35, plus=-7)
    poser(loquet(), s["loquet"], "loquet", pan=0.35)
    if MET == "garage":
        poser(moteur_voiture(), s["recul"] + 0.25, "moteur", pan=0.3)   # la voiture du client démarre et s'éloigne
        poser(rideau(), s["rideau"], "rideau")                           # le rideau métallique descend (visible, avant l'iPhone)
    poser(inter(), s["plafonnier"], "inter", pan=-0.15)
    poser(inter(), s["enseigne"], "inter", pan=0.15)
    # l'iPhone
    poser(glisse, T["tel"] - 0.05, "tel")
    poser(B.notification(), T["bulle"] + 0.03, "notif")
    poser(touche, T["toucher"], "toucher")
    poser(touche, T["etoile5"], "toucher")                             # un seul appui, sur la 5e étoile
    mt = B.normal(B.montee())
    t0 = T["etoile5"] - 0.02
    i, j = int(t0 * SR), int((t0 + 1.6) * SR)
    rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    labo.placer(piste, mt, t0, gain_db=rms(mono[i:j]) - 6.0 - rms(mt[:int(1.6 * SR)].mean(axis=1)))
    journal.append((round(t0, 3), "montee"))
    poser(touche, T["publier"], "toucher")                             # appui sur « Publier »
    poser(glisse, T["sortie"], "tel", plus=-3)
    # le résultat : un tic par avis (28), le deuxième poste s'allume
    for k, tc in enumerate(instants_compteur(R)):
        poser(B.tic(), tc, "compte", pan=0.08 if k % 2 else -0.08)
    poser(inter(), R["lampe2"], "inter", pan=0.1)
    if MET == "salle-de-sport":
        poser(inter(), R["allume"] + 0.45, "inter", pan=-0.1)          # la suspension de l'entrée s'allume (source du point de la fin)
    if MET == "onglerie":
        poser(bip(), R["lampe2"] + 0.15, "bip", pan=0.1, plus=-3)
    # la fin : la lumière monte, le point se pose
    lueur = labo.lire(BANQUE_TSE / "lueur-montee.wav")
    poser(lueur, F["pousse"] + 0.25, "lueur")
    poser(B.scintillement(), F["ivoire"] - 0.02, "logo")

    amb = rumeur(duree, m)
    rue = amb * 10 ** ((niveau(1.0) - 16 - 20 * np.log10(np.sqrt((amb[:SR * 2] ** 2).mean()) + 1e-9)) / 20)

    d = ICI / "films" / METIER / "son"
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
    mix = ICI / "films" / METIER / "son" / "mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", muet, "-i", str(mix), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sortie], check=True)
    print("livré :", sortie)


if __name__ == "__main__":
    METIER = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--livrer":
        livrer(sys.argv[3], sys.argv[4])
    else:
        print(fabriquer())
