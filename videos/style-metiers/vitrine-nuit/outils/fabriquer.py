#!/usr/bin/env python3
"""Série par métier de « Vitrine de nuit » (12/12/2026, soir) : prépare le film d'un métier.

    python3 /opt/vokio-ads/videos/style-metiers/vitrine-nuit/outils/fabriquer.py <metier>

1. lit la fiche `metiers/<metier>.json` (textes, SMS, chiffres, établissement, voisin) ;
2. calcule le minutage depuis la grille de rythme de BRIEF-METIERS.md (phrase seule tenue immobile 0,25 s par mot
   + 0,6 s, entre 1,2 et 2,4 s ; accroche ≥ 1,6 s ; doigt sur le lien 2,3 s après la bulle ; étoiles : un appui,
   cascade 0,2 s, tenue 0,6 s ; « C’est noté » 1,2 s ; mouvements 0,4 à 0,8 s ; compteur 1,7 s ; fin 2,5 s) ;
3. écrit `films/<metier>/` : index.html (copie de composition/index.html), fiche.js, minutage.js, assets/ (polices,
   GSAP, la planche de saisie du métier) et `minutage-<metier>.md` (tableau instant / entrée / durée lisible / règle).
Le rendu se fait ensuite sur `films/<metier>` (bin/hf render), le son par `outils/son.py <metier>`.
"""
import json
import math
import re
import shutil
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
REV = 0.45            # durée de révélation d'une ligne (mots qui montent derrière leur cache)
DEC_L2 = 0.12         # décalage de la 2e ligne
SORT = 0.35           # durée de sortie d'un texte


def mots(*lignes):
    return sum(len([w for w in l.replace(" :", "").split() if re.search(r"\w", w)]) for l in lignes)


DUREE_COMPTE = 1.8


def courbe_compte(u, w=0.5):
    """Courbe du compteur (identique dans composition/index.html et outils/son.py) : part w linéaire, le reste en sinus."""
    u = min(1.0, max(0.0, u))
    return w * u + (1 - w) * (1 - math.cos(math.pi * u)) / 2


def plat(p, r=0.3):
    """Courbe « plateau » de la composition : demi-cosinus aux deux bouts (fraction r), vitesse constante au milieu."""
    p = min(1.0, max(0.0, p)); A = 1 - r
    F = lambda q: (q - (r / math.pi) * math.sin(math.pi * q / r)) / 2
    return F(p) / A if p < r else (1 - F(1 - p) / A if p > 1 - r else (r / 2 + (p - r)) / A)


def dolly_u(Zr, z0, z1, zc, courbe="sinus"):
    """Instant (fraction 0-1 du mouvement) où le travelling de la composition passe en zc (distance géométrique)."""
    e = math.log((Zr - zc) / (Zr - z0)) / math.log((Zr - z1) / (Zr - z0))
    if courbe == "sinus":
        return math.acos(1 - 2 * e) / math.pi
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mi = (lo + hi) / 2
        lo, hi = (mi, hi) if plat(mi, 0.25) < e else (lo, mi)
    return (lo + hi) / 2


ZSORTIE = 650          # fin du recul visible (composition : ZSORTIE)


# BRIEF-METIERS-2 § A : durées des mouvements (sortie 0,9-1,2 s, autres 0,6-1,0 s), courbes en sinus dans la composition
D_POUSSE, D_RECUL, D_FIN = 1.0, 1.1, 1.0
D_TAB_MONTE, D_TAB_DESC, D_TEL_MONTE, D_TEL_DESC, D_ZOOM = 0.8, 0.7, 0.7, 0.6, 0.6


def tenue(n):
    return min(2.4, max(1.2, 0.25 * n + 0.6))


def r(x):
    return round(x + 1e-9, 2)


def minutage(f):
    M, lignes = {}, []

    def note(t, quoi, lisible="", regle=""):
        lignes.append((r(t), quoi, lisible, regle))

    voisine = [f"{f['etiquette']} :", f"{f['vnote']} et {f['vavis']} avis." if f.get("vavis") else f"{f['vnote']}."]
    # P0 · accroche, lisible dès l'image 0
    acc_sortie = max(1.45, tenue(mots(f"{f['note']} étoiles.", f"{f['avis']} avis.")) - 0.15)   # mesuré : 1,62 s lisibles
    M["accroche"] = {"sortie": r(acc_sortie)}
    note(0, "accroche « %s étoiles. %d avis. » (déjà écrite)" % (f["note"], f["avis"]), f"{acc_sortie:.2f} s", "≥ 1,6 s, lisible image 0")
    # v3 après audit : la mesure réelle d'une phrase dépasse sa tenue d'environ 0,25 s (fin de révélation et début de
    # sortie encore lisibles) ; on retire ces 0,25 s pour que la durée MESURÉE égale la grille
    T = lambda nm: tenue(nm) - 0.25
    # P1 · la voisine (2 lignes), puis « Devinez qui on choisit. » sans attente ; le caisson du voisin vit pendant la lecture
    pan, pan_fin = acc_sortie - 0.05, acc_sortie + 0.55
    l1 = pan + 0.45
    plein1 = l1 + DEC_L2 + REV + 0.05
    dev = plein1 + 0.75
    plein_dev = dev + REV + 0.05
    sortie_bloc = plein_dev + T(mots(f.get("devinez", "Devinez qui on choisit."))) + (0.05 if f.get("devinez") else 0.0)   # ligne plus longue : révélée plus tard
    M["voisine"] = {"pan": r(pan), "pan_fin": r(pan_fin), "l1": r(l1), "devinez": r(dev), "sortie": r(sortie_bloc),
                    "vie": r(plein1 + 0.35)}
    note(pan, "panoramique vers la voisine", "0,6 s", "mouvement 0,4-0,8 s")
    note(l1, "« %s %s »" % tuple(voisine), f"{sortie_bloc - plein1:.2f} s", "0,25 s/mot + 0,6 = 2,1")
    note(plein1 + 0.35, "la vitrine du voisin vit (le caisson clignote une fois)", "", "aucune image figée > 1,5 s")
    note(dev, "« Devinez qui on choisit. » (3e ligne, sans attente)", f"{sortie_bloc - plein_dev + 0.25:.2f} s", "1,6 s")
    # P2 · le bloc est sorti : retour vers notre boutique, l'événement du métier, la poussée à travers la vitrine
    ret, ret_fin = sortie_bloc + 0.05, sortie_bloc + 0.65
    evt = ret_fin + 0.05
    pousse = evt + 0.3
    dp = f.get("d_pousse", D_POUSSE)                     # plan de rue plus large (z_rue) : poussée plus longue, même douceur
    pousse_fin = pousse + dp
    vitre = pousse + dp * dolly_u(1600, f.get("z_rue", 0), 1080, 990)     # la caméra passe la vitre (z 990)
    M["retour"] = {"pan": r(ret), "pan_fin": r(ret_fin), "evt": r(evt), "pousse": r(pousse), "pousse_fin": r(pousse_fin),
                   "vitre": r(vitre), "descente_fin": r(pousse_fin + 0.3)}   # descente plus lente une fois dedans (≤ 110 px/image)
    note(ret, "retour vers la boutique", "0,6 s", "mouvement 0,4-0,8 s")
    note(evt, "événement du métier devant la vitrine", "", "l'image change")
    note(pousse, "poussée à travers la vitrine (travelling régulier, sinus)", f"{D_POUSSE:.1f} s", "mouvement 0,6-1,0 s")
    # P3 · intérieur : la phrase tenue 2,4 s mesurées au plus ; la vie du métier, VISIBLE, à mi-tenue
    rv = vitre
    plein_rv = rv + DEC_L2 + REV + 0.05
    t_rv = T(mots(*f["p3"])) - 0.2      # 15/12 : la phrase 3 tenait 2,55 s immobile à l'écran ; ce temps va à la sortie
    rv_sortie = plein_rv + t_rv
    M["interieur"] = {"legende": r(rv), "vie": r(plein_rv + 0.8), "sortie": r(rv_sortie)}
    note(rv, "« %s / %s »" % tuple(f["p3"]), f"{t_rv + 0.25:.2f} s", "≤ 2,4 s")
    note(plein_rv + 0.8, "la vie du métier, visible (lampe qui s'éteint, fauteuil qui pivote, serviette, bougie, pont)", "", "aucune image figée > 1,5 s")
    # P4 · le comptoir : la tablette, la vraie saisie
    entre = rv_sortie + SORT + 0.01 - 0.2       # 15/12 : la tablette monte en 0,8 s (≤ 110 px/image) et part 0,2 s plus tôt, du bas
    leg = entre + 0.2                                   # contre-audit : la phrase 4 entre avec la tablette (bas du cadre, rien en commun)
    plein_leg = leg + DEC_L2 + REV + 0.05
    # contre-audit 13/12 : la phrase 4 est EFFACÉE (sortie 0,25 s) avant que la caméra ne s'approche de la tablette
    # (recadrage à c.note) ; pour qu'elle reste lisible 1,65 s mesurées, la frappe démarre au besoin un peu plus tard
    retard = max(0.0, (leg + 2.5) - (entre + D_TAB_MONTE + 14 * 0.06 + 0.06 + (len(f["client"]) - 1) * 0.07 + 0.12 + 0.15 + 0.12 + 0.22))
    numero = entre + D_TAB_MONTE + retard
    prenom = numero + 14 * 0.06 + 0.06
    n = len(f["client"])
    fin_prenom = prenom + (n - 1) * 0.07
    pleine = fin_prenom + 0.12
    presse = pleine + 0.15
    grandit = presse + 0.12
    note_t = grandit + 0.22
    zoom = note_t - 0.22                          # le recadrage (0,6 s, sinus) part quand la carte grandit
    leg_sortie = zoom - 0.27                      # sortie 0,25 s, finie AVANT le recadrage
    sortie = zoom + D_ZOOM + 1.15                 # puis 1,2 s lisible à ≥ 32 px (mesuré 1,25)
    M["comptoir"] = {"monte": D_TAB_MONTE, "descend": D_TAB_DESC, "entre": r(entre), "legende": r(leg), "numero": r(numero), "pas": 0.06, "prenom": r(prenom),
                     "pas_prenom": 0.07, "n_prenom": n, "pleine": r(pleine), "presse": r(presse), "grandit": r(grandit),
                     "note": r(note_t), "legende_sortie": r(leg_sortie), "zoom": r(zoom), "zoom_d": D_ZOOM, "sortie": r(sortie)}
    note(entre, "la tablette monte (opaque, sinus)", f"{D_TAB_MONTE:.1f} s", "mouvement 0,6-1,0 s")
    note(leg, "« %s %s »" % tuple(f["p4"]), f"{leg_sortie - plein_leg + 0.25:.2f} s", "1,6 s, effacée avant le recadrage")
    note(numero, "frappe du numéro (14 caractères, 0,06 s)", "", "")
    note(prenom, f"frappe de « {f['client']} »", "", "")
    note(presse, "« Demander un avis »", "", "")
    note(note_t, f"« C’est noté : le SMS partira {f.get('quand', 'aujourd’hui')} à {f['heure']}. » (recadrage ×1,32 en 0,6 s, parti quand la carte grandit)", "1,3 s", "≥ 1,2 s, ≥ 32 px")
    # P5 · sortie : la porte, la rue, « Deux heures plus tard… »
    # 15/12 : la tablette sort SEULE (0,7 s, plateau), PUIS le recul (sa fin de course lente chevauche 0,1 s)
    recul = sortie + 0.5                 # la tablette a quitté le cadre (mesuré sur le MP4) : le recul part aussitôt
    recul_fin = recul + D_RECUL
    cs = 14 if f["metier"] == "coiffure" else 0
    vit_s = recul + D_RECUL * dolly_u(1600, 1100, ZSORTIE, 990, "plat")   # la caméra repasse la vitre (verre clair du haut)
    d2 = recul + 0.7
    plein_d2 = d2 + DEC_L2 + REV + 0.05
    t_d2 = T(mots(*f["p5"]))
    M["sortie"] = {"recul": r(recul), "recul_fin": r(recul_fin), "porte": r(recul), "clochette": r(recul + 0.05),
                   "vitre": r(vit_s), "loquet": r(vit_s + 0.31), "legende": r(d2), "rideau": r(recul_fin - 0.05),
                   "plafonnier": r(recul_fin - 0.2), "enseigne": r(recul_fin - 0.05)}
    note(recul, "SORTIE : recul jusqu'à la rue (porte, clochette ; travelling régulier, sinus)", f"{D_RECUL:.1f} s", "sortie 0,9-1,2 s, départ lent")
    note(d2, "« %s %s »" % tuple(f["p5"]), f"{t_d2:.2f} s", "0,25 s/mot + 0,6")
    # P6 · l'iPhone : bulle, toucher 2,3 s après, page, un appui sur la 5e étoile, cascade, tenue, Publier, sortie
    flou = recul_fin + (0.45 if f["metier"] == "garage" else 0.3)   # garage : le rideau finit de se fermer avant l'iPhone
    tel = flou + 0.05
    bulle = tel + D_TEL_MONTE - 0.1
    toucher = bulle + 1.7      # remarque de Florian : 1,6 à 1,8 s ; la caméra s'approche de la bulle pendant ce temps
    page = toucher + 0.3
    etoile5 = page + 0.35
    publier = etoile5 + 0.2 + 0.6
    tsortie = publier + 0.25
    M["tel"] = {"monte": D_TEL_MONTE, "descend": D_TEL_DESC, "flou": r(flou), "tel": r(tel), "bulle": r(bulle), "legende_sortie": r(plein_d2 + t_d2),
                "toucher": r(toucher), "page": r(page), "etoile5": r(etoile5), "cascade": 0.05, "publier": r(publier),
                "sortie": r(tsortie), "net": r(tsortie + 0.15), "approche": r(bulle + 0.3)}
    note(tel, "l'iPhone monte (sinus)", f"{D_TEL_MONTE:.1f} s", "mouvement 0,6-1,0 s")
    note(bulle, "la bulle du SMS arrive (notification)", "", "")
    note(bulle + 0.3, "lente poussée de la caméra vers la bulle (×1,00 → ×1,08) jusqu'au toucher", "", "jamais d'écran figé")
    note(toucher, "toucher sur le lien", f"{toucher - bulle:.2f} s après la bulle", "1,6-1,8 s")
    note(etoile5, "un appui sur la 5e étoile, cascade 0,2 s, tenue 0,6 s", "", "")
    note(tsortie, "l'iPhone redescend", f"scène iPhone {tsortie + 0.4 - tel:.2f} s", "5 à 6 s")
    # P7 · le résultat : la montée part dès que la ligne apparaît (1,7 s, accélère puis ralentit) ; la note bascule
    # PENDANT la montée, quand le compteur affiche le premier N où round((note × n0 + 5 × (N − n0)) / N, 1) atteint la
    # note finale (arrondi à la demi-unité supérieure) ; « en 2 mois. » arrive avec le chiffre final
    leg_r = tsortie + 0.2
    compte = leg_r + 0.25
    n0, a = f["avis"], f["a"]
    # compteur : 1,8 s, moitié linéaire moitié sinus ; si l'écart est grand (restaurant : 48 avis), 1,9 s et une courbe
    # plus linéaire, pour ne jamais dépasser 0,95 avis par image (aucune valeur sautée)
    w, dc = 0.5, DUREE_COMPTE
    pic = lambda w_: w_ + (1 - w_) * math.pi / 2
    if (a - n0) * pic(w) / (30 * dc) > 0.95:
        dc = 1.9
        w = max(0.5, min(1.0, (math.pi / 2 - 0.95 * 30 * dc / (a - n0)) / (math.pi / 2 - 1)))
    compte_fin = compte + dc
    note0, notef = float(f["note"].replace(",", ".")), float(f["note_fin"].replace(",", "."))
    from decimal import Decimal, ROUND_HALF_UP
    moy = lambda N: float(Decimal(str((note0 * n0 + 5 * (N - n0)) / N)).quantize(Decimal("0.1"), ROUND_HALF_UP))
    # la note bascule PENDANT la montée, sur la PREMIÈRE IMAGE (30 i/s) où le compteur affiche le premier N dont la
    # moyenne (nouveaux avis à 5 étoiles) atteint la décimale suivante ; une bascule par décimale (restaurant : 4,3 puis 4,4)
    c0, dcr = r(compte), r(compte_fin) - r(compte)
    bascules = []
    for k10 in range(int(round(note0 * 10)) + 1, int(round(notef * 10)) + 1):
        cible = k10 / 10
        Nf = next(N for N in range(n0 + 1, a + 1) if moy(N) >= cible - 1e-9)
        k = next(k for k in range(int(c0 * 30), int((c0 + dcr) * 30) + 3)
                 if round(n0 + (a - n0) * courbe_compte((k / 30 - c0) / dcr, w)) >= Nf)
        bascules.append({"t": r(k / 30 - 0.012), "note": f"{cible:.1f}".replace(".", ","), "n": Nf})
    bascule = bascules[0]["t"] if bascules else None
    Nf = bascules[0]["n"] if bascules else None
    # « en 2 mois. » se révèle pendant que le compteur ralentit : entier quand le chiffre final tombe ; tenue 1,7 s mesurées
    mois = compte_fin - 0.35
    plein_mois = mois + REV + 0.05
    rs = compte_fin + 1.45 + (0.25 if f.get("note_vedette") else 0.0)   # la dernière bascule s'allume 0,8 s : tenue un peu plus longue
    M["resultat"] = {"allume": r(tsortie - 0.1), "legende": r(leg_r), "compte": r(compte), "compte_fin": r(compte_fin),
                     "de": n0, "a": a, "mois": r(mois), "lampe2": r(compte + 0.4), "sortie": r(rs),
                     "bascule": bascule, "n_bascule": Nf, "bascules": bascules, "w": round(w, 3)}
    note(leg_r, f"« {f['note']} étoiles. / {n0} avis »", "", "")
    note(compte, f"compteur {n0} → {a} (1,8 s, moitié linéaire, moitié sinus : les chiffres changent pendant ≈ 1,65 s)", "", "1,5 à 2 s, sans attente")
    for b_ in bascules:
        note(b_["t"], f"la note passe à {b_['note']} quand le compteur affiche {b_['n']}", "", "pendant la montée")
    note(mois, "« en 2 mois. » se révèle, entier quand le chiffre final tombe", f"{rs + 0.15 - compte_fin:.2f} s", "1,6 s")
    # P8 · la fin
    fp = rs + 0.36                        # le résultat est sorti AVANT que l'enseigne ne monte : aucun chevauchement
    eclat = fp + 0.32
    mot = eclat + 0.35
    M["fin"] = {"pousse": r(fp), "pousse_fin": r(fp + D_FIN), "eclat": r(eclat), "mot": r(mot), "ivoire": r(mot + 0.3),
                "sous": r(mot + 0.1), "prix": r(mot + 0.2), "site": r(mot + 0.3)}
    duree = mot + 0.3 + 2.75
    M["duree"] = r(duree)
    note(fp, "poussée dans l'ampoule, la lumière remplit le cadre (travelling régulier, sinus)", f"{D_FIN:.1f} s", "mouvement 0,6-1,0 s")
    note(mot, "wordmark entier, puis son point ; Réputation, prix, adresse", "2,5 s", "fin ≥ 2,5 s")
    return M, lignes


def main(metier):
    f = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    M, lignes = minutage(f)
    d = ICI / "films" / metier
    (d / "assets" / "captures").mkdir(parents=True, exist_ok=True)
    html = (ICI / "composition" / "index.html").read_text()
    html = html.replace('data-duration="30"', f'data-duration="{M["duree"]}"')    # durée de la composition = durée calculée
    (d / "index.html").write_text(html)
    mod = ICI / "composition" / "metiers" / f"{metier}.js"      # métier ajouté en module (BRIEF-METIERS-2)
    (d / "metier.js").write_text(mod.read_text() if mod.exists() else "/* métier intégré à composition/index.html */\n")
    (d / "fiche.js").write_text("window.FICHE = " + json.dumps(f, ensure_ascii=False, indent=1) + ";\n")
    (d / "minutage.js").write_text("/* minutage calculé par outils/fabriquer.py (grille de rythme de BRIEF-METIERS.md) */\n"
                                   "window.MINUTAGE = /*JSON*/" + json.dumps(M, ensure_ascii=False, indent=1) + "/*FIN*/;\n")
    if (d / "assets" / "fonts").exists():
        shutil.rmtree(d / "assets" / "fonts")
    shutil.copytree(ICI / "assets" / "fonts", d / "assets" / "fonts")
    shutil.copy(ICI / "assets" / "gsap.min.js", d / "assets" / "gsap.min.js")
    shutil.copy(ICI / "assets" / "captures" / f["planche"], d / "assets" / "captures" / f["planche"])
    md = [f"# Minutage · {f['nom']} ({metier}) · {M['duree']:.2f} s".replace(".", ",", 1), "",
          "Calculé par `outils/fabriquer.py` depuis la grille de BRIEF-METIERS.md (durées lisibles PRÉVUES ; mesures réelles "
          "sur le MP4 dans CONTROLE.md).", "", "| Instant (s) | Ce qui entre | Durée lisible prévue | Règle |", "|---|---|---|---|"]
    md += [f"| {t:.2f} | {q} | {l} | {g} |" for t, q, l, g in sorted(lignes)]
    (ICI / f"minutage-{metier}.md").write_text("\n".join(md) + "\n")
    print(metier, "durée", M["duree"], "s →", d)


if __name__ == "__main__":
    main(sys.argv[1])
