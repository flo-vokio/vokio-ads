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
    # P2 · v9 (audit v8) : retour vers notre garage, et l'APPEL se voit : l'iPhone du client monte (écran d'appel
    # d'iOS, « Garage du Rond-Point », « appel… »), tonalité, déclic, la durée tourne ; la vraie démo répond
    # (accueil, la demande du client, la proposition du créneau : extraits réels de appel-garage.mp3)
    rp = sortie + 0.05; rp_fin = rp + 0.6
    a_tel = rp + 0.2; ton2 = a_tel + 0.1; dec = ton2 + 0.95
    voix_fin = dec + f["voix_duree"]
    c2 = dec - 0.05; pc2 = plein(c2); c2s = pc2 + T(mots(*f["decroche"]))
    a_sortie = c2s + 0.15
    M["appel"] = {"tel": r(a_tel), "monte": 0.7, "decroche": r(dec), "sortie": r(a_sortie), "descend": 0.8}
    note(rp, "retour vers notre garage ; l'iPhone du client monte : écran d'appel d'iOS « Garage du Rond-Point », « appel… »", "0,6 s / 0,7 s", "mouvement 0,4-0,8 s")
    note(ton2, "tonalité d'appel", "0,85 s", "")
    note(dec, "déclic : la durée de l'appel tourne ; la VRAIE démo : accueil, demande du client, créneau proposé (%.2f s)" % f["voix_duree"], "", "extraits réels uniquement")
    note(c2, "« %s %s »" % tuple(f["decroche"]), f"{c2s - pc2 + 0.25:.2f} s", "0,25 s/mot + 0,6")
    note(a_sortie, "l'iPhone redescend (l'appel continue au son)", "0,8 s", "")
    # la poussée : un travelling de la rue au comptoir qui freine (courbe freine(), verre passé à mi-course)
    pousse = a_sortie + 0.3; DP = 1.1; pousse_fin = pousse + DP
    D = f["pousse_duree"]
    vitre = pousse + D * dolly_u(1600, 0, 1130, 990, courbe=freine)
    entre = pousse + D
    M["retour"] = {"pan": r(rp), "pan_fin": r(rp_fin), "tonalite": r(ton2), "decroche": r(dec), "legende": r(c2), "legende_sortie": r(c2s),
                   "pousse": r(pousse), "pousse_fin": r(pousse_fin), "vitre": r(vitre), "descente_fin": r(pousse_fin), "evt": r(dec),
                   "voix_fin": r(voix_fin)}
    note(pousse, "poussée vers la porte de l'accueil, puis à travers, qui freine jusqu'au comptoir (un seul travelling)", f"{D:.1f} s", "sans arrêt")
    # P3 · le travelling entre dans l'écran de la tablette jusqu'au cadrage serré ; le rendez-vous se pose quand la
    # voix a proposé le créneau, avec la phrase ; lente approche ×1,06
    MONTE = 1.3
    pose = max(entre + MONTE + 0.2, voix_fin + 0.1)
    leg = pose; pleg = plein(leg); leg_s = pleg + T(mots(*f["agenda"]))
    sortie_c = leg_s + 0.3                 # la sortie part quand la phrase s'efface (le bloc reste lisible jusque-là)
    M["interieur"] = {"legende": r(c2), "sortie": r(c2s), "vie": r(pousse_fin + 0.3)}
    M["comptoir"] = {"monte": MONTE, "descend": 0.9, "entre": r(entre), "legende": r(leg), "pose": r(pose), "legende_sortie": r(leg_s),
                     "zoom": r(sortie_c), "zoom_d": 0.0, "sortie": r(sortie_c), "note": r(pose),
                     "bloc": json.loads((ICI / "film" / "assets" / "captures" / "agenda-bloc.json").read_text())}
    note(entre, "travelling dans l'écran de la tablette, jusqu'au cadrage serré (texte du bloc 32 px, heures dans x 150-930)", f"{MONTE:.1f} s", "mouvement 0,6-1,3 s")
    note(pose, "le rendez-vous se pose (« Karim · 08:00 · Diagnostic freinage »), avec « %s %s »" % tuple(f["agenda"]), f"{leg_s - pleg + 0.25:.2f} s", "après la proposition du créneau")
    # P4 · sortie : de l'écran à la rue d'un seul travelling
    DS = 1.7
    recul = sortie_c; recul_fin = recul + DS
    d4 = recul_fin - 0.05; pd4 = plein(d4); d4s = pd4 + T(mots(*f["confirme"])) + 0.1
    M["sortie"] = {"recul": r(recul), "recul_fin": r(recul_fin), "legende": r(d4), "porte": 999, "clochette": 999, "loquet": 999,
                   "vitre": r(recul + DS * dolly_u(1545, 1479, 650, 990, 0.3)), "plafonnier": r(recul_fin), "enseigne": 999, "rideau": 999}
    note(recul, "SORTIE : de l'écran à la rue par la porte, un seul travelling (plateau)", f"{DS:.1f} s", "")
    note(d4, "« %s » (monde flou)" % f["confirme"][0], f"{d4s - pd4 + 0.25:.2f} s", "0,25 s/mot + 0,6")
    # P5 · l'iPhone : le SMS ; IMMOBILE pendant la lecture (consigne du 24/12 : ≥ 3,5 s, aucun recadrage)
    flou = recul_fin; tel = d4s - 0.15; bulle = tel + 0.6
    tsortie = bulle + f["sms_tenue"]
    M["tel"] = {"monte": 0.7, "descend": 0.8, "flou": r(flou), "tel": r(tel), "bulle": r(bulle), "approche": r(bulle + 0.3),
                "recadre": 999, "recadre_d": 0.8, "legende_sortie": r(d4s), "sortie": r(tsortie), "net": r(tsortie + 0.15),
                "toucher": 999, "page": 999, "etoile5": 999, "publier": 999, "cascade": 0.05}
    note(tel, "l'iPhone remonte, écran Messages", "0,7 s", "mouvement 0,6-1,0 s")
    note(bulle, "le SMS arrive (notification) ; téléphone immobile pendant la lecture", f"{tsortie - bulle:.2f} s", "≥ 3,5 s immobile")
    note(tsortie, "l'iPhone redescend", "0,8 s", "")
    # P6 · le lendemain, 08:00 : la scène remontée de 200 px (la voiture dans la zone sûre)
    legr = tsortie + 0.8 + 0.05; plegr = plein(legr); res_s = plegr + T(mots(*f["matin"]))
    M["resultat"] = {"allume": r(tsortie), "legende": r(legr), "sortie": r(res_s), "phares": r(legr + 0.25), "verrou": r(legr + 0.6),
                     "rideau": r(legr + 0.9), "rideau_fin": r(legr + 1.8), "reglettes": r(legr + 1.75), "lampe2": r(legr + 1.95),
                     "de": 0, "a": 0, "compte": 999, "compte_fin": 999, "mois": 999}
    note(legr, "« %s %s » ; la voiture du client garée devant" % tuple(f["matin"]), f"{res_s - plegr + 0.25:.2f} s", "0,25 s/mot + 0,6")
    note(legr + 0.25, "ses feux s'éteignent ; puis le verrouillage (deux clignotements)", "", "l'image change")
    note(legr + 0.9, "le rideau métallique se lève (0,9 s), les réglettes s'allument", "", "aucune image figée > 1,5 s")
    # P7 · la fin
    fp = res_s + 0.3
    mot = fp + 0.67
    M["fin"] = {"pousse": r(fp), "pousse_fin": r(fp + 1.0), "eclat": r(fp + 0.32), "mot": r(mot), "ivoire": r(fp + 0.97),
                "sous": r(mot + 0.1), "prix": r(mot + 0.2), "site": r(mot + 0.3)}
    note(fp, "poussée dans l'ampoule de l'atelier, éclat de lumière opaque (aucun fondu enchaîné)", "1,0 s", "")
    note(mot, "wordmark, « %s », « %s », « %s »" % (f["sous"], f["prix"], f["site"]), f"{f['fin_tenue']:.2f} s", "fin ≥ 2,9 s lisibles")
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
