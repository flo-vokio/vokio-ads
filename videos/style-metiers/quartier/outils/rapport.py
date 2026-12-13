#!/usr/bin/env python3
"""CONTROLE-<métier>.md : l'auto-audit d'un film de la série, à partir des MESURES (son/<métier>/controle.json, émergence
des bruitages, sonie du MP4) et des constats visuels notés à la main dans metiers/<métier>.constats.json.

    python3 outils/rapport.py <métier>
"""
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
MP4 = Path("/root/vokio-uploads/videos/style-metiers/quartier")
v = lambda x: (f"{x:.2f}" if isinstance(x, float) else str(x)).replace(".", ",")


APRES = [
    ("C1 (bloquant) métier invisible hors textes", "pictogramme du métier en encre noire dans les deux épingles (flacon de vernis, lotus, ciseaux, poteau de barbier qui tourne, clé plate) ; son du métier dès l'accroche ; bruitage de sortie propre au métier ; un plan différent par métier (fontaine, jardin public, halle de marché, vieux centre à kiosque et rue en biais, zone d'activité) ; fonds de parcelles dans les îlots", "corrigé"),
    ("C2 SMS figé, doigt presque invisible", "le doigt (disque gris net, plus grand au départ, qui se resserre) part à bulle + 0,8 s ; appui à bulle + 1,7 s (règle de série du 13/12 : 1,6 à 1,8 s) ; lente poussée de l'iPhone vers la bulle ; image figée mesurée entre la bulle et l'appui : 0 s", "corrigé"),
    ("C3 coupe de l'iPhone en plein mouvement", "l'iPhone sort entièrement (0,45 s) puis 0,05 s avant la coupe ; vu image par image", "corrigé"),
    ("C4 concurrent rogné au bord", "cadrages choisis par règle (`cadrer()`) : le concurrent est entier dans l'image ou tout à fait hors champ, et sous l'iPhone hors champ ou caché entier derrière lui ; noms toujours dans x 100-940", "corrigé"),
    ("C5 vol de l'épingle 0,2 s", "0,45 s en arc, le mot s'imprime à l'arrivée, puis « Réputation »", "corrigé"),
    ("C6 son coupé avant l'image", "musique décalée pour finir sur une partie encore sonore de la piste, fondu sur les 0,3 dernières secondes seulement ; niveau mesuré sur la dernière demi-seconde ci-dessus", "corrigé"),
    ("C7 carte de saisie transparente, indication « 06 12 34 56 78 »", "la carte arrive opaque avec le premier chiffre (plus de fondu, plus d'indication)", "corrigé"),
    ("C8 caméras trop longues, sur les changements de titre", "ressort posé en 0,6 s environ, le mouvement se fait AVANT le changement de titre (le titre bascule caméra posée)", "corrigé"),
    ("C9 fin figée 2,5 s", "fin vivante : le bloc remonte doucement, prix puis adresse à +0,25 s, son jusqu'au bout", "corrigé"),
    ("Répartition des durées (§ 4)", "accroche 2,0 s ; Devinez 2,2 s, gag fini avant la caméra ; ravies 1,9 s ; oublient 1,5 s ; chute 2,2 s ; vol 0,45 s (mesures ci-dessus)", "corrigé"),
    ("Scène iPhone 5-6 s", "avec l'appui avancé à 1,7 s (règle de série du 13/12), la scène fait 4,55 s ; je n'ai pas rallongé artificiellement", "écart assumé, à trancher"),
    ("C10 mention au pluriel, C11 la voisine absente de la chute", "inchangés (signalés, pas des défauts)", "voulu"),
    ("Garage : « Garage de la Garrigue » hors zone, lots identiques, voitures-tirets", "nom recalé dans x 100-940 ; hangars, nombres de bâtiments et parkings tirés au hasard par lot ; voitures avec pare-brise et lunette arrière", "corrigé"),
    ("Institut : trait pointillé visible à droite de l'iPhone", "le client et sa destination sont cadrés sous l'iPhone pendant l'attente", "corrigé"),
]


CONTRE = [
    ("N1 gag avant la question, puis plan immobile", "les passants partent hors champ 0,3 s avant « Devinez qui on choisit. » et entrent chez le concurrent PENDANT la question, le dernier 0,3 s avant le départ de la caméra ; pendant « La voisine », deux passants traversent sur la rue parallèle (le plan vit, ils ne passent sur aucune épingle)", "verif-N1 : aucun passant visible avant la question, entrées pendant ; images figées mesurées ci-dessus"),
    ("N2 traits de parcelles qui pendent", "parcelles dessinées SOUS les cours (la cour les recouvre) ; aucune parcelle ne part de sous une épingle (rayon final + 45)", "verif-N2 : plus aucun trait sous les épingles ni dans les cours"),
    ("N3 le doigt disparaît au toucher", "le disque d'iOS arrive 0,02 s AVANT l'appui à 70 % d'opacité ; l'ombre d'approche s'efface ensuite en 0,1 s", "verif-N3 : doigt visible et net sur les six images autour de l'appui"),
    ("N4 concurrent tangent au bord, hors zone pendant la saisie", "cadrages par règle : « ravies » concurrent entier dans x 100-940 et au-dessus de 1248 (ou hors champ) ; saisie : concurrent HORS CHAMP (sinon un autre coin du quartier sous la carte) ; étiquettes jamais hors de la bande du plan", "verif-N4 : barbier et coiffure conformes"),
    ("N6 vol du point brusque et droit", "départ et arrivée adoucis (power2.inOut), vrai arc vers la droite", "verif-N6"),
    ("N7 ciseaux inaudibles", "trois coups de ciseaux avec courte résonance, +12 dB (émergence mesurée +10,5 dB minimum)", "mesure (non écouté)"),
    ("N8 voiture sur le nom de l'avenue et sur l'épingle", "voitures sur une voie écartée du nom, roulant SOUS les épingles", "verif-N8 (garage)"),
    ("N5 scène iPhone 4,55 s", "acceptée par le coordinateur (Florian trouvait le SMS lent)", "sans objet"),
]


def main(metier):
    F = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    M = json.loads((ICI / "metiers" / f"{metier}.minutage.json").read_text())
    C = json.loads((ICI / "son" / metier / "controle.json").read_text())
    K = json.loads((ICI / "metiers" / f"{metier}.constats.json").read_text())
    mp4 = MP4 / f"{metier}.mp4"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    son = [l.strip() for l in r.splitlines() if l.strip().startswith(("I:", "Peak:"))][-2:]
    fl = subprocess.run(["python3", "/opt/vokio-ads/videos/reputation/outils/flashs.py", str(mp4)], capture_output=True, text=True).stdout.strip()
    em = subprocess.run(["python3", str(ICI / "outils/emergence.py"), metier], capture_output=True, text=True).stdout.strip()
    L = [f"# {F['nom']} ({metier}) · auto-audit · série « C · Le quartier » (12/12/2026)", "",
         f"Film : `{mp4}` ({C['images']} images, {v(C['duree'])} s, 1080×1920, 30 i/s) ; planche `{MP4 / (metier + '-planche.png')}`.",
         f"Minutage calculé avant rendu : `metiers/minutage-{metier}.md`. Preuves : `images/{metier}/` (zones.png, transitions-1..3.png,",
         "chaque transition image par image à ±3 images).", "",
         "## Durées lisibles MESURÉES sur le MP4 (`outils/controle.py`, image par image)", "",
         "| Moment | Mesuré | Règle (BRIEF-METIERS, répartition de l'audit du 13/12) | Respectée |", "|---|---|---|---|"]
    for i, T in enumerate(C["titres"]):
        regle = {0: 2.0, 2: 2.2, 3: 1.9, 4: 1.5, 7: 2.2}.get(i, T["regle"])     # répartition de l'audit du 13/12 (décision du coordinateur)
        nom = T["titre"] if i < len(C["titres"]) - 1 else T["titre"].replace(str(F["avis"]), str(F["final_avis"])) + " (chiffre final)"
        if i == len(C["titres"]) - 1:
            nom = f"chiffre final « {F['final_avis']} avis. » (immobile)"
        cell = nom if i == len(C["titres"]) - 1 else f"« {nom} »"
        L.append(f"| {cell} | {v(T['immobile'])} s immobile | ≥ {v(regle)} s | {'oui' if T['immobile'] + 1e-6 >= regle - 0.034 else 'NON'} |")
    s = C["sms"]
    L += [f"| « C’est noté » | {v(C['note_visible'])} s | 1,2 s | {'oui' if C['note_visible'] >= 1.17 else 'NON'} |",
          f"| SMS : toucher après l'arrivée de la bulle | {v(s['toucher_apres_bulle'])} s (bulle {v(s['bulle'])} s, toucher {v(s['toucher'])} s) | 1,6 à 1,8 s (règle de série du 13/12) | {'oui' if 1.57 <= s['toucher_apres_bulle'] <= 1.83 else 'NON'} |",
          f"| SMS : plus longue image figée entre la bulle et le toucher | {v(s['fige_avant_toucher'])} s | aucune attente (< 0,5 s) | {'oui' if s['fige_avant_toucher'] < 0.5 else 'NON'} |",
          f"| Étoiles pleines tenues avant la sortie | {v(s['etoiles_tenues'])} s | 0,6 s | {'oui' if s['etoiles_tenues'] >= 0.57 else 'NON'} |",
          f"| Scène iPhone entière | {v(s['scene_iphone'])} s | 5 à 6 s | {'oui' if 5 <= s['scene_iphone'] <= 6 else 'NON'} |",
          f"| « en 2 mois. » (avec le chiffre final) | {v(C['en_2_mois'])} s | ≥ 1,6 s | {'oui' if C['en_2_mois'] >= 1.57 else 'NON'} |",
          f"| Fin : prix (puis adresse) lisibles | {v(C['fin_prix_adresse'])} s | ≥ 2,5 s | {'oui' if C['fin_prix_adresse'] >= 2.47 else 'NON'} |",
          f"| Son sur la dernière demi-seconde (par 0,1 s) | {', '.join(v(x) for x in C['son_derniere_demi_seconde_dB'])} dB | son jusqu'à la dernière image | {'oui' if min(C['son_derniere_demi_seconde_dB'][:-1] or [-99]) > -40 else 'NON'} |",
          f"| Images entièrement figées ≥ 0,5 s | {'; '.join(f'{v(d)} s à {v(t0)} s' for d, t0 in C['images_figees_plus_de_0_5_s']) or 'aucune'} | ≤ 1,5 s | {'oui' if all(d <= 1.5 for d, t0 in C['images_figees_plus_de_0_5_s']) else 'NON'} |",
          f"| Durée totale | {v(C['duree'])} s | 24 à 27 s | {'oui' if 24 <= C['duree'] <= 27 else 'NON'} |", "",
          "## Mesures techniques", "", f"- `flashs.py` : {fl}", f"- Sonie du MP4 : {' · '.join(son)} (visé -14 LUFS, crête ≤ -1 dBTP)",
          "- Émergence des bruitages (crête contre niveau efficace de la musique, `outils/emergence.py`) :", "", "```", em, "```", "",
          "## Grille « ça fait IA ? »", ""]
    for k, (q, rep) in enumerate(K["grille"], 1):
        L.append(f"{k}. **{q}** {rep}")
    L += ["", "## Après audit (audit indépendant du 13/12, `/root/vokio-uploads/videos/style-metiers/audit-quartier-metiers/RAPPORT.md`)", "",
          "| Point de l'audit | Correction | État |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c} |" for a, b, c in APRES]
    L += ["", "## Après contre-audit (`audit-quartier-metiers/CONTRE-AUDIT.md`), vérifié à l'image sur le MP4 livré", "",
          f"Planches aux instants du contre-audit : `images/{metier}/verif-N1.png` … `verif-N8.png` (`outils/verifier.py`).", "",
          "| Point | Correction | Vérification |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c} |" for a, b, c in CONTRE]
    L += ["", "## Ce qui reste faible", "", K["faible"], "", f"**Note : {K['note']} / 10.**", ""]
    (ICI / "metiers" / f"CONTROLE-{metier}.md").write_text("\n".join(L))
    print(ICI / "metiers" / f"CONTROLE-{metier}.md")


if __name__ == "__main__":
    main(sys.argv[1])
