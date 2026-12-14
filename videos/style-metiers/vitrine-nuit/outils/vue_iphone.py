"""Vue iPhone plein écran : recadre 884 × 1920 au centre (x 98-982) aux instants clés de chaque film."""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
ICI = "/opt/vokio-ads/videos/style-metiers/vitrine-nuit"; U = "/root/vokio-uploads/videos/style-metiers/vitrine-nuit"
def image(m, t, w=221, h=480):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", f"{U}/{m}.mp4", "-frames:v", "1", "-vf", f"crop=884:1920:98:0,scale={w}:{h}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(h, w, 3))
def instants(m):
    s = open(f"{ICI}/films/{m}/minutage.js").read(); M = json.loads(s[s.index("/*JSON*/") + 8:s.index("/*FIN*/")])
    return [("accroche", 0.5), ("voisin", M["voisine"]["devinez"] + 0.6), ("ravies", M["interieur"]["legende"] + 1.0), ("saisie", M["comptoir"]["note"] + 0.6),
            ("SMS", M["tel"]["bulle"] + 0.8), ("résultat", M["resultat"]["sortie"] - 0.3), ("fin", M["duree"] - 0.3)]
mode = sys.argv[1]
mets = ["onglerie", "institut", "coiffure", "barbier", "garage", "restaurant", "auto-ecole", "salle-de-sport", "toiletteur", "opticien"]
if mode == "complet":
    for part in (0, 1):
        grp = mets[part * 5:(part + 1) * 5]
        S = Image.new("RGB", (7 * 225, len(grp) * 500), "white"); D = ImageDraw.Draw(S)
        for j, m in enumerate(grp):
            for i, (nom, t) in enumerate(instants(m)):
                S.paste(image(m, t), (i * 225, j * 500 + 18)); D.text((i * 225 + 2, j * 500 + 3), f"{m} · {nom} {t:.2f} s", fill="black")
        S.save(f"/dev/shm/iphone-complet-{part}.png")
else:   # planche livrée : les 10 accroches + le plan du voisin de l'auto-école
    w, h = 300, 652
    S = Image.new("RGB", (6 * (w + 6), 2 * (h + 24)), "white"); D = ImageDraw.Draw(S)
    vois = [i for i in instants("auto-ecole") if i[0] == "voisin"][0][1]
    cases = [(m, 0.5, f"{m} · accroche") for m in mets] + [("auto-ecole", vois, "auto-école · plan du voisin"), ("auto-ecole", 0.5, "")]
    for k, (m, t, lab) in enumerate(cases[:11]):
        x, y = (k % 6) * (w + 6), (k // 6) * (h + 24)
        S.paste(image(m, t, w, h), (x, y + 20)); D.text((x + 3, y + 4), f"{lab} ({t:.2f} s) · vue iPhone 884 px", fill="black")
    S.save(f"{U}/vue-iphone-accroches.png")
print("ok")
