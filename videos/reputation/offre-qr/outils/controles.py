#!/usr/bin/env python3
"""Contrôles de l'offre QR code (v2) sur un MP4 rendu et sur sa composition :
  1. le QR code se lit (OpenCV, local) sur des images du MP4 : pleine taille, recadrage iPhone (100 px rognés de chaque
     côté) et image réduite à 390 px de large ; il doit encoder https://vokio.fr/avis/qr-code/ ;
  2. clignotement : un élément qui apparaît, baisse, puis remonte en opacité en moins de 1,2 s (le défaut P1 de la v1,
     que flashs.py ne voit pas parce qu'il dure plusieurs images) ; opacité effective calculée dans la composition ;
  3. chaque texte : décor sous le texte, durée lisible (≥ 90 % de ses pixels) contre durée nécessaire (0,35 s par mot,
     1 s au moins), emprise (x 150-930, y ≤ 1248), contraste ;
  4. la mention « Établissement fictif » : jamais absente (relais en fondu enchaîné), contraste ≥ 3:1, dans la zone sûre,
     jamais sur un autre texte ni sur l'iPhone.

    /root/.pwtest/bin/python outils/controles.py <commentaire|publicite> <film.mp4> <python-avec-opencv>
    /root/.pwtest/bin/python outils/controles.py --clignotement <dossier-de-composition> [...]   (le contrôle 2 seul)
"""
import io, json, subprocess, sys
from pathlib import Path
import numpy as n
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
FPS = 30
URL = "https://vokio.fr/avis/qr-code/"
SANS_CLIGNOTEMENT = {"o-caret": "curseur de saisie, clignotement voulu", "com-caret": "curseur de saisie, clignotement voulu"}

OPACITES = """() => { const r = {};
  for (const e of document.querySelectorAll('[id]')) {
    if (e.closest('#monde-viseur')) continue;                       // copie du monde dans le viseur : ids en double
    const cs = getComputedStyle(e); let o = (cs.visibility === 'hidden' || cs.display === 'none') ? 0 : 1;
    for (let x = e; o > 0 && x && x.nodeType === 1; x = x.parentElement) { const c = getComputedStyle(x);
      if (c.display === 'none') o = 0; else o *= parseFloat(c.opacity); }
    r[e.id] = Math.round(o * 1000) / 1000; }
  return r; }"""


def ouvrir(p, dossier):
    nav = p.chromium.launch(args=["--disable-gpu", "--font-render-hinting=none"]); pg = nav.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((Path(dossier).resolve() / "index.html").as_uri())
    pg.wait_for_function("!!(window.__timelines && window.__timelines.main)", polling=250, timeout=60000)
    return nav, pg


def clignotement(pg, duree, fenetre=1.2, saut=0.5):
    """Pour chaque élément : un creux qui a, dans la fenêtre avant ET dans la fenêtre après, une opacité supérieure de
    `saut` au moins. Les éléments absents du DOM comptent pour 0."""
    serie = []
    for k in range(int(round(duree * FPS)) + 1):
        pg.evaluate(f"window.__timelines.main.seek({k / FPS}, false); 0"); serie.append(pg.evaluate(OPACITES))
    ids = sorted({i for s in serie for i in s}); w = int(fenetre * FPS); trouves = {}
    for i in ids:
        if i in SANS_CLIGNOTEMENT: continue
        o = n.array([s.get(i, 0.0) for s in serie])
        for j in range(1, len(o) - 1):
            avant, apres = o[max(0, j - w):j].max(), o[j + 1:j + 1 + w].max()
            if avant - o[j] >= saut and apres - o[j] >= saut:
                ka = max(0, j - w) + int(o[max(0, j - w):j].argmax()); kb = j + 1 + int(o[j + 1:j + 1 + w].argmax())
                trouves[i] = {"plein": round(ka / FPS, 2), "creux": round(j / FPS, 2), "revenu": round(kb / FPS, 2),
                              "opacites": [float(o[ka]), float(o[j]), float(o[kb])]}
                break
    return trouves


def cli_clignotement(dossiers):
    with sync_playwright() as p:
        for d in dossiers:
            nav, pg = ouvrir(p, d)
            duree = float(pg.evaluate("document.querySelector('[data-composition-id]').dataset.duration"))
            t = clignotement(pg, duree); nav.close()
            print(Path(d).name, "ÉCHEC" if t else "OK", json.dumps(t, ensure_ascii=False))


if sys.argv[1] == "--clignotement":
    cli_clignotement(sys.argv[2:]); sys.exit(0)

fin, mp4, pyqr = sys.argv[1], sys.argv[2], sys.argv[3]
M = json.loads((ICI / "minutage.json").read_text()); D = M["duree_" + fin]


def image(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", mp4, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return n.frombuffer(r, n.uint8).reshape(1920, 1080, 3)


res = {"film": mp4, "duree": D}
# 1. le QR code : accroche, viseur de l'iPhone, affiche prête, fin
tmp = Path("/dev/shm/qr-controle"); tmp.mkdir(exist_ok=True); lus = []
instants = [0.0, 1.0, 2.0, 3.6, 4.0, 9.7, 10.4, 11.2, 12.6, 14.0, 15.5] + ([16.6] if fin == "publicite" else [])
for t in instants:
    a = image(t)
    for nom, im in (("plein", Image.fromarray(a)), ("iphone", Image.fromarray(a[:, 100:980])),
                    ("390px", Image.fromarray(a).resize((390, 693), Image.LANCZOS))):
        f = tmp / f"{fin}-{t:05.2f}-{nom}.png"; im.save(f)
        v = subprocess.run([pyqr, "-c", "import cv2,sys;i=cv2.imread(sys.argv[1]);d=cv2.QRCodeDetector();v,_,_=d.detectAndDecode(i);print(v)", str(f)],
                           capture_output=True, text=True).stdout.strip()
        lus.append((t, nom, v == URL if v else None))
res["qr"] = {"lu_juste": [(t, k) for t, k, v in lus if v], "non_lu": [(t, k) for t, k, v in lus if v is None],
             "faux": [(t, k) for t, k, v in lus if v is False]}

TXT = {"Votre QR code d'avis Google. Gratuit.": ("#acc", 0.0, M["acc_sortie"] + 0.35),
       "Votre client scanne.": ("#leg1", M["leg1"], M["leg1_sortie"] + 0.35),
       "Il laisse son avis.": ("#leg2", M["leg2"], M["leg2_sortie"] + 0.35),
       "Tapez votre nom.": ("#tapez", M["tapez"], M["tapez_sortie"] + 0.35),
       "Votre affiche est prête.": ("#prete", M["prete"], M["fin"] - 0.05 + 0.35)}
if fin == "commentaire":
    TXT["Commentez « QR », on vous envoie le lien."] = ("#com-txt", M["com_txt"], D)
else:
    TXT.update({"Votre affiche, gratuite.": ("#gratuite", M["g_titre"], D), "Créer la mienne": ("#cta-l", M["g_cta"], D),
                "Vokio vokio.fr/avis/qr-code": ("#pied", M["g_pied"], D)})


def cap(pg, clip=None):
    return n.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip) if clip else pg.screenshot())).convert("RGB")).astype(int)
def lin(c):
    c = c / 255.0; return n.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def L(a): l = lin(a); return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]
def contraste(A, B, m):
    lt = L(A)[m]; lb = n.median(L(B)[m]); txt = n.percentile(lt, 90) if lt.mean() > lb else n.percentile(lt, 10)
    return round(float((max(txt, lb) + 0.05) / (min(txt, lb) + 0.05)), 2)
def dilate(x, r):
    y = x.copy()
    for ax in (0, 1):
        for sh in range(1, r + 1): y |= n.roll(x, sh, ax) | n.roll(x, -sh, ax)
    return y


# boîtes réelles à l'écran : texte de la mention, titres (rognés par leur masque), iPhone, panneaux
BOITES = """() => { const R = (r) => r && r.width > 0 ? [r.left, r.top, r.right, r.bottom] : null;
  const texte = (e) => { const g = document.createRange(); g.selectNodeContents(e); return R(g.getBoundingClientRect()); };
  const eff = (e) => { let o = 1; for (let x = e; x && x.nodeType === 1; x = x.parentElement) o *= parseFloat(getComputedStyle(x).opacity); return o; };
  const out = {mentions: [], autres: []};
  for (const e of document.querySelectorAll('.mention')) out.mentions.push({id: e.id, o: eff(e), b: texte(e)});
  for (const w of document.querySelectorAll('.txt .w')) { const o = eff(w); if (o < 0.03) continue;
    const a = w.getBoundingClientRect(), m = w.closest('.m').getBoundingClientRect();
    const b = [Math.max(a.left, m.left), Math.max(a.top, m.top), Math.min(a.right, m.right), Math.min(a.bottom, m.bottom)];
    if (b[2] > b[0] && b[3] > b[1]) out.autres.push({id: w.closest('.txt').id, o, b}); }
  for (const s of ['#outil', '#com', '#cta-l', '#pied', '#tel']) { const e = document.querySelector(s); const o = eff(e);
    if (o >= 0.03) out.autres.push({id: s, o, b: R(e.getBoundingClientRect())}); }
  return out; }"""
def zone_de(pg):
    def zone(sel):
        l, t, r, b = pg.evaluate(f"""() => {{ const e = document.querySelector('{sel}'); const g = e.getBoundingClientRect();
          let b = [g.left, g.top, g.right, g.bottom]; for (const w of e.querySelectorAll('.w')) {{ const x = w.getBoundingClientRect();
          b = [Math.min(b[0], x.left), Math.min(b[1], x.top), Math.max(b[2], x.right), Math.max(b[3], x.bottom)]; }} return b; }}""")
        z = n.zeros((1920, 1080), bool); z[max(0, int(t) - 24):int(b) + 24, max(0, int(l) - 24):int(r) + 24] = True; return z
    return zone


def croise(a, b, marge=4):
    return a[0] < b[2] + marge and b[0] < a[2] + marge and a[1] < b[3] + marge and b[1] < a[3] + marge


with sync_playwright() as p:
    nav, pg = ouvrir(p, ICI / f"film-{fin}")
    seek = lambda t: pg.evaluate(f"window.__timelines.main.seek({t}, false); 0")
    # 2. clignotement
    res["clignotement"] = clignotement(pg, D)
    # 3. les textes
    textes = {}
    zone = zone_de(pg)
    sans_mention = pg.add_style_tag(content=".mention{visibility:hidden !important}")   # la mention a son propre contrôle (boîtes)
    for nom, (sel, a, b) in TXT.items():
        pire = (0.0, None); pres = []; ref = None; tref = -99; k = 0; refAB = None
        while a + k / FPS <= b:
            t = a + k / FPS; seek(t); A = cap(pg); h = pg.add_style_tag(content=sel + "{visibility:hidden !important}"); B = cap(pg); h.evaluate("e => e.remove()")
            m = (n.abs(A - B).max(-1) > 40) & zone(sel)   # hors de la boîte du texte : lissage des autres textes, pas le texte
            if m.sum() > 50:
                if ref is None or abs(t - (a + b) / 2) < abs(tref - (a + b) / 2): ref, tref, refAB = m, t, (A, B)
                d = dilate(m, 6); g = n.hypot(*n.gradient(B.mean(-1))); v = float(((g > 12) & d).sum() / d.sum())
                if v > pire[0]: pire = (round(v * 100, 2), round(t, 2))
            pres.append((t, m)); k += 1
        ys, xs = n.where(ref)
        ok = [t for t, m in pres if (dilate(m, 3) & ref).sum() >= 0.9 * ref.sum()]
        mots = len(nom.replace("« ", "").replace(" »", "").split())
        textes[nom] = {"lisible_de": round(min(ok), 2), "a": round(max(ok) + 1 / FPS, 2), "duree": round(len(ok) / FPS, 2),
                       "necessaire": round(max(1.0, 0.35 * mots), 2), "emprise_xxyy": [int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())],
                       "contraste": contraste(*refAB, ref), "decor_sous_texte_pct": pire}
    sans_mention.evaluate("e => e.remove()")
    res["textes"] = textes
    # 4. la mention, image par image
    ment = []; absente = []; chevauche = []; hors_zone = []
    for k in range(int(round(D * FPS)) + 1):
        t = k / FPS; seek(t); bx = pg.evaluate(BOITES)
        vis = [x for x in bx["mentions"] if x["o"] >= 0.03]; tot = sum(x["o"] for x in vis)
        if tot < 0.9: absente.append((round(t, 2), round(tot, 2)))
        for x in vis:
            if x["b"][3] > 1248: hors_zone.append((round(t, 2), x["id"]))
            for y in bx["autres"]:
                if croise(x["b"], y["b"]): chevauche.append((round(t, 2), x["id"], y["id"]))
        if k % 3: continue
        for x in vis:
            if x["o"] < 0.99: continue
            l, tp, r, bt = x["b"]; Z = {"x": max(0, l - 8), "y": tp - 8, "width": r - l + 16, "height": bt - tp + 16}
            A = cap(pg, Z); h = pg.add_style_tag(content=f"#{x['id']}{{visibility:hidden !important}}"); B = cap(pg, Z); h.evaluate("e => e.remove()")
            m = n.abs(A - B).max(-1) > 40
            if m.sum() < 30: continue
            d = dilate(m, 4); g = n.hypot(*n.gradient(B.mean(-1)))
            ment.append((round(t, 2), x["id"], contraste(A, B, m), round(float(((g > 12) & d).sum() / d.sum()) * 100, 2)))
    nav.close()
pire = min(ment, key=lambda z: z[2])
res["mention"] = {"images_mesurees": len(ment), "contraste_min": pire[2], "contraste_min_a": pire[0], "decor_max_pct": max(z[3] for z in ment),
                  "absente": absente, "hors_zone_sure": hors_zone, "chevauche": chevauche}
print(json.dumps(res, ensure_ascii=False, indent=1))
(ICI / f"controles-{fin}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
