#!/usr/bin/env python3
"""Écrit films/<métier>/CONTROLE-<métier>.md : auto-audit du film, avec les durées lisibles MESURÉES sur le MP4.

    python3 outils/controle_md.py <métier>

Lit controles/mesures.json (outils/produire.py), le journal et les notes d'audit visuel du métier (NOTES ci-dessous,
écrites après avoir regardé les images une à une : planche, zones, bandes de transitions).
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI / "outils"))
from notes_audit import NOTES, APRES, APRES_COMMUN, CONTRE, CONTRE_COMMUN  # noqa: E402

code = sys.argv[1]
film = ICI / "films" / code
me = json.loads((film / "controles" / "mesures.json").read_text())
m = json.loads((film / "index.html").read_text().split("window.METIER = ", 1)[1].split(";</script>", 1)[0])
L = me["lisible"]


def mots(s):
    return len([w for w in s.replace(" ", " ").replace(" ", " ").split() if w != ":"])


def lect(n):
    return min(2.4, max(1.2, 0.25 * n + 0.6))


def ok(c):
    return "oui" if c else "**NON**"


d1 = m["p4"][0] + " " + m["p4"][1] + "."
e1 = m["p5"][0] + " " + m["p5"][1]
lignes = [
    ("Accroche « %s étoiles. %s avis. »" % (m["note"], m["avis"]), L["accroche"], 1.6, "≥ 1,6 s, lisible image 0"),
    ("« %s »" % m["v1"], L["v1 (concurrent)"], lect(mots(m["v1"])), "0,25 s/mot + 0,6"),
    ("« %s »" % m["v2"], L["v2 (Devinez…)"], lect(mots(m["v2"])), "0,25 s/mot + 0,6"),
    ("« %s »" % m["p3"][0], L["c1"], lect(mots(m["p3"][0])), "0,25 s/mot + 0,6"),
    ("« %s »" % m["p3"][1], L["c2"], lect(mots(m["p3"][1])), "0,25 s/mot + 0,6"),
    ("« %s »" % d1, L["d1"], lect(mots(d1)), "0,25 s/mot + 0,6"),
    ("« C’est noté : le SMS partira aujourd’hui à 12:42. »", L["C’est noté"], 1.05, "≥ 1,05 s lue (contre-audit : −0,45 s de présence)"),
    ("« %s »" % e1, L["e1"], lect(mots(e1)), "0,25 s/mot + 0,6"),
    ("SMS : arrivée de la bulle → le point touche le lien", L["SMS : arrivée de la bulle → toucher du lien"], 1.6, "1,6-1,8 s"),
    ("Chiffre final %s" % m["avis_fin"], L["chiffre final"], 1.6, "1,6 s"),
    ("« en 2 mois. »", L["en 2 mois."], 1.55, "1,6 s (entrée en fondu comprise : 1,55 lisible)"),
    ("Prix + adresse (fin)", L["prix + adresse"], 2.5, "2,5 s, son jusqu'au bout"),
]
tab = ["| texte | lisible mesuré sur le MP4 (s) | minimum (s) | règle | respectée |", "|---|---|---|---|---|"]
for nom, mes, mini, regle in lignes:
    tab.append(f"| {nom} | {mes:.2f} | {mini:.2f} | {regle} | {ok(mes >= mini - 0.04)} |")
P = me["prevu"]
N = NOTES.get(code, {})
txt = f"""# Auto-audit · « Le point solaire » · {code} ({m['etab']})

Film : `/root/vokio-uploads/videos/style-metiers/point-solaire/{code}.mp4` · planche `{code}-planche.png`.
**Durée : {me['duree']:.2f} s** ({round(me['duree'] * 30)} images ; visée 24-27 s : {ok(24 <= me['duree'] <= 27.05)}).
Minutage prévu (avant rendu) : `minutage-{code}.md`. Preuves : `controles/` (zones-1/2 : une image toutes les 0,5 s avec
la zone sûre en rouge ; lisible.json ; mesures.json ; bandes de transitions `transition-*.png`).

## Durées lisibles, mesurées sur le MP4

Méthode (`outils/lisible.py`) : images lues une à une ; dans la zone de chaque texte, point orange masqué, on cherche la
plus longue suite d'images IMMOBILES (écart < 0,8 niveau d'une image à l'autre) qui porte le texte entier.

{chr(10).join(tab)}

Phrases au-delà du maximum de 2,4 s : « {m['p3'][0]} » ({L['c1']:.2f} s, la 2e ligne la rejoint et le salon bouge :
la cliente part, la caméra glisse), « {m['p4'][0]} … » ({L['d1']:.2f} s, pendant la vraie saisie puis « C’est noté »),
« {m['p5'][0]} … » ({L['e1']:.2f} s, au-dessus de l'horloge puis de l'iPhone), « {m['v1']} » ({L['v1 (concurrent)']:.2f} s,
la 3e ligne et l'échange des fiches arrivent) : la phrase y sert de légende à une image qui change, jamais d'attente.
{"La durée dépasse 27 s de " + format(me['duree'] - 27, '.2f') + " s (prénom de " + str(len(m['prenom'])) + " lettres, saisie plus longue)." if me['duree'] > 27.05 else ""}

Scène iPhone entière (arrivée → sortie) : {P['scene_iphone']:.2f} s (5-6 s : {ok(5 <= P['scene_iphone'] <= 6)}). Le point
prend son élan 0,7 s après l'arrivée de la bulle (un petit bond : l'écran n'est jamais figé) et touche le lien
{P['sms_toucher']:.2f} s après l'arrivée (règle 1,6-1,8 s : {ok(1.6 <= P['sms_toucher'] <= 1.8)}).

Plus longue suite d'images immobiles du film (mesurée sur tout le MP4) : **{me['immobile_max']['duree']:.2f} s**, finie à
{me['immobile_max']['fin']:.2f} s (règle ≤ 1,5 s : {ok(me['immobile_max']['duree'] <= 1.5)}). La fin vit : le point
fait encore un petit bond sur le ı 1,1 s après l'apparition de l'adresse ; son (signature, musique) jusqu'à la dernière image. Une seule étoile touchée (la 5e), cascade 0,18 s, tenue 0,6 s, sortie.

## Contrôles

- Images vides ou flash (`flashs.py`) : {me['flashs'].split(':', 1)[-1].strip()}.
- Sonie : **{me['lufs']} LUFS**, crête vraie **{me['crete_dbtp']} dBTP** (visé -14 / ≤ -1).
- Zone sûre x 100-940, y 270-1248 : `controles/zones-1.png`, `zones-2.png` (une image toutes les 0,5 s).
- Mention « Établissements fictifs · captures réelles de app.vokio.fr » pendant tout le film, effacée sous l'iPhone.
- Prénom saisi « {m['prenom']} » (jamais « Julie » : le texte d'exemple du champ vide est effacé par outils/prenom.py,
  et la carte part avant de se vider après l'envoi), numéro 06 39 98 41 78
  (tranche ARCEP réservée à la fiction). SMS exact du brief, expéditeur « Vokio ». Page d'avis : gabarit inchangé.
- Note finale affichée {m['note_fin']} (nouveaux avis à 5 étoiles : vérifié par le calcul dans metiers/{code}.json).

## Grille « ça fait IA ? »

{N.get('grille', '(à compléter)')}

## Après audit (audit indépendant de la série, 13/12)

{APRES_COMMUN}

Propre à ce film : {APRES.get(code, "")}

## Après contre-audit (13/12)

{CONTRE_COMMUN}

Propre à ce film : {CONTRE.get(code, "")}

## Ce qui reste faible

{N.get('faible', '(à compléter)')}

**Note : {N.get('note', '?')}/10.**
"""
(film / f"CONTROLE-{code}.md").write_text(txt)
print(txt)
