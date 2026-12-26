#!/usr/bin/env python3
"""Mixage d'une maquette : voix + musique déjà payée, qui s'efface sous la voix + bruitages du cache (0 crédit) + télé synthétisée.
  python3 outils/mixer.py <voix>  → projets/<voix>/mix.wav (-14 LUFS)"""
import json, os, subprocess, sys
import numpy as np
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ICI, "..", "outils")); sys.argv, v = sys.argv[:1], sys.argv[1]
import son_courtes as S
B, labo, SR = S.B, S.labo, S.SR
P = os.path.join(ICI, "projets", v); T = json.load(open(P + "/instants.json")); N = int(T["duree"] * SR)
lire = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).astype(float)
db = lambda x: 10 ** (x / 20)
def cale(x):
    y = np.zeros((N, 2)); n = min(N, len(x)); y[:n] = x[:n]; return y
voix = cale(lire(P + "/voix.wav")); mus = lire(os.path.join(ICI, "..", "son", "planity-0.wav"))
if len(mus) < N:                                  # piste plus courte que le film : on rejoue 8 temps (100 BPM), fondu de 80 ms
    b = int(.6 * SR); c, k = 32 * b, int(np.ceil((N - len(mus)) / (4 * b))) * 4 * b + 0; f = int(.08 * SR); r = np.linspace(0, 1, f)[:, None]
    q = mus[c - k:].copy(); a = mus[:c].copy(); a[-f:] = a[-f:] * (1 - r) + mus[c - k - f:c - k] * r; mus = np.concatenate([a, q])
mus = cale(mus); mus /= np.sqrt((mus ** 2).mean()) / db(-19)
# la musique baisse de 9 dB sous la voix (enveloppe lissée), et coupe net quand la télé s'éteint
e = np.abs(voix).max(1); w = int(.12 * SR); e = np.convolve(e, np.ones(w) / w, "same"); e = np.clip(e / .05, 0, 1); w = int(.25 * SR); e = np.convolve(e, np.ones(w) / w, "same")
g = db(-1) * (1 - e) + db(-10) * e
i, j = int(T["eteint"] * SR), int(T["google"] * SR); trou = np.ones(N); trou[i:j] = 0; w = int(.03 * SR); trou = np.convolve(trou, np.ones(w) / w, "same")
f = int(1.0 * SR); g[-f:] *= np.linspace(1, 0, f) ** 1.5
fx = np.zeros((N, 2)); t = lambda d: np.arange(int(d * SR)) / SR; st = lambda x: np.stack([x, x], 1); rng = np.random.default_rng(7)
def pose(x, a, d):
    x = B.normal(x) if x.ndim == 2 else B.normal(st(x)); k = int(max(0, a) * SR); x = x[:N - k]; m = np.abs(x).max() + 1e-9; fx[k:k + len(x)] += x / m * db(d)
touche, clic, gl = (S.cache(a, b) for a, b in (("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", .5), ("soft satisfying UI button click, clean, short, modern app", .5), ("very soft short airy whoosh, subtle swipe, clean", .7)))
z = t(.5); pose(np.sin(2 * np.pi * (62 * z + 26 * (1 - np.exp(-z * 22)) / 22 * 4)) * np.exp(-z * 9), 0, -9)                    # coup sourd sur la 1re image
z = t(.42); pose(rng.normal(size=len(z)) * np.exp(-z * 7) * np.minimum(1, z * 200), T["tele"] - .04, -17)                     # neige de la télé qui s'allume
z = t(.38); ph = np.cumsum(2 * np.pi * (2600 * np.exp(-z * 14) + 60) / SR); pose(np.sin(ph) * np.exp(-z * 6) + .25 * rng.normal(size=len(z)) * np.exp(-z * 40), T["eteint"], -11)   # extinction du vieux poste
for a in (T["chunks"][2]["a"] - .1, T["fiches"] - .04, T["fiches"] + .1, T["planity"] - .06, T["tel"], T["fin"]): pose(gl, a, -19)
z = t(.3); boum = np.sin(2 * np.pi * 70 * z) * np.exp(-z * 14)
for a in (T["chunks"][1]["a"] - .05, T["n240"], T["planity"] - .06, T["seul"] - .06): pose(boum, a, -13)
dq = min(.95, T["fiches"] - T["google"] - .3)
for k in range(12): pose(touche, T["google"] + .1 + dq * (k + 1) / 12.5, -23)
f0 = T["form"] + .35; fd = max(.9, T["tel"] - T["form"] - .75)
for k in range(14): pose(touche, f0 + fd * k / 14.5, -22)
pose(clic, f0 + fd + .1, -15); pose(B.notification(), T["bulle"] + .02, -13); pose(touche, T["toucher"], -18); pose(B.montee()[: int(1.4 * SR)], T["etoiles"] - .05, -15); pose(B.scintillement(), T["fin"] + .5, -17)
mix = voix * db(1) + mus * (g * trou)[:, None] + fx
brut = P + "/brut.f32"; (mix / max(1, np.abs(mix).max() / .98)).astype(np.float32).tofile(brut)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", brut, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000", "-c:a", "pcm_s16le", P + "/mix.wav"], check=True); os.remove(brut)
r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); a = int(.5 * T["fin"] * SR)
print(v, "mix prêt | voix", round(r(voix[:int(T['fin'] * SR)]), 1), "dB | musique sous la voix", round(r((mus * (g * trou)[:, None])[:int(T['fin'] * SR)]), 1), "dB")
