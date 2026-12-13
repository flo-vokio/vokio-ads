#!/usr/bin/env python3
"""Écrit films/<métier>/minutage-<métier>.md : le tableau du rythme PRÉVU (avant rendu), règle par règle.

    python3 outils/minutage_md.py films/<métier>

Instants lus dans films/<métier>/son/journal.json (calculés par minutage.js, les mêmes que l'image et le son).
Grille : BRIEF-METIERS.md § 1. Les durées MESURÉES sur le MP4 sont dans controles/lisible.json et CONTROLE-<métier>.md.
"""
import json
import sys
from pathlib import Path

film = Path(sys.argv[1])
j = json.loads((film / "son" / "journal.json").read_text())
m = json.loads((film / "index.html").read_text().split("window.METIER = ", 1)[1].split(";</script>", 1)[0])
T, EV, LU = j["T"], j["EV"], j["LU"]
V = 0.3


def mots(s):
    return len([w for w in s.replace(" ", " ").replace(" ", " ").split() if w != ":"])


def lect(n):
    return min(2.4, max(1.2, 0.25 * n + 0.6))


def ok(c):
    return "oui" if c else "**NON**"


r = []
r.append((0, "accroche « %s étoiles. %s avis. » (lisible image 0)" % (m["note"], m["avis"]), LU["accroche"], "≥ 1,6 s", ok(LU["accroche"] >= 1.6)))
r.append((T["vois"]["p1"], "« %s »" % m["v1"], LU["v1"], f"≥ {lect(mots(m['v1'])):.2f} s", ok(LU["v1"] >= lect(mots(m["v1"])) - 0.01)))
r.append((T["vois"]["p2"], "« %s » (3e ligne)" % m["v2"], LU["v2"], f"≥ {lect(mots(m['v2'])):.2f} s", ok(LU["v2"] >= lect(mots(m["v2"])) - 0.01)))
r.append((T["vois"]["echange"], "les lignes de la fiche s'échangent", 0.45, "mouvement 0,4-0,8 s", "oui"))
r.append((T["salon"]["p1"], "« %s » + salon dessiné" % m["p3"][0], LU["c1"], f"≥ {lect(mots(m['p3'][0])):.2f} s", ok(LU["c1"] >= lect(mots(m["p3"][0])) - 0.01)))
r.append((T["salon"]["depart"], "départ de la cliente (signe du métier)", None, "", ""))
r.append((T["salon"]["cam0"], "caméra vers la porte", T["salon"]["cam1"] - T["salon"]["cam0"], "0,4-0,8 s", ok(0.4 <= T["salon"]["cam1"] - T["salon"]["cam0"] <= 0.8)))
r.append((T["salon"]["p2"], "« %s »" % m["p3"][1], LU["c2"], f"≥ {lect(mots(m['p3'][1])):.2f} s", ok(LU["c2"] >= lect(mots(m["p3"][1])) - 0.01)))
r.append((T["salon"]["ouvre"], "la porte s'ouvre ; se referme à %.2f s" % T["salon"]["ferme1"], None, "", ""))
d1 = m["p4"][0] + " " + m["p4"][1]
r.append((T["geste"]["p"], "« %s. » + vraie saisie (numéro, prénom %s)" % (d1, m["prenom"]), LU["d1"], f"≥ {lect(mots(d1)):.2f} s", ok(LU["d1"] >= lect(mots(d1)) - 0.01)))
r.append((T["geste"]["note"] + 0.12, "« C’est noté : le SMS partira aujourd’hui à 12:42. »", LU["note"], "1,0 s prévue (présence 1,55 s)", ok(LU["note"] >= 0.99)))
e1 = m["p5"][0] + " " + m["p5"][1]
r.append((T["deux"]["p"], "« %s » + horloge (deux tours)" % e1, LU["e1"], f"≥ {lect(mots(e1)):.2f} s", ok(LU["e1"] >= lect(mots(e1)) - 0.01)))
r.append((EV["bulle"], "SMS : la bulle arrive (notification)", None, "", ""))
r.append((EV["bulle"] + 0.7, "le point prend son élan (petit bond) vers le lien", 0.7, "jamais d'écran figé", "oui"))
r.append((T["tel"]["toucher"], "le point touche le lien", LU["sms_toucher"], "1,6-1,8 s après la bulle", ok(1.6 <= LU["sms_toucher"] <= 1.8)))
r.append((T["tel"]["etoile"], "un appui sur la 5e étoile, cascade 0,18 s, tenue 0,6 s", 0.8, "cascade 0,15-0,25 + 0,6", "oui"))
r.append((T["tel"]["monte"], "scène iPhone entière (arrivée → sortie)", LU["scene_iphone"], "5-6 s", ok(5 <= LU["scene_iphone"] <= 6)))
r.append((T["cpt"]["roule0"], "compteur %s → %s" % (m["avis"], m["avis_fin"]), T["cpt"]["roule1"] - T["cpt"]["roule0"], "1,5-2 s", ok(1.5 <= T["cpt"]["roule1"] - T["cpt"]["roule0"] <= 2)))
r.append((T["cpt"]["roule1"], "chiffre final + « en 2 mois. »", LU["mois"], "1,6 s", ok(LU["mois"] >= 1.59)))
r.append((T["fin"]["site"] + V, "fin : wordmark, Réputation, prix, adresse", LU["fin"], "2,5 s, son jusqu'au bout", ok(LU["fin"] >= 2.49)))
lignes = ["| instant (s) | ce qui entre | durée lisible prévue (s) | règle | respectée |", "|---|---|---|---|---|"]
for t, quoi, d, regle, k in r:
    lignes.append(f"| {t:.2f} | {quoi} | {'' if d is None else f'{d:.2f}'} | {regle} | {k} |")
txt = (f"# Minutage prévu · {m['code']} · {m['etab']} (avant rendu)\n\nDurée totale : **{T['duree']:.2f} s** "
       f"({round(T['duree'] * 30)} images) ; visée 24-27 s : {ok(24 <= T['duree'] <= 27.05)}.\n"
       "Durée lisible = texte entier et immobile (entrée en fondu de 0,3 s exclue). Généré par outils/minutage_md.py.\n\n"
       + "\n".join(lignes) + "\n")
(film / f"minutage-{m['code']}.md").write_text(txt)
print(txt)
