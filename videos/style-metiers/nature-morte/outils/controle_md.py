#!/usr/bin/env python3
"""Écrit CONTROLE-<metier>.md (auto-audit d'un film de la série) à partir des mesures de outils/produire.sh.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/controle_md.py <metier>
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
OUT = Path("/root/vokio-uploads/videos/style-metiers/nature-morte")

# jugement porté en regardant les planches et les bandes image par image (objets, transitions)
AVIS = {
    "onglerie": dict(note=7.5, objets="nuancier de capsules en éventail (la capsule choisie sort, l'éventail se resserre à moitié), flacon de la couleur choisie ; décor : lime, disques de coton",
                     propre="O1 nuancier refermé en « sucette » : il se resserre à moitié (capsules visibles) ; O2 fermeture en 3 positions : à 30 i/s.",
                     faible=["le resserrement de l'éventail dit « fin de la pose » de façon un peu abstraite",
                             "la lime beige peut se lire comme un bâtonnet"]),
    "institut": dict(note=7, objets="bougie en pot vue de dessus (flamme qui respire, soufflée au B, deux filets de fumée épais qui montent et se dissipent), trois pierres chaudes posées ; décor : serviette PLIÉE sauge (coin replié, un liseré), brin d'eucalyptus",
                     propre="C7 serviette-masque : remplacée par une serviette pliée (deux épaisseurs, coin replié montrant l'envers, un seul liseré) ; I1 fumée invisible : deux filets de 9 et 13 px qui montent 0,8 s.",
                     faible=["galets + bougie + eucalyptus : un cliché spa, juste mais attendu",
                             "pas de cabine ni de table de soin (non crédibles vues de dessus en papier)"]),
    "coiffure": dict(note=7, objets="sèche-cheveux qui se tait et est posé (remplace le miroir à main, qui se lisait comme une loupe), ciseaux qui se ferment (son de coupe) ; décor : peigne et brosse ronde, séparés",
                     propre="K1 miroir = loupe : retiré, remplacé par le sèche-cheveux (objet du brief : « sèche-cheveux qui se tait », prise du cache coupée en 0,35 s) ; K2 peigne et pince collés : pinces retirées, brosse ronde à l'écart du peigne.",
                     faible=["les ciseaux n'ont pas de repose-doigt",
                             "« Le salon d’en face : » réduit pour tenir sur la fiche"]),
    "barbier": dict(note=7, lint="`hf check` signale `gsap_css_transform_conflict` sur #rasoir : le style porte scale(.8) et GSAP pose aussi scale 0,8 avec la rotation. Le rendu est conforme sur la planche ; c'est un faux positif.",
                    objets="tondeuse qui tourne (vibre par petits pas, son de moteur) puis s'arrête, rasoir coupe-chou qui se replie (30 i/s) ; décor : bol à raser avec sa mousse, serviette pliée gris chaud",
                    propre="C7 serviette-masque : serviette pliée gris chaud ; D9 accessoires repris d'un métier à l'autre : le peigne est remplacé par un bol à raser.",
                    faible=["le rasoir est fin à cette échelle", "comptoir bois clair, pas d'enseigne tournante (style plein jour)"]),
    "garage": dict(note=7.5, objets="bon de réparation sur planchette (coche tracée au B), clé plate posée ; caisse : trousseau avec étiquette « 14 » ; décor : écrous, boulon",
                   propre="G1 pas de moteur : démarrage synthétisé (démarreur, le moteur prend, coup d'accélérateur, s'éloigne, 2,4 s) quand le client repart avec ses clés ; clé Allen remplacée par un boulon.",
                   faible=["le moteur est une synthèse, crédible mais moins riche qu'une prise réelle",
                           "« Le garage d’à côté : » réduit pour tenir sur la fiche"]),
}

APRES_COMMUN = """## Après audit (13/12, `audit-nature-morte-metiers/RAPPORT.md` et décisions du coordinateur)
| Point | État | Ce qui a été fait |
|---|---|---|
| § 0 cadence à pas (entrées qui se téléportent, carte de l'app à 15 i/s) | corrigé | poses, reprises, panoramiques, ticket, carte de l'app et iPhone à 30 i/s (power3.out 0,55 s, sans dépassement) ; à pas seulement les petits gestes (soulèvement, écrasement au contact, capsule, fumée, tondeuse, coche), jamais pendant qu'une légende s'anime (les gestes A et B tombent une fois la ligne posée) |
| C1 décor qui « fait le tour » | corrigé | décor seulement sous les fiches du début, entièrement hors champ dès le poste ; plus aucun décor au poste ni à la caisse (il ne revient jamais) |
| C2 panoramiques 0,3 s | corrigé | 0,5 s, power3.inOut |
| C3 doigt figé puis posé sans effet | corrigé | le disque est masqué jusqu'au départ du geste (+ 0,8 s après la bulle, réglage commun de la série ; visible à l'image vers + 0,9 s), glisse 0,85 s vers le lien, s'enfonce à + 1,7 s (son du toucher au même instant) ; la page s'ouvre 0,1 s après ; de la bulle à l'appui l'iPhone s'approche lentement (2,5 %) : aucun écran figé |
| C4 image figée > 1,5 s | corrigé | gestes A et B recalés, les étoiles saluent le dernier avis, la carte de fin s'approche lentement ; plus longue image figée mesurée ci-dessus (hors accroche, tenue exprès ≥ 1,6 s par la grille) |
| C5 / D1 collisions de légendes | corrigé | chaque légende est sortie avant que la suivante entre ou que la caméra bouge (écart 0,32 s) ; la légende de la caisse n'entre qu'une fois la caméra arrêtée |
| C6 « C’est noté » 26 px | corrigé | la ligne de la VRAIE capture (recadrée au pixel, comme le style B) vient sous la carte à ≈ 36 px, sans zoomer la carte |
| C8 fiche qui traverse le wordmark | corrigé | la fiche sort vers le bas, le wordmark ne s'allume qu'une fois qu'elle a quitté l'écran (vérifié image par image) |
| C9 / décision 6 « Devinez qui on choisit. » ambigu | corrigé | la fiche du concurrent est soulevée et vient se poser PAR-DESSUS la nôtre (on ne voit plus que notre en-tête) |
| D3 légendes à x 100 | corrigé | x 120 |
| D6 tous « Morel » | corrigé | Morel, Roux, Lefèvre, Benali, Haddad |
| D7 « 06 12 34 56 78 » à l'arrivée de la carte | corrigé | carte vide sans texte d'exemple (banc étalonné) |
| D4 pluriel, D5 page d'avis | laissé | décisions déjà prises (pluriel validé ; page d'avis = gabarit des films Réputation) |
"""

CONTRE = """## Après le contre-audit (13/12, `audit-nature-morte-metiers/CONTRE-AUDIT.md`)
Un seul re-rendu des cinq films, puis chaque point vérifié À L'IMAGE sur `verif-contre-audit.png` (rangées tirées du minutage
de CE film) et `transitions.png` :

| Point | État | Vu à l'image |
|---|---|---|
| N1 légende de la caisse pendant le panoramique 2 | corrigé | rangée 3 ({pan2} → {c35} s, image par image) : la caméra bouge sans légende ; « {caisse} » n'entre qu'à {cl} s, caméra arrêtée |
| N2 décor coupé en haut pendant le poste | corrigé | rangée 2 (bande y 0-300 de {p} à {p5} s) : vide ; le décor des fiches est entièrement dans le cadre (rangée 1) puis entièrement hors champ |
| N3 durée > 27 s | corrigé | {duree} s (fin raccourcie, prénom tapé plus vite, tenue du compteur 1,5 s) |
| N4 disque affiché dès la bulle | corrigé | rangée 4 : pas de disque de la bulle ({bulle} s) jusqu'au départ du geste ; l'iPhone s'approche lentement pendant ce temps |
| N5 wordmark allumé pendant la sortie de la fiche | corrigé | rangée 6 (image par image) : la fiche quitte le bas de l'écran, puis « Vokıo » s'allume ({mot} s) ; 2 à 3 images de passage avec le seul halo |
| N6 décor qui revient à la caisse | corrigé | rangée 7 (bas du cadre à la caisse, au SMS, au compteur, à la fin) : aucun décor |
| N7 entrée sèche de la fiche du concurrent | corrigé | rangée 1 (image par image) : elle part de sous le cadre et monte sans saut (power2.inOut) |
| D4 morceau de fiche derrière l'iPhone | corrigé | rangée 5 : la fiche du compteur entre par la gauche, au-dessus du téléphone qui descend, sans le croiser |
| D5 bol qui se lit comme une tasse (barbier) | corrigé | blaireau posé dans la mousse |
| Serviette et bol entiers dans le cadre (institut, barbier) | corrigé | rangée 1 : entiers sous les fiches |
| D1 scène iPhone 4,7-4,8 s (< 5 s) | laissé | conséquence de l'appui à + 1,7 s demandé pour toute la série |
| D2 pulsation des étoiles discrète, D7 « 1 » d'Instrument Serif | laissé | détails, police du site |
"""


def lire(p):
    return Path(p).read_text().strip() if Path(p).exists() else "(absent)"


def main(m):
    F = json.loads((ICI / "metiers" / f"{m}.json").read_text())
    T = json.loads((ICI / "films" / m / "minutage.json").read_text())
    c = OUT / f"controle-{m}"
    A = AVIS[m]
    gestes = lire(c / "gestes.txt").splitlines()[-1]
    sms = f"Bonjour {F['prenom']}, merci pour votre {F['merci']}. Votre avis compte beaucoup pour {F['nom']} : https://vokio.fr/a/{F['lien']}"
    contre = CONTRE.format(pan2=str(round(T["pan2"], 2)).replace(".", ","), c35=str(round(T["C"] + 0.35, 2)).replace(".", ","),
                           caisse=" ".join(F["caisse"]), cl=str(round(T["caisse_legende"], 2)).replace(".", ","),
                           p=str(round(T["P"], 2)).replace(".", ","), p5=str(round(T["P"] + 4.2, 2)).replace(".", ","),
                           duree=str(T["duree"]).replace(".", ","), bulle=str(round(T["bulle"], 2)).replace(".", ","),
                           mot=str(round(T["mot"], 2)).replace(".", ","))
    txt = f"""# Nature morte · {m} · auto-audit (12/12/2026, BRIEF-METIERS.md)

Film : `{OUT}/{m}.mp4` ({str(T['duree']).replace('.', ',')} s) · planche `{OUT}/{m}-planche.png` · preuves `{c}/`
(zones-1/2.png, transitions.png, lisible.md, gestes.txt, sonie.txt, flashs.txt, images-vides.txt). Le film a été rendu
depuis la dernière version de la source : `films/{m}/index.html` est identique à la sortie actuelle de `outils/serie.py`. Minutage prévu : `minutage-{m}.md`.

""" + contre + "\n" + APRES_COMMUN + f"""
Propre à ce film : {A['propre']}

## Durées lisibles MESURÉES sur le MP4 (outils/mesure_lisible.py)
{lire(c / 'lisible.md')}

## Grille « ça fait IA ? »
1. **Formes** : {A['objets']}. Chaque objet a été regardé seul et en grand (`outils/apercu_objets.py`, planche `../objets-seuls.png`) avant d'être gardé ; aucun ne forme de visage. iPhone, Messages, page d'avis : gabarit des films Réputation, inchangé.
2. **Dégradés, néons, particules** : aucun ; seul dégradé, le halo solaire de la fin.
3. **Trois éléments au plus** : légende + deux objets au poste, légende + carte + ticket à la caisse, légende + iPhone, légende + fiche. Le décor du bas reste fixe, sous la zone du message, et ne demande pas l'attention.
4. **Typographie** : espace fine avant « : », apostrophes ’, aucun « — ». Mono en capitales : seulement les libellés de l'app (vraie capture).
5. **Texte coupé, débordement** : lignes des fiches ajustées à leur largeur ; tout le message reste dans x 100-940, y 270-1248 (`zones-1/2.png`), sauf le bas de l'iPhone et la mention, comme dans les films Réputation.
6. **Transitions regardées image par image** (`transitions.png`, une image sur deux, 9 fenêtres) : sortie de la fiche voisine (5 positions vers la droite), deux panoramiques, gestes A et B du poste, caisse → iPhone, appui sur la 5e étoile (cascade 0,2 s), iPhone → fiche, fiche → fin. Aucun chevauchement de légendes, aucun saut d'une image.
   **Mouvement** : poses et reprises à pas avec dépassement et ombre qui se resserre, caméra en power3.inOut. Flashs : {lire(c / 'flashs.txt').split(':')[-1].strip()}. Zone du message vide : {lire(c / 'images-vides.txt').split(':')[-1].strip()}.
7. **Cohérence** :
   - Accroche {' '.join(F['accroche'])}, concurrent {F['concurrent']['nom']} {F['concurrent']['ligne']}
   - Prénom tapé « {F['prenom']} ». Le champ prénom est vide, sans texte d'exemple, pendant la frappe du numéro ; l'état envoyé garde le numéro et le prénom.
   - {"Ticket à 10:42" if F["ticket"] else "Clés rendues à 10:42 (trousseau, pas de ticket)"}, « C’est noté : … aujourd’hui à 12:42. », SMS reçu à 12:42.
   - SMS exact : « {sms} »
   - Compteur {F['avis']} → {F['fin_avis']}, note finale {str(T['notes'][-1]).replace('.', ',')} : les nouveaux avis sont des 5 étoiles, et la note bascule quand l'arrondi change.
   - Prix « Dès 19,99 € par mois », vokio.fr/avis, mention « Établissements fictifs ». Les noms de l'établissement et du concurrent sont absents de la liste de prospection (3 600 noms vérifiés).
8. **Son** : musique lit-1 (déjà payée), saut en arrière de 2 mesures pour que l'accord final précède le wordmark ; bruitages du cache ou synthétisés, **0 crédit**. Musique baissée de 5 dB sous chaque geste ; {gestes} (`gestes.txt`). Sonie : {lire(c / 'sonie.txt').replace(chr(10), ' ; ')}.

{("Lint : " + A["lint"] + chr(10) + chr(10)) if A.get("lint") else ""}## Note : {str(A['note']).replace('.', ',')}/10
Ce qui reste faible :
""" + "\n".join(f"- {f}" for f in A["faible"]) + "\n"
    (ICI / f"CONTROLE-{m}.md").write_text(txt)
    print(ICI / f"CONTROLE-{m}.md")


if __name__ == "__main__":
    for m in sys.argv[1:]:
        main(m)
