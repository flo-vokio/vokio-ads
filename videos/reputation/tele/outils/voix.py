#!/usr/bin/env python3
"""Maquette « La télé ou Google » (26/12/2026) : le même texte dit par plusieurs voix ElevenLabs.
UNE génération par voix pour tout le texte (règle voix off de pub), silences raccourcis, mots horodatés. Cache par contenu.
  python3 outils/voix.py            → son/<voix>/voix.wav + son/<voix>/mots.json
"""
import base64, hashlib, json, os, subprocess, sys, urllib.request
import numpy as np
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
CLE = open("/root/.secrets/vokio-ads-elevenlabs").read().strip()
VOIX = {"lucien": "SFB33nwu9KAKT7Dy3QNg", "hugo": "3Tp5mYhT9wrfnry9pzvV", "tom": "stYaAhI2xTaJ48ozXkGt", "manon": "m5U7XCsc8v988k2RJAqN"}
CORPS = ["Planity augmente encore. Et t'as vu ce qu'ils ont répondu ?",
         "Deux euros de plus par mois, entre autres pour leurs pubs à la télé. À la télé !",
         "Ta future cliente, elle regarde pas la télé. Elle cherche sur Google.",
         "Et elle choisit celle qui a deux cent quarante avis. Même si la meilleure, c'est toi.",
         "Tes avis Planity ? Ils restent sur Planity.",
         "Avec Vokio, tu tapes son numéro. Deux heures après, elle reçoit un SMS, et elle arrive direct sur ta fiche Google."]
FIN = {"h": "Moi c'est Florian, j'ai créé Vokio tout seul. J'ai pas de pub à la télé. J'ai un micro. Et ça commence à dix-neuf quatre-vingt-dix-neuf par mois.",
       "f": "Vokio, c'est un gars tout seul. Il a pas de pub à la télé. Il a un micro. Et ça commence à dix-neuf quatre-vingt-dix-neuf par mois."}


def prise(nom):
    rep = CORPS + [FIN["f" if nom == "manon" else "h"]]
    texte = " ".join(rep)
    corps = {"text": texte, "model_id": "eleven_v3", "language_code": "fr", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "use_speaker_boost": True}}
    d = os.path.join(ICI, "son", nom); os.makedirs(d, exist_ok=True)
    h = hashlib.sha256(json.dumps([VOIX[nom], corps], sort_keys=True).encode()).hexdigest()[:12]
    brut = os.path.join(d, f"brut-{h}.json")
    if not os.path.exists(brut):
        r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOIX[nom]}/with-timestamps?output_format=mp3_44100_192",
                                   data=json.dumps(corps).encode(), headers={"xi-api-key": CLE, "Content-Type": "application/json"})
        try:
            open(brut, "wb").write(urllib.request.urlopen(r, timeout=300).read())
        except urllib.error.HTTPError as e:
            if os.path.exists(brut): os.remove(brut)
            print(nom, "⛔", e.code, e.read()[:300]); return
    j = json.load(open(brut)); al = j["alignment"]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                      input=base64.b64decode(j["audio_base64"]), capture_output=True, check=True).stdout, dtype=np.float32)
    assert "".join(al["characters"]) == texte
    mots, cur, pos, r = [], None, 0, 0
    bornes = np.cumsum([len(t) + 1 for t in rep])
    for k, (c, a, b) in enumerate(zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"])):
        if c == " ":
            cur = None; continue
        if cur is None:
            if c in "?!:;" and mots:                       # « répondu ? » : la ponctuation reste avec son mot
                mots[-1]["m"] += " " + c; cur = mots[-1]; continue
            cur = {"m": "", "t": a, "t1": b, "r": int(np.searchsorted(bornes, k, side="right"))}; mots.append(cur)
        cur["m"] += c
        if c not in ".,?!": cur["t1"] = b
    # silences raccourcis (milieu retiré, fondus de 10 ms)
    f = int(.01 * SR); ramp = np.linspace(0, 1, f, dtype=np.float32); parts, dec, cu, ret = [], [], max(0, mots[0]["t"] - .04), 0
    dec.append((cu, cu)); ret = cu
    for m, n in zip(mots, mots[1:]):
        fin = m["m"][-1]
        cap = .34 if n["r"] != m["r"] else .26 if fin in ".?!" else .15 if fin == "," else .08
        trop = n["t"] - m["t1"] - cap
        if trop > .03:
            c0 = m["t1"] + (n["t"] - m["t1"] - trop) * .6; c1 = c0 + trop
            y = x[int(cu * SR):int(c0 * SR)].copy(); y[:f] *= ramp; y[-f:] *= ramp[::-1]; parts.append(y)
            cu = c1; ret += trop; dec.append((c1, ret))
    y = x[int(cu * SR):int((mots[-1]["t1"] + .35) * SR)].copy(); y[:f] *= ramp; y[-f:] *= ramp[::-1]; parts.append(y)
    for m in mots:
        g = [v for c, v in dec if m["t"] >= c - 1e-6][-1]; m["t"] = round(m["t"] - g, 3); m["t1"] = round(m["t1"] - g, 3)
    y = np.concatenate(parts)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "-af", "highpass=f=70,loudnorm=I=-15:TP=-2:LRA=7",
                    "-ar", str(SR), "-c:a", "pcm_s24le", os.path.join(d, "voix.wav")], input=y.tobytes(), check=True)
    json.dump({"voix": nom, "duree": round(len(y) / SR, 3), "mots": mots}, open(os.path.join(d, "mots.json"), "w"), ensure_ascii=False, indent=0)
    deb = {}
    for m in mots: deb.setdefault(m["r"], m["t"])
    print(f"{nom:7s} {len(x)/SR:5.1f} s → {len(y)/SR:5.1f} s | répliques : {list(deb.values())}")


for n in (sys.argv[1:] or VOIX):
    prise(n)
