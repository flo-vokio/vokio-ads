#!/usr/bin/env python3
"""Chaîne complète d'un métier : construire, son, rendu bridé, livraison, planche, contrôles.

    python3 outils/produire.py <métier> [--sans-rendu]

Sorties : /root/vokio-uploads/videos/style-metiers/point-solaire/<métier>.mp4, <métier>-planche.png ;
films/<métier>/controles/ : zones (planche_zones), lisible.json (durées lisibles MESURÉES sur le MP4), mesures.json.
Le rendu passe par flock + systemd-run (MemoryMax 2G, CPUQuota 200 %), après vérification de la mémoire libre.
"""
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
OUT = Path("/root/vokio-uploads/videos/style-metiers/point-solaire")
REP = Path("/opt/vokio-ads/videos/reputation/outils")
sys.path.insert(0, str(ICI / "outils"))
import construire  # noqa: E402


def sh(*a, **k):
    return subprocess.run([str(x) for x in a], check=True, **k)


def main():
    code = sys.argv[1]
    film = construire.construire(code)
    sh("python3", ICI / "outils" / "son.py", film)
    muet = Path(f"/dev/shm/ps-{code}.mp4")
    if "--sans-rendu" not in sys.argv:
        libre = int(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.split("\n")[1].split()[6])
        assert libre >= 2500, f"mémoire disponible {libre} Mo < 2 500 Mo : rendu remis à plus tard"
        sh("flock", "/tmp/hf-rendu.lock", "systemd-run", "--scope", "-q", "-p", "MemoryMax=2G", "-p", "CPUQuota=200%", "--",
           "/opt/vokio-ads/bin/hf", "render", film, "--fps", "30", "-o", muet, "--quiet")
    OUT.mkdir(parents=True, exist_ok=True)
    mp4 = OUT / f"{code}.mp4"
    sh("python3", ICI / "outils" / "son.py", film, "--livrer", muet, mp4)
    j = json.loads((film / "son" / "journal.json").read_text())
    T, EV = j["T"], j["EV"]
    # planche : 8 instants clés du film
    inst = [0.0, T["vois"]["echange"] + 0.7, T["salon"]["ferme0"] + 0.05, T["geste"]["pleine"] + 0.05, T["deux"]["tour0"] + 0.2,
            EV["bulle"] + 1.0, T["cpt"]["roule1"] + 0.3, T["duree"] - 0.1]
    sh("python3", ICI / "outils" / "planche.py", mp4, OUT / f"{code}-planche.png", ",".join(f"{x:.2f}" for x in inst))
    c = film / "controles"
    c.mkdir(exist_ok=True)
    flash = subprocess.run(["python3", REP / "flashs.py", mp4], capture_output=True, text=True).stdout.strip()
    eb = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    lufs = [l.split()[1] for l in eb.splitlines() if l.strip().startswith("I:")][-1]
    pic = [l.split()[1] for l in eb.splitlines() if l.strip().startswith("Peak:")][-1]
    lis = json.loads(subprocess.run(["python3", ICI / "outils" / "lisible.py", film, mp4, c / "lisible.json"],
                                    capture_output=True, text=True, check=True).stdout)
    # plus longue suite d'images IMMOBILES de tout le film (règle : jamais plus de 1,5 s sans changement)
    pr = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(mp4), "-vf", "scale=270:480,format=gray", "-f", "rawvideo", "-"],
                          stdout=subprocess.PIPE)
    import numpy as np
    prev, run, best, fin_best, n = None, 0, 0, 0, 0
    while True:
        b = pr.stdout.read(270 * 480)
        if len(b) < 270 * 480:
            break
        f = np.frombuffer(b, np.uint8).astype(np.int16)
        if prev is not None and np.abs(f - prev).mean() < 0.05 and np.abs(f - prev).max() < 12:
            run += 1
            if run > best:
                best, fin_best = run, n
        else:
            run = 0
        prev, n = f, n + 1
    pr.wait()
    immobile = dict(duree=round((best + 1) / 30, 2), fin=round(fin_best / 30, 2))
    pas = 0.5
    tous = [round(k * pas, 2) for k in range(int(T["duree"] / pas) + 1)]
    moitie = len(tous) // 2
    sh("python3", REP / "planche_zones.py", c / "zones-1.png", mp4, ",".join(str(x) for x in tous[:moitie]))
    sh("python3", REP / "planche_zones.py", c / "zones-2.png", mp4, ",".join(str(x) for x in tous[moitie:]))
    mes = dict(flashs=flash, lufs=lufs, crete_dbtp=pic, duree=T["duree"], lisible=lis, prevu=j["LU"], immobile_max=immobile)
    (c / "mesures.json").write_text(json.dumps(mes, ensure_ascii=False, indent=1))
    print(json.dumps(mes, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
