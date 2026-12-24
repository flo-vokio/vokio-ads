#!/usr/bin/env python3
"""« Vitrine de nuit · assistante » (garage, 24/12/2026) : calcule le minutage UNIQUE du film (image ET son).

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit-assistante/outils/minutage.py

Écrit film/minutage.js (lu par film/index.html et par outils/son.py) et minutage.md (tableau instant / entrée / durée
lisible prévue / règle). Grille de la série (BRIEF-METIERS.md, BRIEF-METIERS-2 § A) : une phrase tenue immobile
0,25 s par mot + 0,6 s, entre 1,2 et 2,4 s, moins 0,25 s (la fin de révélation et le début de sortie restent lisibles :
la durée MESURÉE égale la grille) ; accroche lisible dès l'image 0 ; panoramiques 0,6 s ; poussée 1,0 s ; sortie
de boutique 1,1 s ; tablette 0,8 / 0,7 s ; iPhone 0,7 / 0,6 s ; recadrage 0,6 s ; fin ≥ 2,5 s.
"""
import json
import math
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
REV, DEC_L2, SORT = 0.45, 0.12, 0.35
FICHE = json.loads((ICI / "fiche.json").read_text())


def mots(*lignes):
    return sum(len([w for w in l.replace(" :", "").split() if re.search(r"\w", w)]) for l in lignes)


def tenue(n):
    return min(2.4, max(1.2, 0.25 * n + 0.6))


T = lambda n: tenue(n) - 0.25
r = lambda x: round(x + 1e-9, 2)


def plat(p, r=0.3):
    """Courbe « plateau » de la composition (demi-cosinus aux deux bouts, vitesse constante au milieu)."""
    p = min(1.0, max(0.0, p)); A = 1 - r
    F = lambda q: (q - (r / math.pi) * math.sin(math.pi * q / r)) / 2
    return F(p) / A if p < r else (1 - F(1 - p) / A if p > 1 - r else (r / 2 + (p - r)) / A)


def freine(q, k=3.0):
    """Courbe « qui freine » de la composition : départ doux (lissé sur 20 %), puis décélération exponentielle."""
    q = min(1.0, max(0.0, q)); x = min(1.0, q / 0.2); l = x * x * (3 - 2 * x)
    return (1 - math.exp(-k * q)) / (1 - math.exp(-k)) * l


def dolly_u(Zr, z0, z1, zc, r=None, courbe=None):
    """Fraction (0-1) du travelling (distance géométrique ; temps en sinus, ou en plateau r) où la caméra passe en zc."""
    e = math.log((Zr - zc) / (Zr - z0)) / math.log((Zr - z1) / (Zr - z0))
    if courbe is not None:
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mi = (lo + hi) / 2
            lo, hi = (mi, hi) if courbe(mi) < e else (lo, mi)
        return (lo + hi) / 2
    if r is None:
        return math.acos(1 - 2 * e) / math.pi
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mi = (lo + hi) / 2
        lo, hi = (mi, hi) if plat(mi, r) < e else (lo, mi)
    return (lo + hi) / 2


def main():
    f, M, L = FICHE, {}, []
    note = lambda t, quoi, lis="", regle="": L.append((r(t), quoi, lis, regle))
    plein = lambda t: t + DEC_L2 + REV + 0.05

    # P0 · l'accroche, déjà écrite à l'image 0
    acc = tenue(mots(*f["accroche"])) - 0.15
    M["accroche"] = {"sortie": r(acc)}
    note(0, "accroche « %s %s » (déjà écrite), garage fermé, rideau baissé" % tuple(f["accroche"]), f"{acc:.2f} s", "≥ 1,6 s, lisible image 0")
    # P1 · le voisin : la tonalité, la messagerie, le client raccroche
    pan = acc - 0.05; pan_fin = pan + 0.6
    l1 = pan + 0.45; p1 = plein(l1)
    dev = p1 + 0.75; pdev = dev + REV + 0.05
    sortie = pdev + T(mots(f["raccroche"]))
    M["voisine"] = {"pan": r(pan), "pan_fin": r(pan_fin), "l1": r(l1), "devinez": r(dev), "sortie": r(sortie),
                    "vie": r(p1 + 0.35), "tonalite": r(pan + 0.05), "bip": r(l1 + 0.5), "raccroche": r(dev + 0.12)}
    note(pan, "panoramique vers le voisin ; tonalité d'appel (440 Hz, 1 s)", "0,6 s", "mouvement 0,4-0,8 s")
    note(l1, "« %s %s »" % tuple(f["voisin_l"]), f"{sortie - p1 + 0.25:.2f} s (bloc)", "0,25 s/mot + 0,6")
    note(l1 + 0.5, "bip de la messagerie", "", "le son dit la même chose que le texte")
    note(dev, "« %s » (3e ligne) ; déclic du raccroché" % f["raccroche"], f"{sortie - pdev + 0.25:.2f} s", "≥ 1,2 s")
    # P2 · retour vers notre garage, la tonalité, Vokio décroche, poussée à travers la porte vitrée de l'accueil
    # v3 après l'audit indépendant (24/12) : la poussée s'arrête JUSTE après la porte (Z 1010) : la caméra passe le
    # verre quand elle ralentit déjà (le cadre de porte grossissait de 20 %/image), puis une lente approche du
    # comptoir (Z 1010 → 1130) jusqu'à l'écran de la tablette
    rp = sortie + 0.05; rp_fin = rp + 0.6
    ton2 = rp + 0.05; dec = ton2 + 0.95
    voix_fin = dec + f["voix_fin"]
    pousse = dec + 0.15; DP = 1.1; pousse_fin = pousse + DP      # pousse_fin : fin du glissement x / y vers la porte
    # v6 : UN travelling de la rue au comptoir (Z 0 → 1130) qui freine d'un bout à l'autre (courbe freine()) et finit à
    # l'entrée dans l'écran : le verre est passé au tiers du trajet, déjà en décélération ; point fixe (le passage dépend
    # de la durée, la durée de la phrase qui suit le passage)
    D = 3.0
    for _ in range(20):
        vitre = pousse + D * dolly_u(1600, 0, 1130, 990, courbe=freine)
        c2 = vitre; pc2 = plein(c2); c2s = pc2 + T(mots(*f["decroche"]))
        D = (c2s + SORT - 0.2) - pousse
    M["retour"] = {"pan": r(rp), "pan_fin": r(rp_fin), "tonalite": r(ton2), "decroche": r(dec), "legende": r(c2), "legende_sortie": r(c2s),
                   "pousse": r(pousse), "pousse_fin": r(pousse_fin), "vitre": r(vitre), "descente_fin": r(pousse_fin), "evt": r(dec),
                   "voix_fin": r(voix_fin)}
    note(rp, "retour vers notre garage ; tonalité d'appel", "0,6 s", "mouvement 0,4-0,8 s")
    note(dec, "déclic : Vokio décroche, la VRAIE voix de la démo garage (« Bonjour, je suis Sarah, l'assistante vocale du Garage du Rond-Point ! », %.2f s)" % f["voix_fin"], "", "")
    note(pousse, "poussée vers la porte vitrée de l'accueil, puis à travers, qui ralentit jusqu'au comptoir (plateau, distance géométrique)", f"{D:.1f} s", "sans arrêt")
    note(c2, "« %s %s » ; dedans, lente approche du comptoir et de l'écran de la tablette" % tuple(f["decroche"]), f"{c2s - pc2 + 0.25:.2f} s", "0,25 s/mot + 0,6")
    # P3 · la tablette : la caméra entre dans son écran (l'agenda de l'app) ; le rendez-vous se pose APRÈS la voix
    MONTE = 1.0
    entre = pousse + D
    pose = max(entre + MONTE, voix_fin + 0.5)
    leg = pose; pleg = plein(leg)
    leg_s = pleg + T(mots(*f["agenda"]))
    ZD = 0.9
    zoom = leg_s + SORT - 0.05
    sortie_c = zoom + ZD + 1.2
    M["interieur"] = {"legende": r(c2), "sortie": r(c2s), "vie": r(pousse_fin + 0.3)}
    M["comptoir"] = {"monte": MONTE, "descend": 0.9, "entre": r(entre), "legende": r(leg), "pose": r(pose), "legende_sortie": r(leg_s),
                     "zoom": r(zoom), "zoom_d": ZD, "sortie": r(sortie_c), "note": r(zoom + 0.22),
                     "bloc": json.loads((ICI / "film" / "assets" / "captures" / "agenda-bloc.json").read_text())}
    note(entre, "travelling dans l'écran de la tablette posée sur le comptoir (le calque DOM = la tablette projetée) : l'agenda de app.vokio.fr, vendredi 18 décembre", f"{MONTE:.1f} s", "mouvement 0,6-1,0 s")
    note(pose, "le rendez-vous se pose (« Karim · 08:00 · Diagnostic freinage »), avec « %s %s »" % tuple(f["agenda"]), f"{leg_s - pleg + 0.25:.2f} s", "0,25 s/mot + 0,6 ; après la voix")
    note(zoom, f"travelling de recadrage sur le bloc (×1,6 en {ZD:.1f} s : texte de 19 à 32 px, « JOUR » et les heures dans x 150-930, l'en-tête sort par le haut), tenu", "1,25 s", "≥ 1,2 s, ≥ 32 px")
    # P4 · sortie : la caméra ressort de l'écran, recul jusqu'à la rue par la porte
    DS = 1.7                                                    # v6 : de l'écran à la rue d'un seul trait (plateau)
    recul = sortie_c; recul_fin = recul + DS
    d4 = recul_fin - 0.05; pd4 = plein(d4); d4s = pd4 + T(mots(*f["confirme"]))
    M["sortie"] = {"recul": r(recul), "recul_fin": r(recul_fin), "legende": r(d4), "porte": 999, "clochette": 999, "loquet": 999,
                   "vitre": r(recul + DS * dolly_u(1545, 1481, 650, 990, 0.3)), "plafonnier": r(recul_fin), "enseigne": 999, "rideau": 999}
    note(recul, "SORTIE : de l'écran à la rue par la porte, un seul travelling (plateau)", f"{DS:.1f} s", "sortie 0,9-1,2 s pour la boutique")
    note(d4, "« %s %s » (monde flou)" % tuple(f["confirme"]), f"{d4s - pd4 + 0.25:.2f} s", "0,25 s/mot + 0,6")
    # P5 · l'iPhone du client : le SMS ; deux temps : la bulle arrive, puis recadrage doux sur la bulle (date soulignée)
    flou = recul_fin; tel = d4s - 0.15; bulle = tel + 0.6
    tsortie = bulle + f["sms_tenue"]
    M["tel"] = {"monte": 0.7, "descend": 0.8, "flou": r(flou), "tel": r(tel), "bulle": r(bulle), "approche": r(bulle + 0.3),
                "recadre": r(bulle + 1.5), "recadre_d": 0.8, "legende_sortie": r(d4s), "sortie": r(tsortie), "net": r(tsortie + 0.15),
                "toucher": 999, "page": 999, "etoile5": 999, "publier": 999, "cascade": 0.05}
    note(tel, "l'iPhone monte (sinus) pendant que la phrase sort", "0,7 s", "mouvement 0,6-1,0 s")
    note(bulle, "le SMS arrive (notification) ; lente approche ×1,00 → ×1,03", "1,5 s", "")
    note(bulle + 1.5, "recadrage doux sur la bulle (×1,20 en 0,8 s), la date soulignée par iOS", f"{tsortie - bulle - 1.5:.2f} s", "jamais figé")
    note(tsortie, "l'iPhone redescend", "0,6 s", "")
    # P6 · le lendemain, 8:00 : la voiture du client devant le garage, le rideau se lève, l'atelier s'allume
    legr = tsortie + 0.8 + 0.05; plegr = plein(legr); res_s = plegr + T(mots(*f["matin"]))
    M["resultat"] = {"allume": r(tsortie), "legende": r(legr), "sortie": r(res_s), "phares": r(legr + 0.25), "verrou": r(legr + 0.6),
                     "rideau": r(legr + 0.9), "rideau_fin": r(legr + 1.8), "reglettes": r(legr + 1.75), "lampe2": r(legr + 1.95),
                     "de": 0, "a": 0, "compte": 999, "compte_fin": 999, "mois": 999}
    note(legr, "« %s %s » ; la voiture du client garée devant (l'iPhone est sorti)" % tuple(f["matin"]), f"{res_s - plegr + 0.25:.2f} s", "0,25 s/mot + 0,6")
    note(legr + 0.25, "ses feux s'éteignent ; puis le verrouillage (deux clignotements)", "", "l'image change")
    note(legr + 0.9, "le rideau métallique se lève (0,9 s), les réglettes s'allument", "", "aucune image figée > 1,5 s")
    # P7 · la fin : poussée dans l'ampoule de l'atelier, l'ivoire, le wordmark
    fp = res_s + 0.3          # la phrase du matin a fini de sortir avant que l'enseigne ne monte vers elle
    mot = fp + 0.67
    M["fin"] = {"pousse": r(fp), "pousse_fin": r(fp + 1.0), "eclat": r(fp + 0.32), "mot": r(mot), "ivoire": r(fp + 0.97),
                "sous": r(mot + 0.1), "prix": r(mot + 0.2), "site": r(mot + 0.3)}
    note(fp, "poussée dans l'ampoule de l'atelier, la lumière remplit le cadre", "1,0 s", "mouvement 0,6-1,0 s")
    note(mot, "wordmark, « %s », « %s », « %s »" % (f["sous"], f["prix"], f["site"]), f"{f['fin_tenue']:.2f} s", "fin ≥ 2,5 s")
    M["duree"] = r(mot + f["fin_tenue"])
    js = ("/* minutage UNIQUE (secondes) calculé par outils/minutage.py : lu par index.html ET par outils/son.py */\n"
          "window.MINUTAGE = /*JSON*/" + json.dumps(M, ensure_ascii=False, indent=1) + "/*FIN*/;\n")
    (ICI / "film" / "minutage.js").write_text(js)
    (ICI / "film" / "fiche.js").write_text("window.FICHE = " + json.dumps(f, ensure_ascii=False, indent=1) + ";\n")
    md = [f"# Minutage · {f['nom']} · assistante · {M['duree']:.2f} s", "",
          "Calculé par `outils/minutage.py` (durées lisibles PRÉVUES ; mesures réelles sur le MP4 dans CONTROLE.md).", "",
          "| Instant (s) | Ce qui entre | Durée lisible prévue | Règle |", "|---|---|---|---|"]
    md += [f"| {t:.2f} | {q} | {l} | {g} |" for t, q, l, g in L]
    (ICI / "minutage.md").write_text("\n".join(md) + "\n")
    # la durée du film dans la composition (racine et pistes) suit le minutage
    h = ICI / "film" / "index.html"
    h.write_text(re.sub(r'data-duration="[0-9.]+"', f'data-duration="{M["duree"]}"', h.read_text()))
    print(json.dumps({"duree": M["duree"]}))


if __name__ == "__main__":
    main()
