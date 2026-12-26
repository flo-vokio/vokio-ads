#!/usr/bin/env python3
"""Mixage : voix + musique déjà payée, qui s'efface sous la voix + bruitages du cache (0 crédit) + télé synthétisée.
  python3 outils/mixer.py <voix>  → projets/<voix>/mix.wav (-14 LUFS)"""
import json, os, subprocess, sys
import numpy as np
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ICI, "..", "reputation", "outils")); sys.argv, v = sys.argv[:1], sys.argv[1]
import son_courtes as S
B, labo, SR = S.B, S.labo, S.SR
P = os.path.join(ICI, "projets", v); T = json.load(open(P + "/instants.json")); N = int(T["duree"] * SR)
lire = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).astype(float)
db = lambda x: 10 ** (x / 20)
def cale(x):
    y = np.zeros((N, 2)); n = min(N, len(x)); y[:n] = x[:n]; return y
voix = cale(lire(P + "/voix.wav")); appel = cale(lire(P + "/appel.wav")); mus = lire(os.path.join(ICI, "..", "reputation", "son", "contents-2.wav"))[int(.0 * SR):]
mus = cale(mus); mus /= np.sqrt((mus ** 2).mean()) / db(-19)
e = np.abs(voix + appel).max(1); w = int(.12 * SR); e = np.convolve(e, np.ones(w) / w, "same"); e = np.clip(e / .05, 0, 1); w = int(.25 * SR); e = np.convolve(e, np.ones(w) / w, "same")
g = db(0) * (1 - e) + db(-9) * e; h = np.ones(N); s = lambda k: int(T[k] * SR)
h[:s("manques")] = 0; h[s("appel") - int(.1 * SR):s("finappel")] = db(-16); w = int(.08 * SR); trou = np.convolve(h, np.ones(w) / w, "same")      # pas de musique pendant la sonnerie, presque pas pendant le vrai appel
f = int(1.0 * SR); g[-f:] *= np.linspace(1, 0, f) ** 1.5
fx = np.zeros((N, 2)); t = lambda d: np.arange(int(d * SR)) / SR; st = lambda x: np.stack([x, x], 1); rng = np.random.default_rng(7)
def pose(x, a, d):
    x = B.normal(x) if x.ndim == 2 else B.normal(st(x)); k = int(max(0, a) * SR); x = x[:N - k]; m = np.abs(x).max() + 1e-9; fx[k:k + len(x)] += x / m * db(d)
clic, gl = (S.cache(a, b) for a, b in (("soft satisfying UI button click, clean, short, modern app", .5), ("very soft short airy whoosh, subtle swipe, clean", .7)))
touche = S.cache("single very soft tap on a smartphone touchscreen keyboard, dry, close, very short", .5)
# la sonnerie part à l'image 0, s'efface sous la voix, et coupe net
so = lire(os.path.join(ICI, "..", "vokio-sonnerie", "assets", "sonnerie", "sonnerie-5s.wav")); so = so[int(.13 * SR):]; n = min(len(so), s("manques") - int(.05 * SR)); so = so[:n].copy(); so /= np.abs(so).max()
k = int(.03 * SR); so[-k:] *= np.linspace(1, 0, k)[:, None]; ee = e[:n, None]; fx[:n] += so * (db(-9) * (1 - ee) + db(-19) * ee)
for q in np.arange(0, T["manques"] - .4, 1.25): z = t(.5); pose(np.sign(np.sin(2 * np.pi * 155 * z)) * np.minimum(1, (.5 - z) * 40) * np.minimum(1, z * 100), q, -29)     # vibreur, calé sur les secousses
p = (T["troisieme"] - T["manques"]) / 2; z = t(.3); boum = np.sin(2 * np.pi * 70 * z) * np.exp(-z * 14)
for i in range(3): pose(B.notification(), T["manques"] + .15 + p * i if i < 2 else T["troisieme"], (-19, -17, -12)[i])
for a in (T["voisine"] - .06, T["decroche"] - .06, T["chute"] - .06): pose(boum, a, -11)
for a in (T["note"], T["fin"]): pose(gl, a, -18)
pose(clic, T["appel"] - .08, -11); d0 = T["note"] + .35; dd = max(.8, T["chute"] - T["note"] - 1.1)
for i in range(18): pose(touche, d0 + dd * i / 18.5, -25)
pose(B.scintillement(), T["fin"] + .5, -17)
mix = (voix + appel) * db(1) + mus * (g * trou)[:, None] + fx
brut = P + "/brut.f32"; (mix / max(1, np.abs(mix).max() / .98)).astype(np.float32).tofile(brut)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", brut, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000", "-c:a", "pcm_s16le", P + "/mix.wav"], check=True); os.remove(brut)
r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); a = int(.5 * T["fin"] * SR)
print(v, "mix prêt | voix", round(r(voix[:int(T['fin'] * SR)]), 1), "dB | musique sous la voix", round(r((mus * (g * trou)[:, None])[:int(T['fin'] * SR)]), 1), "dB")
