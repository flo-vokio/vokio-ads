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


def tenue(n):
    return min(2.4, max(1.2, 0.25 * n + 0.6))


def r(x):
    return round(x + 1e-9, 2)


def minutage(f):
    M, lignes = {}, []

    def note(t, quoi, lisible="", regle=""):
        lignes.append((r(t), quoi, lisible, regle))

    voisine = [f"{f['etiquette']} :", f"{f['vnote']} et {f['vavis']} avis."]
    # P0 · accroche, lisible dès l'image 0
    acc_sortie = max(1.6, tenue(mots(f"{f['note']} étoiles.", f"{f['avis']} avis.")))
    M["accroche"] = {"sortie": r(acc_sortie)}
    note(0, "accroche « %s étoiles. %d avis. » (déjà écrite)" % (f["note"], f["avis"]), f"{acc_sortie:.2f} s", "≥ 1,6 s, lisible image 0")
    # P1 · la voisine (2 lignes) puis « Devinez qui on choisit. » en 3e ligne : un seul bloc, une seule sortie
    pan, pan_fin = acc_sortie - 0.05, acc_sortie + 0.55
    l1 = pan + 0.45
    plein1 = l1 + DEC_L2 + REV + 0.05
    t_v = tenue(mots(*voisine))
    dev = plein1 + t_v - 0.75                          # « Devinez » arrive quand la voisine a été lue aux 2/3
    plein_dev = dev + REV + 0.05
    sortie_bloc = max(plein1 + t_v, plein_dev + tenue(mots("Devinez qui on choisit.")))
    M["voisine"] = {"pan": r(pan), "pan_fin": r(pan_fin), "l1": r(l1), "devinez": r(dev), "sortie": r(sortie_bloc)}
    note(pan, "panoramique vers la voisine", "0,6 s", "mouvement 0,4-0,8 s")
    note(l1, "« %s %s »" % tuple(voisine), f"{sortie_bloc - plein1:.2f} s (tenue {t_v:.2f})", "0,25 s/mot + 0,6")
    note(dev, "« Devinez qui on choisit. » (3e ligne)", f"{sortie_bloc - plein_dev:.2f} s", "0,25 s/mot + 0,6 = 1,6")
    # P2 · retour vers notre boutique PENDANT la lecture, l'événement du métier (lampe qui bipe, bol, séchoir…)
    ret, ret_fin = plein_dev + 0.1, plein_dev + 0.7
    evt = ret_fin + 0.1
    pousse = sortie_bloc + SORT + 0.02                 # le bloc est sorti : l'enseigne peut monter hors du cadre
    pousse_fin = pousse + 0.8
    M["retour"] = {"pan": r(ret), "pan_fin": r(ret_fin), "evt": r(evt), "pousse": r(pousse), "pousse_fin": r(pousse_fin),
                   "monte_fin": r(pousse + 0.5), "vitre": r(pousse + 0.52)}
    note(ret, "retour vers la boutique (sous le texte)", "0,6 s", "mouvement 0,4-0,8 s")
    note(evt, "événement sonore et lumineux du métier", "", "l'image change")
    note(pousse, "poussée à travers la vitrine", "0,8 s", "mouvement ≤ 0,8 s")
    # P3 · intérieur : « Vos clientes sont ravies. / Elles oublient de le dire. »
    rv = pousse + 0.62
    plein_rv = rv + DEC_L2 + REV + 0.05
    t_rv = tenue(mots(*f["p3"]))
    rv_sortie = plein_rv + t_rv
    M["interieur"] = {"legende": r(rv), "vie": r(plein_rv + 1.0), "sortie": r(rv_sortie)}
    note(rv, "« %s / %s »" % tuple(f["p3"]), f"{t_rv:.2f} s", "0,25 s/mot + 0,6 (plafond 2,4)")
    note(plein_rv + 1.0, "détail de sortie du métier (intérieur)", "", "aucune image figée > 1,5 s")
    # P4 · le comptoir : la tablette, la vraie saisie
    entre = rv_sortie + SORT + 0.01
    leg = entre + 0.1
    plein_leg = leg + DEC_L2 + REV + 0.05
    numero = entre + 0.45
    prenom = numero + 14 * 0.06 + 0.06
    n = len(f["client"])
    fin_prenom = prenom + (n - 1) * 0.07
    pleine = fin_prenom + 0.12
    presse = pleine + 0.15
    grandit = presse + 0.12
    note_t = grandit + 0.22
    t_leg = tenue(mots(*f["p4"]))
    leg_sortie = max(plein_leg + t_leg, note_t - 0.05)
    sortie = note_t + 1.25
    M["comptoir"] = {"entre": r(entre), "legende": r(leg), "numero": r(numero), "pas": 0.06, "prenom": r(prenom),
                     "pas_prenom": 0.07, "n_prenom": n, "pleine": r(pleine), "presse": r(presse), "grandit": r(grandit),
                     "note": r(note_t), "legende_sortie": r(leg_sortie), "zoom": r(note_t + 0.05), "sortie": r(sortie)}
    note(entre, "la tablette monte (opaque)", "0,4 s", "mouvement 0,4-0,8 s")
    note(leg, "« %s %s »" % tuple(f["p4"]), f"{leg_sortie - plein_leg:.2f} s", "0,25 s/mot + 0,6")
    note(numero, "frappe du numéro (14 caractères, 0,06 s)", "", "")
    note(prenom, f"frappe de « {f['client']} »", "", "")
    note(presse, "« Demander un avis »", "", "")
    note(note_t, f"« C’est noté : le SMS partira aujourd’hui à {f['heure']}. »", "1,25 s", "≥ 1,2 s")
    # P5 · sortie : la porte, la rue, « Deux heures plus tard… »
    recul, recul_fin = sortie + 0.05, sortie + 0.75
    d2 = recul + 0.5
    plein_d2 = d2 + DEC_L2 + REV + 0.05
    t_d2 = tenue(mots(*f["p5"]))
    M["sortie"] = {"recul": r(recul), "recul_fin": r(recul_fin), "porte": r(recul), "clochette": r(recul + 0.05),
                   "vitre": r(recul + 0.24), "loquet": r(recul + 0.55), "legende": r(d2),
                   "plafonnier": r(recul_fin + 0.3), "enseigne": r(recul_fin + 0.4)}
    note(recul, "recul jusqu'à la rue (porte, clochette)", "0,7 s", "mouvement 0,4-0,8 s")
    note(d2, "« %s %s »" % tuple(f["p5"]), f"{t_d2:.2f} s", "0,25 s/mot + 0,6")
    # P6 · l'iPhone : bulle, toucher 2,3 s après, page, un appui sur la 5e étoile, cascade, tenue, Publier, sortie
    flou = recul_fin + 0.5
    tel = flou + 0.05
    bulle = tel + 0.5
    toucher = bulle + 2.4      # 2,4 s après la notification (la bulle est entièrement là 0,4 s après) : ni attente, ni course
    page = toucher + 0.3
    etoile5 = page + 0.4
    publier = etoile5 + 0.2 + 0.6
    tsortie = publier + 0.3
    M["tel"] = {"flou": r(flou), "tel": r(tel), "bulle": r(bulle), "legende_sortie": r(plein_d2 + t_d2),
                "toucher": r(toucher), "page": r(page), "etoile5": r(etoile5), "cascade": 0.05, "publier": r(publier),
                "sortie": r(tsortie), "net": r(tsortie + 0.15)}
    note(tel, "l'iPhone monte", "0,55 s", "")
    note(bulle, "la bulle du SMS arrive (notification)", "", "")
    note(toucher, "toucher sur le lien", f"{toucher - bulle:.2f} s après la bulle", "2,2-2,5 s")
    note(etoile5, "un appui sur la 5e étoile, cascade 0,2 s, tenue 0,6 s", "", "")
    note(tsortie, "l'iPhone redescend", f"scène iPhone {tsortie + 0.4 - tel:.2f} s", "5 à 6 s")
    # P7 · le résultat
    leg_r = tsortie + 0.3
    plein_r = leg_r + DEC_L2 + REV + 0.05
    compte = plein_r + 0.05
    compte_fin = compte + 1.7
    mois = compte_fin - 0.35
    plein_mois = mois + REV + 0.05
    rs = max(plein_mois, compte_fin) + 1.6
    M["resultat"] = {"allume": r(tsortie - 0.1), "legende": r(leg_r), "compte": r(compte), "compte_fin": r(compte_fin),
                     "de": f["avis"], "a": f["a"], "mois": r(mois), "lampe2": r(compte + 0.4), "sortie": r(rs)}
    note(leg_r, f"« {f['note']} étoiles. / {f['avis']} avis »", "", "")
    note(compte, f"compteur {f['avis']} → {f['a']} (note {f['note']} → {f['note_fin']})", "1,7 s", "1,5 à 2 s")
    note(mois, "« en 2 mois. »", f"{rs - max(plein_mois, compte_fin):.2f} s avec le chiffre final", "≥ 1,6 s")
    # P8 · la fin
    fp = rs - 0.05
    eclat = fp + 0.25
    mot = eclat + 0.35
    M["fin"] = {"pousse": r(fp), "pousse_fin": r(fp + 0.7), "eclat": r(eclat), "mot": r(mot), "ivoire": r(mot + 0.3),
                "sous": r(mot + 0.1), "prix": r(mot + 0.2), "site": r(mot + 0.3)}
    duree = mot + 0.3 + 0.5 + 2.5
    M["duree"] = r(duree)
    note(fp, "poussée dans l'ampoule, la lumière remplit le cadre", "0,7 s", "")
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
