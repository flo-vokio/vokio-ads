#!/usr/bin/env python3
"""Série « C · Le quartier » : d'une fiche métier à un dossier de rendu HyperFrames (12/12/2026).

    python3 outils/decliner.py <métier>        → /dev/shm/quartier-<métier>/ (jetable) + metiers/<métier>.minutage.json
                                                 + metiers/minutage-<métier>.md (tableau de rythme, AVANT le rendu)

Le minutage est CALCULÉ par la grille de rythme de BRIEF-METIERS.md (le spectateur ne doit jamais attendre, ni courir) :
  phrase seule immobile 0,25 s par mot + 0,6 s (1,2 à 2,4 s) ; accroche ≥ 1,6 s ; SMS : le doigt part 1,2 s après la
  bulle et touche à 2,35 s ; étoiles : un appui sur la 5e, cascade 0,2 s, tenue 0,6 s ; « C’est noté » 1,2 s ; caméra
  posée en 0,6 s environ ; compteur 1,8 s puis chiffre final + « en 2 mois. » tenus 1,6 s ; fin lisible 2,5 s.
Les textes viennent de metiers/<métier>.json ; la planche de saisie de outils/saisie.py <prénom>.
"""
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
REP = Path("/opt/vokio-ads/videos/reputation")
PISTE, PHASE = REP / "ticket/son/lit-1.wav", 0.011
RESOLUTION, FIN_PISTE = PHASE + 40 * 0.625, 32.3           # temps 40 de lit-1 : la « résolution » ; fin encore sonore de la piste (l'accord ne s'éteint pas avant la dernière image)


def mots(lignes):
    return len([m for l in lignes for m in l.split() if re.search(r"\w", m)])


def tenue(lignes):
    return min(2.4, max(1.2, 0.25 * mots(lignes) + 0.6))


def virgule(x):
    return f"{x:.1f}".replace(".", ",")


def minutage(F):
    """Grille de rythme de BRIEF-METIERS.md, redistribuée après l'audit du 13/12 (décision du coordinateur) : accroche 2,0 s ;
    la caméra bouge 0,6 s AVANT chaque changement de titre (le titre bascule quand elle est posée) ; « Devinez » 2,2 s, le
    dernier passant entré au moins 0,5 s avant le départ de la caméra ; « ravies » 1,9 s (caméra posée avant la 1re
    sortie) ; « oublient » 1,5 s ; doigt à bulle + 0,8 s, appui à + 1,7 s (règle de série du 13/12) ; l'iPhone sort entièrement avant la coupe ;
    chiffre final tenu 2,2 s ; vol de l'épingle 0,45 s ; prix puis adresse, 2,5 s lisibles, son jusqu'à la dernière image."""
    r = lambda x: round(x, 3)
    C = 0.6                                                            # durée d'un mouvement de caméra (ressort posé)
    M, lignes = {}, []

    def note(t, quoi, lisible="", regle=""):
        lignes.append((r(t), quoi, lisible, regle))

    acc = [f"{virgule(F['note'])} étoiles.", f"{F['avis']} avis."]
    h0 = 2.0
    note(0, "accroche « " + " ".join(acc) + " » + plan serré, pictogramme du métier dans l'épingle, son du métier", "2,00 s", "≥ 1,6 s (2,0 : arrêter le pouce)")
    t = h0
    hv = tenue(F["concurrent_phrase"])
    M["voisine"] = dict(legende=r(t), camera=r(t - C), stamp=r(t + 0.15), nom=r(t + 0.25), passants=[r(t - 0.4), r(t + 0.3)])
    note(t - C, "la caméra recule (0,6 s) : le titre bascule quand elle est posée", "", "caméra 0,4-0,8 s, pas sur le titre")
    note(t, "« " + " ".join(F["concurrent_phrase"]) + " » ; " + F["concurrent"] + " s'imprime à +0,15 s",
         f"{hv:.2f} s".replace(".", ","), f"{mots(F['concurrent_phrase'])} mots → 0,25 × n + 0,6")
    t += hv
    hd = 2.2
    # six passants : entrés avant devinez + 2,2 - 0,6 (départ caméra) - 0,5 (la chute porte)
    # contre-audit du 13/12 : les passants entrent PENDANT « Devinez » (ils partent hors champ juste avant la question),
    # le dernier juste avant le départ de la caméra : le plan ne reste pas immobile
    fin_gag = t + hd - C - 0.15
    marche = 1.25
    M["devinez"] = dict(legende=r(t), passants=[r(t - 0.3 + 0.12 * k) for k in range(6)], marche=marche, fin_gag=r(fin_gag))
    note(t, "« Devinez qui on choisit. » ; les passants entrent chez " + F["concurrent"] + f" pendant la question (le dernier au plus tard à {fin_gag:.2f} s)".replace(".", ","),
         "2,20 s", "gag pendant la question, fini avant la caméra")
    t += hd
    (rav, oub) = F["ravies"]
    hr, ho = 1.9, 1.5
    M["ravies"] = dict(legende=r(t), camera=r(t - C), sorties=[r(t + 0.25), r(t + 0.85)], marche=2.0)
    note(t, "« " + " ".join(rav) + " » ; caméra déjà posée sur " + F["nom"] + " ; deux " + ("clientes" if "clientes" in rav[0] else "clients") +
         " sortent (son de sortie du métier)", "1,90 s", "répartition de l'audit")
    t += hr
    M["oublient"] = dict(legende=r(t))
    note(t, "« " + " ".join(oub) + " » (les clients s'éloignent encore)", "1,50 s", "répartition de l'audit")
    t += ho
    n = len(F["prenom"])
    g = dict(coupe=r(t), camera=r(t - C))
    g["carte"] = g["numero"] = r(t + 0.15)                                 # la carte arrive opaque avec le premier chiffre
    g["pas"] = 0.045
    g["prenom"] = r(g["numero"] + 13 * g["pas"] + 0.15)
    g["pas_prenom"] = 0.07
    g["bouton"] = r(g["prenom"] + (n - 1) * 0.07 + 0.12)
    g["pleine"] = g["bouton"]
    g["presse"] = r(g["bouton"] + 0.25)
    g["note"] = r(g["presse"] + 0.15)
    M["geste"] = g
    note(t, "« " + " ".join(F["geste"]) + " » ; la vraie carte de saisie arrive opaque avec le premier chiffre, " + F["nom"] + " dessous",
         f"{g['note'] + 1.2 - t:.2f} s (titre)".replace(".", ","), "titre ≥ " + f"{tenue(F['geste']):.2f} s".replace(".", ","))
    note(g["prenom"], f"« {F['prenom']} », une lettre toutes les 0,07 s", "", "jamais « Julie »")
    note(g["note"], "champs remplis + « C’est noté : le SMS partira aujourd’hui à 12:42. »", "1,20 s", "« C’est noté » 1,2 s")
    t = g["note"] + 1.2
    h = dict(coupe=r(t), camera=r(t - C), porte=r(t + 0.1), marche=[r(t + 0.2), r(t + 1.1)], tourne=[r(t + 0.15), r(t + 1.05)],
             passants=[r(t + 0.05 + 0.2 * k) for k in range(4)])
    M["heures"] = h
    note(t, "« " + " ".join(F["heures"]) + " » ; " + F["prenom"] + " sort ; horloge 10:42 → 12:42 ; passants pressés",
         "jusqu'à la sortie de l'iPhone", f"{mots(F['heures'])} mots → {tenue(F['heures']):.2f} s minimum".replace(".", ","))
    s = dict(tel=r(t + 1.15))
    s["bulle"] = r(s["tel"] + 0.6)
    s["approche"] = r(s["bulle"] + 0.8)
    s["toucher"] = r(s["bulle"] + 1.7)                                 # règle de série (13/12) : appui 1,6 à 1,8 s après la bulle
    s["safari"] = r(s["toucher"] + 0.3)
    s["etoiles"] = r(s["safari"] + 0.5)
    s["sortie"] = r(s["etoiles"] + 0.38 + 0.62)
    M["sms"] = s
    note(s["tel"], "le vrai iPhone monte (0,6 s) par-dessus l'horloge", "", "scène iPhone 5 à 6 s")
    note(s["bulle"], "bulle du SMS + notification ; l'iPhone pousse lentement vers la bulle", "1,70 s jusqu'au toucher", "appui 1,6-1,8 s après la bulle")
    note(s["approche"], "le doigt part (disque gris net qui se resserre)", "", "doigt en mouvement dès 0,8 s, jamais d'écran figé")
    note(s["toucher"], "toucher sur le lien ; Safari à +0,3 s", "", "")
    note(s["etoiles"], "un appui sur la 5e étoile, cascade 0,16 s, « Publier » bleu", "0,62 s tenues après la 5e", "cascade 0,15-0,25 s, tenue 0,6 s")
    note(s["sortie"], "l'iPhone redescend et sort ENTIÈREMENT (0,45 s) avant la coupe", "", "pas de coupe en plein mouvement")
    t = s["sortie"] + 0.5
    mo = dict(coupe=r(t), compte=[r(t + 0.15), r(t + 1.85)], passants=[r(t + 0.1 + 0.28 * k) for k in range(6)], marche=1.4)
    M["mois"] = mo
    note(t, f"plan serré (comme l'accroche) ; « {virgule(F['note'])} étoiles. {F['avis']} avis. » ; cercle pointillé = taille d'avant", "", "")
    note(mo["compte"][0], f"le compteur monte {F['avis']} → {F['final_avis']} (accélère puis ralentit) ; l'épingle grossit ; des passants entrent",
         "1,70 s", "1,5 à 2 s")
    fin_note = round((F["note"] * F["avis"] + 5 * (F["final_avis"] - F["avis"])) / F["final_avis"], 1)
    note(mo["compte"][1], f"« {virgule(fin_note)} étoiles. {F['final_avis']} avis. » + « en 2 mois. »", "2,20 s", "chute ≥ 2 s")
    t = mo["compte"][1] + 2.2
    fi = dict(coupe=r(t), vol=0.45, mot=r(t + 0.3), sous=r(t + 0.6), prix=r(t + 0.85), site=r(t + 1.1))
    M["fin"] = fi
    duree = r(fi["prix"] + 2.6)
    note(t, "tout s'efface sauf l'épingle, qui vole (0,45 s, en arc) jusqu'au point du ı", "", "")
    note(fi["mot"], "« Vokıo » ; « Réputation » à +0,3 s", "", "")
    note(fi["prix"], "« Dès 19,99 € par mois », puis « vokio.fr/avis » à +0,25 s ; le bloc remonte doucement jusqu'à la fin", "2,60 s", "≥ 2,5 s, fin vivante, son jusqu'au bout")
    note(duree, "fin", "", "")
    M["duree"] = duree
    o = min(RESOLUTION - s["etoiles"], FIN_PISTE - duree)
    M["musique"] = dict(piste=str(PISTE), bpm=96, phase=PHASE, decalage=round(max(0.0, o), 3),
                        creux=[[g["numero"] - 0.1, g["presse"] + 0.1], [mo["compte"][0] - 0.05, mo["compte"][1] + 0.1]])
    T = [dict(de=0, a=M["voisine"]["legende"], cls="grand", lignes=acc),
         dict(de=M["voisine"]["legende"], a=M["devinez"]["legende"], cls="moyen", lignes=F["concurrent_phrase"]),
         dict(de=M["devinez"]["legende"], a=M["ravies"]["legende"], cls="moyen", lignes=["Devinez qui", "on choisit."]),
         dict(de=M["ravies"]["legende"], a=M["oublient"]["legende"], cls="moyen", lignes=rav),
         dict(de=M["oublient"]["legende"], a=g["coupe"], cls="moyen", lignes=oub),
         dict(de=g["coupe"], a=h["coupe"], cls="moyen", lignes=F["geste"]),
         dict(de=h["coupe"], a=mo["coupe"], cls="moyen", lignes=F["heures"]),
         dict(de=mo["coupe"], a=fi["coupe"], cls="grand", resultat=True, ital="en 2 mois.",
              lignes=[f"<span id='note'>{virgule(F['note'])}</span> étoiles.", f"<span id='compte'>{F['avis']}</span> avis."])]
    M["titres"] = T
    return M, lignes


def construire(metier):
    F = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    M, lignes = minutage(F)
    (ICI / "metiers" / f"{metier}.minutage.json").write_text(json.dumps(M, ensure_ascii=False, indent=1))
    md = [f"# Minutage · {metier} ({F['nom']}) · {M['duree']:.2f} s".replace(".", ","), "",
          "Calculé par `outils/decliner.py` avec la grille de rythme de BRIEF-METIERS.md, AVANT le rendu.", "",
          "| Instant (s) | Ce qui entre | Durée lisible | Règle |", "|---|---|---|---|"]
    md += [f"| {t:.2f} | {q} | {l} | {g} |".replace(f"{t:.2f}", f"{t:.2f}".replace(".", ","), 1) for t, q, l, g in lignes]
    (ICI / "metiers" / f"minutage-{metier}.md").write_text("\n".join(md) + "\n")
    d = Path(f"/dev/shm/quartier-{metier}")
    if d.exists():
        shutil.rmtree(d)
    (d / "assets" / "fonts").mkdir(parents=True)
    for f in (ICI / "assets" / "fonts").glob("*.woff2"):
        shutil.copy(f, d / "assets" / "fonts" / f.name)
    shutil.copy(ICI / "assets" / "gsap.min.js", d / "assets")
    shutil.copy(ICI / "assets" / "grain.png", d / "assets")
    slug = unicodedata.normalize("NFKD", F["prenom"]).encode("ascii", "ignore").decode().lower()
    planche = ICI / "assets" / "captures" / f"saisie-planche-{slug}.png"
    assert planche.exists(), f"planche absente : lancer outils/saisie.py {F['prenom']}"
    shutil.copy(planche, d / "assets" / "planche.png")
    html = (ICI / "modele.html").read_text()
    s = M["sms"]
    html = (html.replace("{{METIER}}", metier).replace("{{DUREE}}", f"{M['duree']}")
            .replace("{{TEL_DEBUT}}", f"{s['tel'] - 0.1:.3f}").replace("{{TEL_DUREE}}", f"{s['sortie'] + 0.5 - s['tel'] + 0.1:.3f}"))
    assert "{{" not in html
    (d / "index.html").write_text(html)
    (d / "fiche.js").write_text("window.FICHE = " + json.dumps(F, ensure_ascii=False) + ";\n")
    (d / "minutage.js").write_text("window.M = " + json.dumps(M, ensure_ascii=False) + ";\n")
    return d, M


if __name__ == "__main__":
    d, M = construire(sys.argv[1])
    print(d, M["duree"], "s")
