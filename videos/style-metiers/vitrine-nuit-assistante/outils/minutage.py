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
import sys
import math
import re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chemins as C  # noqa: E402  (métier : VNA_METIER)

ICI = Path(__file__).resolve().parent.parent
REV, DEC_L2, SORT = 0.45, 0.12, 0.35
FICHE = json.loads(C.FICHE.read_text())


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


def voix_groupes(f):
    """Les extraits réels groupés par réplique : accueil, puis une réplique par sous-titre (fiche voix_groupes ; le
    garage garde son ancienne liste plate voix_extraits)."""
    if "voix_groupes" in f:
        return f["voix_groupes"]
    e = f["voix_extraits"]
    return [e[0:2], e[2:4], e[4:5], e[5:6]]


def prepare_film():
    """Déclinaisons : film-<métier>/ reçoit la composition source (film/index.html), les polices, GSAP et metier.js."""
    if C.G:
        return
    import shutil
    (C.FILM / "assets" / "captures").mkdir(parents=True, exist_ok=True)
    shutil.copy(C.SOURCE, C.FILM / "index.html")
    src = ICI / ".." / "vitrine-nuit" / "assets"
    if not (C.FILM / "assets" / "fonts").exists():
        shutil.copytree(src / "fonts", C.FILM / "assets" / "fonts")
    shutil.copy(src / "gsap.min.js", C.FILM / "assets" / "gsap.min.js")
    (C.FILM / "metier.js").write_text("/* métier intégré à index.html */\n")


def main():
    prepare_film()
    f, M, L = FICHE, {}, []
    note = lambda t, quoi, lis="", regle="": L.append((r(t), quoi, lis, regle))
    plein = lambda t: t + DEC_L2 + REV + 0.05

    # v10 (audit v9 : « si ça fait trop IA, simplifier ») : plus de voisin ; l'APPEL dès l'image 0 : l'iPhone du client
    # appelle le Garage du Rond-Point à 19:40, devant le rideau baissé ; « 19:40. Le garage est fermé. » en même temps
    acc = tenue(mots(*f["accroche"])) - 0.15 + f.get("accroche_plus", 0)   # audit série : institut + 0,1 s
    dec = 1.85                                         # la tonalité (1,5 s, la cadence française) puis le décroché
    M["accroche"] = {"sortie": r(acc)}
    M["voisine"] = {"pan": 999, "pan_fin": 999.5, "l1": 999, "devinez": 999, "sortie": 999, "vie": 999, "tonalite": 999, "bip": 999, "raccroche": 999}
    note(0, "l'iPhone du client appelle (« %s », « appel… ») devant la boutique fermée ; « %s %s » ; tonalité" % ((f["nom"],) + tuple(f["accroche"])), f"{acc:.2f} s", "lisible image 0")
    c2 = acc + SORT; pc2 = plein(c2); c2s = pc2 + T(mots(*f["decroche"]))     # la phrase d'ouverture est sortie
    a_sortie = c2s + 0.15
    M["appel"] = {"tel": -1.0, "monte": 0.7, "haut0": 999, "haut1": 999.6, "decroche": dec, "sortie": r(a_sortie), "descend": 0.8, "decal": 280,
                  "tonalite": 0.05}
    note(dec, "déclic : la durée tourne ; l'iPhone remonte de 400 px (0,6 s) ; « %s %s »" % tuple(f["decroche"]), f"{c2s - pc2 + 0.25:.2f} s", "0,25 s/mot + 0,6")
    note(a_sortie, "l'iPhone redescend (l'appel continue au son, sous-titré)", "0,8 s", "")
    # la poussée vers la porte puis le comptoir (un seul travelling qui freine), puis dans l'écran de la tablette
    pousse = a_sortie + 0.3; DP = 1.1; pousse_fin = pousse + DP
    D = f["pousse_duree"]
    vitre = pousse + D * dolly_u(1600, 60, 1130, 990, courbe=freine)
    entre = pousse + D; MONTE = 1.6
    M["retour"] = {"pan": 999, "pan_fin": 999.5, "tonalite": 0.05, "decroche": dec, "legende": r(c2), "legende_sortie": r(c2s),
                   "pousse": r(pousse), "pousse_fin": r(pousse_fin), "vitre": r(vitre), "descente_fin": r(pousse_fin), "evt": dec}
    note(pousse, "poussée vers la porte, à travers, jusqu'au comptoir (un seul travelling qui freine)", f"{D:.1f} s", "")
    note(entre, "travelling dans l'écran de la tablette jusqu'au cadrage serré", f"{MONTE:.1f} s", "")
    # le dialogue réel, sous-titré : chaque réplique part 0,05 s après son sous-titre
    # durée de chaque réplique (accueil puis les trois du dialogue), d'après les extraits de la fiche (groupes)
    voix = [sum(b - a for a, b in g) + 0.02 * (len(g) - 1) for g in voix_groupes(f)]
    st, t0, dl = [], c2s + SORT + 0.5, []
    t0 = max(t0, dec + voix[0] + 0.1, vitre - 0.55)      # v11 : le 1er sous-titre attend que le vitrage (horaires) ait quitté le cadre
    plus = f.get("tenue_plus", [0] * len(f["dialogue"]))
    for k, lignes in enumerate(f["dialogue"]):
        p = plein(t0); fin_s = p + T(mots(*lignes)) + plus[k]
        if not C.G:
            # audit v1 des déclinaisons : la voix part avec son sous-titre (± 0,1 s) et le sous-titre reste tant qu'elle
            # parle ; la réplique suivante attend la fin de celle-ci (en v1, la cliente coupait l'assistante de 0,4 s)
            fin_s = max(fin_s, t0 + 0.02 + voix[k + 1] - 0.1)
        # audit série (garage) : sous-titre décalé seul (la voix reste à sa place) pour tomber à ± 0,1 s de l'attaque audible
        st.append({"t": r(t0 + f.get("st_decal", [0] * 3)[k]), "sortie": r(fin_s)})
        dl.append(r(t0 + (0.05 if C.G else 0.02)))
        note(t0, "sous-titre « %s » (réplique réelle)" % " ".join(lignes), f"{fin_s - p + 0.25:.2f} s", "0,25 s/mot + 0,6")
        t0 = fin_s + SORT
    M["dialogue"] = st
    f["voix_departs"] = [dec] + dl
    voix_fin = f.get("voix_fin_pose", dl[-1] + voix[3])   # garage v12 : la pose du bloc reste où elle était en v11
    M["retour"]["voix_fin"] = r(voix_fin)
    # le rendez-vous se pose quand l'assistante a dit « je vous note ça » ; la phrase de l'agenda suit le sous-titre
    pose = max(entre + MONTE + 0.2, voix_fin + 0.05 if C.G else dl[-1] + 0.5)   # déclinaisons : pendant « Dix heures, c'est bien. »
    # v10 (« retirer plutôt qu'ajouter ») : plus de phrase « Le rendez-vous est dans l'agenda » : la réplique réelle
    # « Parfait, je vous note ça. » et le bloc qui monte dans l'agenda disent la même chose ; la sortie part avec elle
    leg = 999; pleg = 999; leg_s = 999
    sortie_c = st[-1]["sortie"] + f.get("sortie_delai", 0.3)   # barbier : 0 (la sortie part avec le dernier sous-titre ; ≤ 30 s)
    M["interieur"] = {"legende": r(c2), "sortie": r(c2s), "vie": 999}
    M["comptoir"] = {"monte": MONTE, "descend": 0.9, "entre": r(entre), "legende": r(leg), "pose": r(pose), "legende_sortie": r(leg_s),
                     "zoom": r(sortie_c), "zoom_d": 0.0, "sortie": r(sortie_c), "note": r(pose),
                     "bloc": json.loads((C.FILM / "assets" / "captures" / "agenda-bloc.json").read_text())}
    nv = next((x for x in f.get("agenda_banc", {}).get("rdv", []) if x[4]), None)
    note(pose, "le bloc « %s » monte et se pose (0,3 s)" % (f"{nv[2]} · {nv[0]} · {nv[3]}" if nv else "Karim · 08:00 · Diagnostic freinage"), "", "")
    # sortie : de l'écran à la rue d'un seul travelling ; l'iPhone remonte, la bulle déjà là
    DS = 2.9                                            # v11 : recul plus lent (≈ 4,5 %/image au plus, référence 3,3)
    recul = sortie_c; recul_fin = recul + DS
    M["sortie"] = {"recul": r(recul), "recul_fin": r(recul_fin), "legende": 999, "porte": 999, "clochette": 999, "loquet": 999,
                   "vitre": r(recul + DS * dolly_u(1545, 1482.5, 650, 990, 0.3)), "plafonnier": r(recul_fin), "enseigne": 999, "rideau": 999}
    note(recul, "SORTIE : de l'écran à la rue par la porte (plateau)", f"{DS:.1f} s", "")
    flou = recul_fin - 0.2; tel = recul_fin + 0.3; bulle = tel     # v11 : 0,3 s de calme avant la montée de l'iPhone
    tsortie = tel + 0.7 + f["sms_tenue"]
    # déclinaisons (audit v1) : l'iPhone du SMS sort d'abord (0,8 s), le jour se lève ensuite sous le flou (0,55 → 0,95 s),
    # le monde redevient net quand le téléphone a quitté le cadre (0,8 → 1,2 s)
    net = tsortie + (0.15 if C.G else 0.8)
    M["tel"] = {"monte": 0.7, "descend": 0.8, "flou": r(flou), "tel": r(tel), "bulle": r(bulle), "approche": r(tel + 0.7),
                "recadre": 999, "recadre_d": 0.8, "legende_sortie": r(tel), "sortie": r(tsortie), "net": r(net),
                "toucher": 999, "page": 999, "etoile5": 999, "publier": 999, "cascade": 0.05}
    note(tel, "l'iPhone remonte, le SMS déjà affiché (jamais d'écran vide)", "0,7 s", "")
    note(tel + 0.7, "lecture : très lente poussée continue vers « %s »" % f.get("sms_date", "vendredi 18 décembre à 08:00"), f"{f['sms_tenue']:.1f} s", "4,5 à 5 s")
    legr = tsortie + (0.8 + 0.05 if C.G else f.get("lendemain_delai", 1.0)); plegr = plein(legr); res_s = plegr + T(mots(*f["matin"]))
    if not C.G:
        # déclinaisons (audit v1 : « porte fantôme ») : le lendemain en plein jour, boutique ouverte, lumières allumées
        # avec le jour (sous le flou) ; la porte NE BOUGE PAS, pas de clochette, personne n'est dessiné ; la phrase dit
        # un fait visible (« Le fauteuil est réservé. »), pas une arrivée ; lente poussée vers la boutique
        M["tel"]["jour"] = r(tsortie + 0.55)
        M["resultat"] = {"allume": r(tsortie), "legende": r(legr), "sortie": r(res_s), "phares": 999, "verrou": 999,
                         "rideau": 999, "rideau_fin": 999.5, "reglettes": 999, "lampe2": r(tsortie + 0.55),
                         "de": 0, "a": 0, "compte": 999, "compte_fin": 999, "mois": 999}
        note(tsortie + 0.55, "l'iPhone est sorti ; le jour se lève sous le flou, les lumières de la boutique avec lui", "0,4 s", "")
        note(legr, "« %s %s » ; en plein jour, boutique ouverte, porte immobile ; lente poussée" % tuple(f["matin"]), f"{res_s - plegr + 0.25:.2f} s", "0,25 s/mot + 0,6")
    else:
      M["resultat"] = {"allume": r(tsortie), "legende": r(legr), "sortie": r(res_s), "phares": r(legr + 0.25), "verrou": r(legr + 0.6),
                     "rideau": r(legr + 0.6), "rideau_fin": r(legr + 1.9), "reglettes": r(legr + 1.85), "lampe2": r(legr + 2.05),   # v11 : rideau 1,3 s
                     "de": 0, "a": 0, "compte": 999, "compte_fin": 999, "mois": 999}
      note(legr, "« %s %s » ; la voiture du client devant le rideau qui se lève" % tuple(f["matin"]), f"{res_s - plegr + 0.25:.2f} s", "")
    fp = res_s + f.get("fin_delai", 0.3); mot = fp + 0.67
    M["fin"] = {"pousse": r(fp), "pousse_fin": r(fp + 1.0), "eclat": r(fp + 0.32), "mot": r(mot), "ivoire": r(fp + 0.97),
                "sous": r(mot + 0.1), "prix": r(mot + 0.2), "site": r(mot + 0.3)}
    note(mot, "wordmark, « %s », « %s », « %s »" % (f["sous"], f["prix"], f["site"]), f"{f['fin_tenue']:.2f} s", "≥ 2,9 s lisibles")
    M["duree"] = r(mot + f["fin_tenue"])
    js = ("/* minutage UNIQUE (secondes) calculé par outils/minutage.py : lu par index.html ET par outils/son.py */\n"
          "window.MINUTAGE = /*JSON*/" + json.dumps(M, ensure_ascii=False, indent=1) + "/*FIN*/;\n")
    (C.FILM / "minutage.js").write_text(js)
    (C.FILM / "fiche.js").write_text("window.FICHE = " + json.dumps(f, ensure_ascii=False, indent=1) + ";\n")
    import base64   # audit série : captures de l'agenda en data URI (canvas lisible par la mention adaptative)
    cap = C.FILM / "assets" / "captures"
    du = lambda n: "data:image/png;base64," + base64.b64encode((cap / n).read_bytes()).decode()
    (C.FILM / "captures.js").write_text("window.CAPTURES = " + json.dumps({"avant": du("agenda-avant.png"), "apres": du("agenda-apres.png")}) + ";\n")
    C.FICHE.write_text(json.dumps(f, ensure_ascii=False, indent=1) + "\n")
    md = [f"# Minutage · {f['nom']} · assistante · {M['duree']:.2f} s", "",
          "Calculé par `outils/minutage.py` (durées lisibles PRÉVUES ; mesures réelles sur le MP4 dans CONTROLE.md).", "",
          "| Instant (s) | Ce qui entre | Durée lisible prévue | Règle |", "|---|---|---|---|"]
    md += [f"| {t:.2f} | {q} | {l} | {g} |" for t, q, l, g in L]
    (ICI / ("minutage.md" if C.G else f"minutage-{C.METIER}.md")).write_text("\n".join(md) + "\n")
    # la durée du film dans la composition (racine et pistes) suit le minutage
    h = C.FILM / "index.html"
    h.write_text(re.sub(r'data-duration="[0-9.]+"', f'data-duration="{M["duree"]}"', h.read_text()))
    print(json.dumps({"duree": M["duree"]}))


if __name__ == "__main__":
    main()
