#!/usr/bin/env python3
"""Crête vraie des films n° 1 et 2 ramenée sous -1 dBTP SANS toucher au mixage (audit du 02/12/2026 : -0,9 dBTP).

    python3 /opt/vokio-ads/videos/reputation/outils/crete.py contents|planity <muet.mp4> <sortie.mp4>

Refait EXACTEMENT la chaîne de `musique.py --mixer` (même prise, même enveloppe LISSAGES, mêmes bruitages, même fondu,
même loudnorm en une passe, déterministe) jusqu'au WAV, puis pose un limiteur de crête doux suréchantillonné ×4
(192 kHz, attaque 1 ms, relâche 50 ms, plafond PLAFOND) avant l'AAC 256k : seules les crêtes sont touchées, le niveau
intégré ne bouge pas (contrôle : ±0,2 LU). La vidéo est copiée telle quelle. Mesures imprimées avant / après.
Vérifié le 02/12 : la chaîne refaite, encodée en AAC 256k, redonne la piste livrée le 30/11 à l'échantillon près
(PCM décodé, écart max 0). Le 16:9 du film n° 1 reprend ensuite la piste de la sortie 9:16 (ffmpeg -map 1:a -c copy), comme le 25/11.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import musique as MU  # noqa: E402

PRISE = {"contents": 2, "planity": 0}
PLAFOND_DB = -1.7            # plafond d'échantillon à 192 kHz ; l'AAC ajoute quelques dixièmes, d'où la marge


def mesurer(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-map", "0:a", "-af",
                        "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    bloc = r[r.rfind("Summary:"):]
    i = float(bloc.split("I:")[1].split("LUFS")[0])
    tp = float(bloc.split("Peak:")[1].split("dBFS")[0])
    return i, tp


def main():
    film, muet, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
    k = PRISE[film]
    src = MU.SON / f"{film}-{k}.wav"
    vol = "1"
    pts = MU.LISSAGES.get((film, k), [])
    for (t0, g0), (t1, g1) in reversed(list(zip(pts, pts[1:]))):
        vol = f"if(between(t,{t0},{t1}),pow(10,({g0}+({g1 - g0})*(t-{t0})/{t1 - t0})/20),{vol})"
    br = MU.SON / f"{film}-bruitages.wav"
    graphe = (f"[0:a]atrim=0:31,asetpts=PTS-STARTPTS,volume='{vol}':eval=frame[m];"
              "[1:a]atrim=0:31,asetpts=PTS-STARTPTS[s];[m][s]amix=inputs=2:normalize=0[ms];"
              "[ms]afade=t=out:st=29.8:d=1.2,loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]")
    lim = 10 ** (PLAFOND_DB / 20)
    with tempfile.TemporaryDirectory() as tmp:
        mix = Path(tmp) / "mix.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-i", str(br), "-filter_complex", graphe,
                        "-map", "[a]", "-c:a", "pcm_f32le", str(mix)], check=True)
        avant = Path(tmp) / "avant.m4a"           # la chaîne d'avant, encodée comme avant : référence de mesure
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(mix), "-c:a", "aac", "-b:a", "256k", str(avant)],
                       check=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(muet), "-i", str(mix), "-map", "0:v", "-map", "1:a",
                        "-af", f"aresample=192000,alimiter=limit={lim:.4f}:attack=1:release=50:level=disabled,aresample=48000",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(sortie)],
                       check=True)
        ia, ta = mesurer(avant)
        ib, tb = mesurer(sortie)
    print(json.dumps({"film": film, "avant": {"LUFS": ia, "dBTP": ta}, "après": {"LUFS": ib, "dBTP": tb},
                      "écart LU": round(ib - ia, 2)}, ensure_ascii=False))
    assert tb <= -1.0 and abs(ib - ia) <= 0.2, "crête ou niveau hors tolérance"


if __name__ == "__main__":
    main()
