"""Chemins d'un film de « Vitrine de nuit · assistante » selon le métier (variable d'environnement VNA_METIER, garage
par défaut). Le garage garde ses chemins historiques (film/, fiche.json, son/, images/) ; les autres métiers ont les
leurs (film-<métier>/, fiche-<métier>.json, son-<métier>/, images-<métier>/). La composition source est
film/index.html, recopiée dans film-<métier>/ par outils/minutage.py."""
import os
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
OUT = Path("/root/vokio-uploads/videos/style-metiers/vitrine-nuit-assistante")
METIER = os.environ.get("VNA_METIER", "garage")
G = METIER == "garage"
FILM = ICI / ("film" if G else f"film-{METIER}")
FICHE = ICI / ("fiche.json" if G else f"fiche-{METIER}.json")
SON = ICI / ("son" if G else f"son-{METIER}")
IMAGES = ICI / ("images" if G else f"images-{METIER}")
MP4 = OUT / f"{METIER}.mp4"
PLANCHE = OUT / f"{METIER}-planche.png"
SOURCE = ICI / "film" / "index.html"
