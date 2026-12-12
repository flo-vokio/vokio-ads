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
         "| Moment | Mesuré | Règle (BRIEF-METIERS) | Respectée |", "|---|---|---|---|"]
    for i, T in enumerate(C["titres"]):
        regle = 1.6 if i == len(C["titres"]) - 1 else (max(1.6, T["regle"]) if i == 0 else T["regle"])
        nom = T["titre"] if i < len(C["titres"]) - 1 else T["titre"].replace(str(F["avis"]), str(F["final_avis"])) + " (chiffre final)"
        if i == len(C["titres"]) - 1:
            nom = f"chiffre final « {F['final_avis']} avis. » (immobile)"
        cell = nom if i == len(C["titres"]) - 1 else f"« {nom} »"
        L.append(f"| {cell} | {v(T['immobile'])} s immobile | ≥ {v(regle)} s | {'oui' if T['immobile'] + 1e-6 >= regle - 0.034 else 'NON'} |")
    s = C["sms"]
    L += [f"| « C’est noté » | {v(C['note_visible'])} s | 1,2 s | {'oui' if C['note_visible'] >= 1.17 else 'NON'} |",
          f"| SMS : toucher après l'arrivée de la bulle | {v(s['toucher_apres_bulle'])} s (bulle {v(s['bulle'])} s, toucher {v(s['toucher'])} s) | 2,2 à 2,5 s | {'oui' if 2.17 <= s['toucher_apres_bulle'] <= 2.53 else 'NON'} |",
          f"| Étoiles pleines tenues avant la sortie | {v(s['etoiles_tenues'])} s | 0,6 s | {'oui' if s['etoiles_tenues'] >= 0.57 else 'NON'} |",
          f"| Scène iPhone entière | {v(s['scene_iphone'])} s | 5 à 6 s | {'oui' if 5 <= s['scene_iphone'] <= 6 else 'NON'} |",
          f"| « en 2 mois. » (avec le chiffre final) | {v(C['en_2_mois'])} s | ≥ 1,6 s | {'oui' if C['en_2_mois'] >= 1.57 else 'NON'} |",
          f"| Fin : prix + adresse | {v(C['fin_prix_adresse'])} s | ≥ 2,5 s | {'oui' if C['fin_prix_adresse'] >= 2.47 else 'NON'} |",
          f"| Durée totale | {v(C['duree'])} s | 24 à 27 s | {'oui' if 24 <= C['duree'] <= 27 else 'NON'} |", "",
          "## Mesures techniques", "", f"- `flashs.py` : {fl}", f"- Sonie du MP4 : {' · '.join(son)} (visé -14 LUFS, crête ≤ -1 dBTP)",
          "- Émergence des bruitages (crête contre niveau efficace de la musique, `outils/emergence.py`) :", "", "```", em, "```", "",
          "## Grille « ça fait IA ? »", ""]
    for k, (q, rep) in enumerate(K["grille"], 1):
        L.append(f"{k}. **{q}** {rep}")
    L += ["", "## Ce qui reste faible", "", K["faible"], "", f"**Note : {K['note']} / 10.**", ""]
    (ICI / "metiers" / f"CONTROLE-{metier}.md").write_text("\n".join(L))
    print(ICI / "metiers" / f"CONTROLE-{metier}.md")


if __name__ == "__main__":
    main(sys.argv[1])
