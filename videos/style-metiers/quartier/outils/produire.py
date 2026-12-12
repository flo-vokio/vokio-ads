#!/usr/bin/env python3
"""Un film de la série « C · Le quartier », de la fiche au MP4 livré, contrôles compris (12/12/2026).

    python3 outils/produire.py <métier> [--sans-rendu]

1. outils/decliner.py (minutage par la grille de rythme, dossier de rendu /dev/shm/quartier-<métier>)
2. outils/evenements.py (entrées des passants, zones de mesure), outils/son.py (bande son, aucun appel payant)
3. rendu HyperFrames BRIDÉ (flock + systemd-run MemoryMax=2G), flashs.py
4. assemblage avec le son → /root/vokio-uploads/videos/style-metiers/quartier/<métier>.mp4
5. outils/controle.py (durées lisibles mesurées sur le MP4), planche de 8 images clés, planches des transitions image
   par image (images/<métier>/transitions-*.png), planche des zones de sécurité, sonie.
"""
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
REP = Path("/opt/vokio-ads/videos/reputation/outils")
SORTIE = Path("/root/vokio-uploads/videos/style-metiers/quartier")
PW = "/root/.pwtest/bin/python"


def run(*a, **k):
    print("·", " ".join(str(x) for x in a[0]) if isinstance(a[0], list) else a[0], flush=True)
    return subprocess.run(*a, check=True, **k)


def planche(mp4, instants, sortie, largeur=405):
    from PIL import Image, ImageDraw, ImageFont
    H = largeur * 16 // 9
    n = len(instants)
    col = 4
    pl = Image.new("RGB", (largeur * col + 12 * (col + 1), (H + 40) * ((n + col - 1) // col) + 12 * ((n + col - 1) // col + 1)), (38, 32, 25))
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
    for k, t in enumerate(instants):
        p = Path(f"/tmp/claude-0/pl-{k}.png")
        p.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", str(mp4), "-frames:v", "1", str(p)], check=True)
        im = Image.open(p).convert("RGB").resize((largeur, H), Image.LANCZOS)
        x, y = 12 + (k % col) * (largeur + 12), 12 + (k // col) * (H + 52)
        pl.paste(im, (x, y))
        ImageDraw.Draw(pl).text((x + 4, y + H + 8), f"{t:.1f} s".replace(".", ","), fill=(251, 249, 242), font=f)
    pl.save(sortie)


def main(metier):
    run(["python3", str(ICI / "outils/decliner.py"), metier])
    M = json.loads((ICI / "metiers" / f"{metier}.minutage.json").read_text())
    run(["timeout", "120", PW, str(ICI / "outils/evenements.py"), metier], stdout=subprocess.DEVNULL)
    run(["systemd-run", "--scope", "-q", "-p", "MemoryMax=2G", "--", "python3", str(ICI / "outils/son.py"), metier])
    muet = f"/dev/shm/quartier-{metier}-muet.mp4"
    if "--sans-rendu" not in sys.argv:                                   # (reprise des contrôles sur un rendu déjà fait)
      run(["flock", "/tmp/hf-rendu.lock", "systemd-run", "--scope", "-q", "-p", "MemoryMax=2G", "-p", "CPUQuota=200%", "--",
         "/opt/vokio-ads/bin/hf", "render", f"/dev/shm/quartier-{metier}", "--fps", "30", "-o", muet], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    run(["python3", str(REP / "flashs.py"), muet])
    SORTIE.mkdir(parents=True, exist_ok=True)
    mp4 = SORTIE / f"{metier}.mp4"
    run(["python3", str(ICI / "outils/son.py"), metier, "--livrer", muet, str(mp4)])
    run(["systemd-run", "--scope", "-q", "-p", "MemoryMax=1500M", "--", "python3", str(ICI / "outils/controle.py"), metier, str(mp4)], stdout=subprocess.DEVNULL)
    v, s, g, h, mo, fi = (M[k] for k in ("voisine", "sms", "geste", "heures", "mois", "fin"))
    planche(mp4, [0.0, v["stamp"] + 0.6, M["ravies"]["legende"] + 0.8, g["note"] + 0.5, s["bulle"] + 1.5, s["etoiles"] + 0.5,
                  mo["compte"][1] + 0.6, fi["prix"] + 1.2], SORTIE / f"{metier}-planche.png")
    d = ICI / "images" / metier
    d.mkdir(parents=True, exist_ok=True)
    T = [v["legende"], v["stamp"], M["devinez"]["legende"], M["ravies"]["legende"], M["oublient"]["legende"], g["coupe"], g["prenom"],
         g["bouton"], g["note"], h["coupe"], s["tel"], s["bulle"], s["toucher"], s["safari"], s["etoiles"], s["sortie"], mo["coupe"],
         mo["compte"][1], fi["coupe"], fi["mot"], fi["prix"]]
    for gi in range(3):
        fr = sorted({max(0, round(t * 30) + dd) for t in T[gi * 7:(gi + 1) * 7] for dd in range(-3, 4)})
        sel = "+".join(f"eq(n\\,{n})" for n in fr)
        run(["systemd-run", "--scope", "-q", "-p", "MemoryMax=1G", "--", "ffmpeg", "-loglevel", "error", "-y", "-i", muet, "-vf",
             f"select='{sel}',scale=180:-1,tile=7x{(len(fr) + 6) // 7}", "-vsync", "0", "-frames:v", "1", str(d / f"transitions-{gi + 1}.png")])
    inst = ",".join(f"{x:.2f}" for x in [0, 1.0, v["stamp"] + 0.5, M["devinez"]["legende"] + 0.5, M["ravies"]["legende"] + 0.8,
                                          M["oublient"]["legende"] + 0.8, g["numero"] + 0.3, g["note"] + 0.5, h["coupe"] + 0.6, s["bulle"] + 1.6,
                                          s["toucher"] + 0.05, s["etoiles"] + 0.4, mo["compte"][0] + 0.8, mo["compte"][1] + 0.5, fi["mot"] + 0.1,
                                          fi["prix"] + 1.5, M["duree"] - 0.12])
    run(["python3", str(REP / "planche_zones.py"), str(d / "zones.png"), str(mp4), inst], stdout=subprocess.DEVNULL)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = [l for l in r.splitlines() if l.strip().startswith(("I:", "Peak:"))]
    print(metier, M["duree"], "s ·", " · ".join(x.strip() for x in lufs[-2:]))
    print(json.dumps(json.loads((ICI / "son" / metier / "controle.json").read_text()), ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
