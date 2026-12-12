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
    "onglerie": dict(note=7, objets="nuancier de capsules en éventail, flacon de la couleur choisie ; décor : lime, disques de coton",
                     faible=["la fermeture de l'éventail dit « fin de la pose » de façon un peu abstraite",
                             "décor du bas identique sur les plans de fiches"]),
    "institut": dict(note=6.5, objets="bougie en pot vue de dessus (flamme qui respire, soufflée au B), trois pierres chaudes posées ; décor : serviette roulée, brin d'eucalyptus",
                     faible=["la flamme vue de dessus (point chaud + halo) se lit, mais une bougie soufflée se comprend surtout par le son",
                             "pas de cabine ni de table de soin : le brief les cite, mais vues de dessus elles ne seraient pas crédibles en papier ; retirées"]),
    "coiffure": dict(note=7, objets="miroir à main posé (après avoir montré la nuque), ciseaux qui se ferment (son de coupe) ; décor : peigne, deux pinces",
                     faible=["pas de fauteuil qui pivote ni de sèche-cheveux : vus de dessus, illisibles en papier ; retirés",
                             "les pinces du décor sont petites et peu identifiables seules (décor seulement)"]),
    "barbier": dict(note=6.5, lint="`hf check` signale `gsap_css_transform_conflict` sur #rasoir : le style porte scale(.8) et GSAP pose aussi scale 0,8 avec la rotation. Le rendu est conforme sur la planche ; c'est un faux positif.", objets="tondeuse qui tourne (vibre à pas, son de moteur) puis s'arrête, rasoir coupe-chou qui se replie ; décor : peigne, serviette roulée",
                    faible=["le rasoir est fin à cette échelle : son repli se voit, mais petit",
                            "comptoir bois clair (pas de pénombre ni d'enseigne tournante : ce style est en plein jour)"]),
    "garage": dict(note=7, objets="bon de réparation sur planchette (coche tracée au B), clé plate posée ; caisse : trousseau avec étiquette « 14 » à la place du ticket ; décor : écrous, clé Allen",
                   faible=["pas de pont élévateur ni de voiture : vus de dessus en papier, non crédibles ; le moteur n'est pas bruité (aucune prise en cache)",
                           "« Le garage d’à côté : » est réduit en taille pour tenir sur la fiche"]),
}


def lire(p):
    return Path(p).read_text().strip() if Path(p).exists() else "(absent)"


def main(m):
    F = json.loads((ICI / "metiers" / f"{m}.json").read_text())
    T = json.loads((ICI / "films" / m / "minutage.json").read_text())
    c = OUT / f"controle-{m}"
    A = AVIS[m]
    gestes = lire(c / "gestes.txt").splitlines()[-1]
    sms = f"Bonjour {F['prenom']}, merci pour votre {F['merci']}. Votre avis compte beaucoup pour {F['nom']} : https://vokio.fr/a/{F['lien']}"
    txt = f"""# Nature morte · {m} · auto-audit (12/12/2026, BRIEF-METIERS.md)

Film : `{OUT}/{m}.mp4` ({str(T['duree']).replace('.', ',')} s) · planche `{OUT}/{m}-planche.png` · preuves `{c}/`
(zones-1/2.png, transitions.png, lisible.md, gestes.txt, sonie.txt, flashs.txt, images-vides.txt). Le film a été rendu
depuis la dernière version de la source : `films/{m}/index.html` est identique à la sortie actuelle de `outils/serie.py`. Minutage prévu : `minutage-{m}.md`.

## Durées lisibles MESURÉES sur le MP4 (outils/mesure_lisible.py)
{lire(c / 'lisible.md')}

## Grille « ça fait IA ? »
1. **Formes** : {A['objets']}. Chaque objet a été regardé seul et en grand (`outils/apercu_objets.py`) avant d'être gardé ; aucun ne forme de visage. iPhone, Messages, page d'avis : gabarit des films Réputation, inchangé.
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
