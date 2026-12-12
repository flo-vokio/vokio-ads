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
RESOLUTION, FIN_PISTE = PHASE + 40 * 0.625, 33.75          # temps 40 de lit-1 : la « résolution » ; fin utile de la piste


def mots(lignes):
    return len([m for l in lignes for m in l.split() if re.search(r"\w", m)])


def tenue(lignes):
    return min(2.4, max(1.2, 0.25 * mots(lignes) + 0.6))


def virgule(x):
    return f"{x:.1f}".replace(".", ",")


def minutage(F):
    r = lambda x: round(x, 3)
    M, lignes = {}, []

    def note(t, quoi, lisible="", regle=""):
        lignes.append((r(t), quoi, lisible, regle))

    acc = [f"{virgule(F['note'])} étoiles.", f"{F['avis']} avis."]
    h0 = max(1.6, tenue(acc))
    note(0, "accroche « " + " ".join(acc) + " » + plan serré sur " + F["nom"], f"{h0:.2f} s".replace(".", ","), "lisible image 0, ≥ 1,6 s")
    t = h0
    hv = tenue(F["concurrent_phrase"])
    M["voisine"] = dict(legende=r(t), camera=r(t - 0.1), stamp=r(t + 0.35), nom=r(t + 0.45))
    note(t, "« " + " ".join(F["concurrent_phrase"]) + " » ; caméra large (0,6 s) ; " + F["concurrent"] + " s'imprime à +0,35 s",
         f"{hv:.2f} s".replace(".", ","), f"{mots(F['concurrent_phrase'])} mots → 0,25 × n + 0,6")
    t += hv
    hd = tenue(["Devinez qui", "on choisit."])
    M["devinez"] = dict(legende=r(t), passants=[r(t - 0.55 + 0.2 * k) for k in range(6)], marche=1.3)
    note(t, "« Devinez qui on choisit. » ; six passants entrent chez " + F["concurrent"], f"{hd:.2f} s".replace(".", ","), "4 mots")
    t += hd
    (rav, oub) = F["ravies"]
    hr, ho = tenue(rav), tenue(oub)
    M["ravies"] = dict(legende=r(t), camera=r(t - 0.1), sorties=[r(t + 0.3), r(t + 0.95)], marche=2.2)
    note(t, "« " + " ".join(rav) + " » ; caméra sur " + F["nom"] + " ; deux " + ("clientes" if "clientes" in rav[0] else "clients") +
         " sortent et s'en vont", f"{hr:.2f} s".replace(".", ","), f"{mots(rav)} mots")
    t += hr
    M["oublient"] = dict(legende=r(t))
    note(t, "« " + " ".join(oub) + " »", f"{ho:.2f} s".replace(".", ","), f"{mots(oub)} mots")
    t += ho
    n = len(F["prenom"])
    g = dict(coupe=r(t), camera=r(t - 0.1), carte=r(t + 0.1), numero=r(t + 0.35), pas=0.045)
    g["prenom"] = r(g["numero"] + 13 * g["pas"] + 0.15)
    g["pas_prenom"] = 0.07
    g["bouton"] = r(g["prenom"] + (n - 1) * 0.07 + 0.12)
    g["pleine"] = g["bouton"]
    g["presse"] = r(g["bouton"] + 0.25)
    g["note"] = r(g["presse"] + 0.15)
    M["geste"] = g
    note(t, "« " + " ".join(F["geste"]) + " » ; vraie carte de saisie posée sur le plan (" + F["nom"] + " dessous)",
         f"{g['note'] + 1.2 - t:.2f} s (titre)".replace(".", ","), "titre ≥ " + f"{tenue(F['geste']):.2f} s".replace(".", ","))
    note(g["numero"], "06 39 98 41 78, un chiffre toutes les 0,045 s", "", "")
    note(g["prenom"], f"« {F['prenom']} », une lettre toutes les 0,07 s (le champ prénom s'ouvre à la 1re lettre)", "", "jamais « Julie »")
    note(g["presse"], "bouton « Demander un avis » enfoncé (clic)", "", "")
    note(g["note"], "champs remplis + « C’est noté : le SMS partira aujourd’hui à 12:42. »", "1,20 s", "« C’est noté » 1,2 s")
    t = g["note"] + 1.2
    h = dict(coupe=r(t), camera=r(t - 0.05), porte=r(t + 0.15), marche=[r(t + 0.25), r(t + 1.25)], tourne=[r(t + 0.2), r(t + 1.1)],
             passants=[r(t + 0.05 + 0.2 * k) for k in range(4)])
    M["heures"] = h
    note(t, "« " + " ".join(F["heures"]) + " » ; " + F["prenom"] + " sort ; horloge 10:42 → 12:42 sur le plan ; passants pressés",
         "jusqu'à la sortie de l'iPhone", f"{mots(F['heures'])} mots → {tenue(F['heures']):.2f} s minimum".replace(".", ","))
    s = dict(tel=r(t + 1.2))
    s["bulle"] = r(s["tel"] + 0.6)
    s["approche"] = r(s["bulle"] + 1.2)
    s["toucher"] = r(s["bulle"] + 2.35)
    s["safari"] = r(s["toucher"] + 0.3)
    s["etoiles"] = r(s["safari"] + 0.5)
    s["sortie"] = r(s["etoiles"] + 0.38 + 0.62)                     # 5e étoile pleine (mesurée) à +0,36 s, tenue 0,62 s
    M["sms"] = s
    note(s["tel"], "le vrai iPhone monte (0,6 s) par-dessus l'horloge", "", "scène iPhone 5 à 6 s")
    note(s["bulle"], "bulle du SMS + notification", "2,35 s jusqu'au toucher", "doigt dès 1,2 s, toucher 2,2-2,5 s")
    note(s["approche"], "le doigt approche du lien (ombre douce)", "", "aucune attente immobile")
    note(s["toucher"], "toucher sur le lien ; Safari à +0,3 s", "", "")
    note(s["etoiles"], "un appui sur la 5e étoile, cascade 0,16 s (5e pleine à +0,36 s mesurés), « Publier » bleu", "0,62 s tenues après la 5e", "cascade 0,15-0,25 s, tenue 0,6 s")
    note(s["sortie"], "l'iPhone redescend (0,45 s)", "", "")
    t = s["sortie"] + 0.45
    mo = dict(coupe=r(t), compte=[r(t + 0.2), r(t + 2.0)], passants=[r(t + 0.15 + 0.25 * k) for k in range(6)], marche=1.4)
    M["mois"] = mo
    note(t, f"plan serré (comme l'accroche) ; « {virgule(F['note'])} étoiles. {F['avis']} avis. » ; cercle pointillé = taille d'avant", "", "")
    note(mo["compte"][0], f"le compteur monte {F['avis']} → {F['final_avis']} (accélère puis ralentit) ; l'épingle grossit ; des passants entrent",
         "1,80 s", "1,5 à 2 s")
    fin_note = round((F["note"] * F["avis"] + 5 * (F["final_avis"] - F["avis"])) / F["final_avis"], 1)
    note(mo["compte"][1], f"« {virgule(fin_note)} étoiles. {F['final_avis']} avis. » + « en 2 mois. »", "1,60 s", "≥ 1,6 s")
    t = mo["compte"][1] + 1.6
    fi = dict(coupe=r(t), vol=0.3, mot=r(t + 0.2), sous=r(t + 0.35), prix=r(t + 0.55))
    M["fin"] = fi
    duree = r(fi["prix"] + 2.6)
    note(t, "tout s'efface sauf l'épingle, qui vole (0,3 s) jusqu'au point du ı", "", "")
    note(fi["mot"], "« Vokıo » ; « Réputation » à +0,15 s", "", "")
    note(fi["prix"], "« Dès 19,99 € par mois » + « vokio.fr/avis »", "2,60 s", "≥ 2,5 s, son jusqu'au bout")
    note(duree, "fin", "", "")
    M["duree"] = duree
    o = min(RESOLUTION - s["etoiles"], FIN_PISTE - duree)
    M["musique"] = dict(piste=str(PISTE), bpm=96, phase=PHASE, decalage=round(max(0.0, o), 3),
                        creux=[[g["numero"] - 0.1, g["presse"] + 0.1], [mo["compte"][0] - 0.05, mo["compte"][1] + 0.1]])
    # titres : de / à (bascules nettes)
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
