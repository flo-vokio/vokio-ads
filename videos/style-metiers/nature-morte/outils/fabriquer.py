#!/usr/bin/env python3
"""Style A « Nature morte » · onglerie (12/12/2026) : écrit index.html et minutage.json.

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/fabriquer.py

Ne pas éditer index.html à la main : changer M (minutage) ou les gabarits ci-dessous, puis relancer. outils/son.py relit
minutage.json : image et son partent de la même source.

Le comptoir d'Ongles Garance vu exactement de dessus. Objets en papier découpé (aplats, texture papier à graine fixe,
ombre portée courte qui se resserre à la pose), posés et repris par une main hors champ ; ils avancent « à pas » (15 i/s,
chaque image tenue deux fois). Texte, vraie capture de l'app et iPhone restent à 30 i/s. Le comptoir est une longue
table qu'on parcourt par trois panoramiques : les fiches (y 0), le poste (y 1600), la caisse (y 3200).
L'iPhone, Messages, le toucher et la page d'avis sont ceux de reputation/outils/iphone_avis.py (films 1 à 6), K 1,9.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, "/opt/vokio-ads/videos/reputation/outils")
import iphone_avis as IA  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
PAS = 1 / 15


def g(t):
    """Instant posé sur la grille des objets de papier (1/15 s)."""
    return round(round(t * 15) / 15, 4)


# ── minutage (secondes). Les objets de papier sont sur la grille de 1/15 s (g) ; « contact » = l'image où l'objet
#    touche le comptoir (le son y est attaché). Pose : 0,40 s ; reprise : 0,13 s de soulèvement + 0,33 s de départ. ──
M = dict(
    duree=22.0,
    pose=0.4, leve=g(0.13), part=g(0.33),
    fiches=dict(flacon=g(0.2), flacon_reprise=g(1.2), b=g(1.67), devinez=3.1, b_reprise=g(3.87), devinez_sortie=4.35),
    pan1=dict(debut=g(4.47), duree=0.7),
    poste=dict(ravies=5.15, bip=g(6.07), creux=g(6.33), oublient=6.45, sortie=7.2),
    pan2=dict(debut=g(7.27), duree=0.7),
    caisse=dict(legende=8.0, carte=g(8.07), numero=8.6, pas=0.06, prenom=9.5, pas_prenom=0.08, pleine=9.9, presse=10.1,
                note=10.25, ticket=g(9.73), carte_reprise=g(10.87), sortie=10.9),
    sms=dict(legende=11.2, tel=11.4, bulle=12.1, toucher=14.4, etoiles=15.15, sortie=16.45),
    resultat=dict(legende=16.85, fiche=g(17.0), compte=17.45, fin_compte=18.7, sortie=19.0, reprise=g(19.07)),
    fin=dict(halo=19.45, mot=19.55, sous=20.2, cta=20.6, site=20.95),
)
M["contacts"] = {
    "flacon": g(M["fiches"]["flacon"] + M["pose"]),
    "fiche_b": g(M["fiches"]["b"] + M["pose"]),
    "carte_app": g(M["caisse"]["carte"] + M["pose"]),
    "fiche_retour": g(M["resultat"]["fiche"] + M["pose"]),
}
DEBUT, FIN_COMPTE = 13, 41


def instants_compteur():
    """Instant de chaque nouvel avis (13 → 41) : inverse de la courbe sine.inOut (pas larges aux bouts, serrés au
    milieu), arrondi à l'image (1/30 s), jamais deux avis sur la même image (le compteur passe par chaque nombre).
    Lu par l'image ET par outils/son.py (un tic par avis)."""
    import math

    def f(x):
        return -(math.cos(math.pi * x) - 1) / 2
    t0, t1, n = M["resultat"]["compte"], M["resultat"]["fin_compte"], FIN_COMPTE - DEBUT
    out = []
    for k in range(1, n + 1):
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mi = (lo + hi) / 2
            lo, hi = (mi, hi) if f(mi) < k / n else (lo, mi)
        i = round((t0 + (t1 - t0) * hi) * 30)
        if out and i <= round(out[-1] * 30):
            i = round(out[-1] * 30) + 1
        out.append(round(i / 30, 4))
    assert out[-1] <= t1 + 0.04, out
    return out


M["tics"] = instants_compteur()

# ── étoile (même tracé que la page d'avis) ──
ETOILE = IA.ETOILE


def etoiles(note, taille=44):
    """Rangée de 5 étoiles de papier ; la dernière partiellement remplie si la note n'est pas entière."""
    out = []
    for k in range(5):
        part = max(0.0, min(1.0, note - k))
        fond = f'<path d="{ETOILE}" fill="#E4DCCD"/>' if part < 1 else ""
        # remplissage partiel : découpe sur la largeur réelle du tracé (x 5,4 à 94,6)
        cid = f"et-{int(note * 10)}-{k}"
        clip = (f'<clipPath id="{cid}"><rect x="0" y="0" width="{5.4 + 89.2 * part:.1f}" height="100"/></clipPath>' if 0 < part < 1 else "")
        plein = (f'<path d="{ETOILE}" fill="#EFA424"{f" clip-path=\"url(#{cid})\"" if clip else ""}/>' if part > 0 else "")
        out.append(f'<svg class="et" viewBox="0 0 100 100" width="{taille}" height="{taille}">{clip}{fond}{plein}</svg>')
    return "".join(out)


def fiche(id_, nom, note, l1, l2, i1=False, compteur=False):
    l1h = f'<em>{l1}</em>' if i1 else l1
    if compteur:
        # le compteur : une bande de tous les nombres de 13 à 41, qu'on fait défiler (jamais de texte réécrit)
        bande = "".join(f"<span>{n} avis.</span>" for n in range(DEBUT, FIN_COMPTE + 1))
        l2 = f'<span class="cpt"><span class="cpt-bande">{bande}</span></span>'
    return f"""<div class="obj fiche" id="{id_}">
      <div class="f-tete"><span class="f-nom">{nom}</span><span class="f-et">{etoiles(note)}</span></div>
      <p class="f-l serif">{l1h}</p>
      <p class="f-l serif">{l2}</p>
    </div>"""


# ── les objets de papier (SVG, une seule texture de papier en multiplication, ombres d'épaisseur entre couches) ──
def tex(sil, w, h):
    """Calque de texture : la même tuile papier, découpée par la silhouette de l'objet."""
    return f'<use href="#{sil}" fill="url(#tex-papier)" style="mix-blend-mode:multiply"/>'


FLACON = """<div class="obj" id="flacon"><svg viewBox="0 0 120 290" width="120" height="290">
      <defs><path id="sil-flacon" d="M36 0h48a10 10 0 0 1 10 10v140h-8v12h-52v-12h-8V10A10 10 0 0 1 36 0z M28 160h64a22 22 0 0 1 22 22v82a22 22 0 0 1-22 22H28a22 22 0 0 1-22-22v-82a22 22 0 0 1 22-22z"/></defs>
      <!-- verre épais (papier calque ivoire), vernis solaire dedans, reflet ; col ; long bouchon noir -->
      <rect class="c" x="6" y="160" width="108" height="126" rx="22" fill="#EFE8DC"/>
      <rect class="c" x="17" y="171" width="86" height="104" rx="14" fill="#E5701F"/>
      <rect class="c" x="25" y="182" width="9" height="74" rx="4.5" fill="#F6B98E"/>
      <rect class="c" x="36" y="146" width="48" height="18" rx="3" fill="#E9E2D6"/>
      <rect class="c" x="26" y="0" width="68" height="150" rx="10" fill="#262019"/>
      <rect class="c" x="35" y="10" width="9" height="128" rx="4.5" fill="#4A4239"/>
      {TEX}
    </svg></div>"""

# lampe LED vue de dessus : coque en arche (dos arrondi, ouverture devant), dôme, afficheur du minuteur, deux touches
LAMPE = """<div class="obj" id="lampe"><svg viewBox="0 0 690 560" width="690" height="560">
      <defs><path id="sil-lampe" d="M70 560H40a20 20 0 0 1-20-20V250C20 110 165 20 345 20s325 90 325 230v290a20 20 0 0 1-20 20h-30v-34H100v34z"/></defs>
      <use href="#sil-lampe" fill="#FFFDF8"/>
      <path class="c" d="M345 62c-150 0-276 80-276 196v262h552V258c0-116-126-196-276-196z" fill="#F7F3EA"/>
      <rect class="c" x="100" y="520" width="490" height="12" rx="4" fill="#E6DFD2"/>
      <rect id="interieur-off" x="100" y="532" width="490" height="28" fill="#CFC7B8"/>
      <rect id="interieur" x="100" y="532" width="490" height="28" fill="#F4F6FF"/>
      <rect class="c" x="262" y="300" width="166" height="96" rx="16" fill="#262019"/>
      <text id="minuteur" x="345" y="368" text-anchor="middle" font-family="Geist Mono" font-size="58" fill="#FFF7E6" letter-spacing="2">01</text>
      <circle class="c" cx="205" cy="348" r="22" fill="#ECE6DA"/>
      <circle class="c" cx="485" cy="348" r="22" fill="#ECE6DA"/>
      {TEX}
    </svg></div>"""

# repose-main : boudin de simili cuir noir, couture, creux laissé par le poignet
COUSSIN = """<div class="obj" id="coussin"><svg viewBox="0 0 780 300" width="780" height="300">
      <defs><rect id="sil-coussin" x="0" y="0" width="780" height="300" rx="150"/></defs>
      <use href="#sil-coussin" fill="#2B251F"/>
      <rect class="c" x="56" y="44" width="668" height="92" rx="46" fill="#3B342C"/>
      <rect x="22" y="22" width="736" height="256" rx="128" fill="none" stroke="#6F695F" stroke-width="3" stroke-dasharray="9 9" opacity=".75"/>
      <ellipse id="creux" cx="360" cy="158" rx="170" ry="74" fill="#16120E"/>
      <ellipse id="creux-bord" cx="352" cy="140" rx="150" ry="44" fill="#211C17"/>
      {TEX}
    </svg></div>"""

TICKET_L = [("t-nom", "Ongles Garance"), ("", "Pose gel"), ("t-tot", "10:42   35,00 €")]


def ticket():
    lignes = "".join(f'<p class="{c}">{t}</p>' for c, t in TICKET_L)
    return f'<div class="obj" id="ticket"><div class="t-papier">{lignes}</div></div>'


CSS = r"""
@font-face{font-family:"Geist Mono";font-weight:400;font-style:normal;font-display:block;src:url("assets/fonts/GeistMono-Regular.woff2") format("woff2");}
@font-face{font-family:"Geist";font-weight:400;font-style:normal;font-display:block;src:url("assets/fonts/Geist-Regular.woff2") format("woff2");}
@font-face{font-family:"Instrument Serif";font-weight:400;font-style:normal;font-display:block;src:url("assets/fonts/InstrumentSerif-Regular.woff2") format("woff2");}
@font-face{font-family:"Instrument Serif";font-weight:400;font-style:italic;font-display:block;src:url("assets/fonts/InstrumentSerif-Italic.woff2") format("woff2");}
@font-face{font-family:"Ticket";font-weight:700;font-style:normal;font-display:block;src:url("assets/fonts/DejaVuSansMono-Bold.ttf") format("truetype");}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#F4F1E8}
#root{position:relative;width:100%;height:100%;overflow:hidden;background:#F4F1E8;color:#262019;
      font-family:"Geist",system-ui,sans-serif;-webkit-font-smoothing:antialiased;font-kerning:normal}
.scene{position:absolute;inset:0}
.serif{font-family:"Instrument Serif",Georgia,serif;font-weight:400}
.m{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 .06em .14em;margin:0 -.06em -.14em}
.w{display:inline-block}

/* le comptoir : une longue table de papier ivoire, grain fixe ; la caméra la parcourt (trois postes) */
#fond,#table{position:absolute;left:0;top:0;width:1080px;height:5200px}
#fond{background:#F4F1E8 url("assets/textures/comptoir.png") 0 0/512px 512px;background-blend-mode:multiply}
/* tout objet posé : ombre portée réglée par 4 variables (posé : courte et nette ; tenu : longue et diffuse) */
.obj{position:absolute;--ox:3;--oy:5;--ob:6;--oa:.22;transform-origin:50% 50%;
     filter:drop-shadow(calc(var(--ox) * 1px) calc(var(--oy) * 1px) calc(var(--ob) * 1px) rgba(38,32,25,var(--oa)))}
.obj svg{display:block;overflow:visible}
/* épaisseur du papier entre deux couches d'un même objet */
.c{filter:drop-shadow(0 1.5px 1.2px rgba(38,32,25,.26))}

/* les fiches : cartes de papier épais, dans notre DA (jamais une interface Google) */
.fiche{width:820px;padding:36px 46px 40px;border-radius:7px;background:#FFFDF8 url("assets/textures/papier.png") 0 0/512px 512px;
       background-blend-mode:multiply}
.f-tete{display:flex;justify-content:space-between;align-items:center;height:48px}
.f-nom{font-size:36px;color:#6F695F;letter-spacing:-.005em}
.f-et{display:flex;gap:7px}
.f-et .et{filter:drop-shadow(0 1.2px 1px rgba(38,32,25,.28))}
.f-l{font-size:104px;line-height:1;letter-spacing:-.02em;margin-top:6px;white-space:nowrap}
.f-l:first-of-type{margin-top:26px}
.f-l em{font-style:italic}
.cpt{display:inline-block;height:104px;overflow:hidden;vertical-align:top}
.cpt-bande{display:flex;flex-direction:column}
.cpt-bande span{display:block;height:104px;line-height:104px}
#fiche-a{left:130px;top:395px;transform:rotate(-1.2deg)}
#fiche-b{left:120px;top:850px}
#fiche-a2{left:130px;top:3670px}

#flacon{left:740px;top:880px}
#lampe{left:195px;top:1600px}
#coussin{left:150px;top:1600px}
/* la flaque de lumière devant l'ouverture de la lampe (blanc froid des lampes LED), éteinte au bip */
#flaque{display:none}

/* le ticket de caisse : papier thermique, police de reçu (celle du film « Le ticket ») */
#ticket{left:520px;top:3200px}
.t-papier{width:372px;padding:30px 26px 46px;background:#FFFEFA url("assets/textures/papier.png") 0 0/512px 512px;background-blend-mode:multiply}
.t-papier p{font-family:"Ticket",monospace;font-weight:700;font-size:36px;line-height:50px;color:#2A2622;white-space:pre}
.t-papier .t-nom{font-size:38px}

/* la carte de l'app (vraie capture) posée sur le comptoir comme une carte de plus */
#form{position:absolute;left:118px;top:3200px;width:1050px;height:777px;overflow:hidden;border-radius:48px;
      border:3px solid rgba(38,32,25,.10);background:#F4F1E8;transform-origin:0 0}
#form img{display:block;position:absolute;left:0;top:0}

/* légendes : en haut, deux lignes, la seconde en italique (films 4 à 6) */
.situ{position:absolute;left:100px;right:140px;top:285px;font-size:76px;line-height:1.08;letter-spacing:-.014em}
.situ em{font-style:italic;display:block}

/* la fin (copie de la carte de fin des films 4 à 6, wordmark du site) */
#halo{position:absolute;left:-260px;top:-60px;width:1600px;height:1300px;
      background:radial-gradient(50% 50% at 50% 50%,rgba(239,164,36,.26) 0%,rgba(248,214,155,.22) 34%,rgba(245,198,119,.10) 62%,rgba(244,241,232,0) 100%)}
#fin{position:absolute;inset:0;text-align:center}
#fin > p{position:absolute;left:0;right:40px}
#mot{top:330px;font-size:236px;letter-spacing:-.045em;line-height:.9;display:flex;justify-content:center;align-items:baseline}
#mot .seg{display:inline-block;clip-path:inset(-30% -14% -30% -14%)}
#mot .i{position:relative;font-style:normal}
#mot-pt{position:absolute;left:63.5%;margin-left:-.055em;top:.13em;width:.11em;height:.11em;border-radius:50%;background:#EFA424}
#sous{top:565px;font-size:130px;line-height:1;font-style:italic;letter-spacing:-.02em}
#fin > p.cta-l{top:830px}
#cta{display:inline-block;padding:26px 48px;border-radius:999px;background:#262019;color:#F4F1E8;font-size:40px;white-space:nowrap}
#site{top:990px;font-family:"Geist Mono",monospace;font-size:42px;letter-spacing:.14em;color:#262019}
#mention{position:absolute;left:0;right:0;top:1840px;text-align:center;font-size:36px;line-height:1;color:#6F695F}
/* l'iPhone POSÉ à plat sur le comptoir : ombre de contact (pas l'ombre d'un objet qui flotte) */
#tel{--ox:3;--oy:6;--ob:10;--oa:.26;
     box-shadow:calc(var(--ox) * 1px) calc(var(--oy) * 1px) calc(var(--ob) * 1px) rgba(38,32,25,var(--oa)),0 1px 2px rgba(38,32,25,.18)!important}
"""


def mots(t, cls):
    return " ".join(f'<span class="m" data-layout-allow-overflow><span class="w {cls}">{w}</span></span>' for w in t.split(" "))


def situ(id_, l1, l2=None):
    em = f' <em>{mots(l2, "s2")}</em>' if l2 else ""
    return f'<p class="situ serif" id="{id_}"><span class="l1">{mots(l1, "s1")}</span>{em}</p>'


NB = " "   # espace fine insécable (avant « : »)
LEGENDES = dict(
    devinez=("Devinez qui on choisit.", None),
    ravies=("Vos clientes sont ravies.", "Elles oublient de le dire."),
    caisse=("À l’encaissement,", "son numéro."),
    sms=("Deux heures plus tard,", f"vernis sec{NB}:"),
    resultat=(f"En 2 mois{NB}:", None),
)

# texte EXACT du brief et de lib/avis.ts (espace ordinaire avant « : » dans le SMS envoyé) ; à l'écran, espace
# INSÉCABLE de même largeur : iOS ne coupe pas une ligne avant « : » (UAX 14, × IS), Chrome si, et « : » partait seul
# en début de ligne
SMS = "Bonjour Inès, merci pour votre visite. Votre avis compte beaucoup pour Ongles Garance\u00a0: "
K, TEL_GAUCHE, TEL_HAUT = 1.9, 128, 530


def iphone():
    s = M["sms"]
    css = (IA.CSS.replace("__HAUT__", str(TEL_HAUT)).replace("__K__", str(K)).replace("__GAUCHE__", str(TEL_GAUCHE))
           .replace("__KFR__", f"{K:g}".replace(".", ",")))
    html = (IA.HTML.replace("__DEBUT__", f"{s['tel'] - 0.05:g}").replace("__DUREE__", f"{round(s['sortie'] + 0.6 - s['tel'] + 0.05, 2):g}")
            .replace("__PISTE__", "9"))
    rempl = [
        ("Bonjour Claire, merci pour votre visite. Votre avis compte beaucoup pour l'Institut Camélia : ", SMS),
        ("https://vokio.fr/a/k7Qm2Xe", "https://vokio.fr/a/k7Qm2"),
        ('<p id="w-titre">Institut Camélia</p>', '<p id="w-titre">Ongles Garance</p>'),
        ('<span id="w-avatar">C</span><p id="w-nom">Claire Morel</p>', '<span id="w-avatar">I</span><p id="w-nom">Inès Morel</p>'),
    ]
    for a, b in rempl:
        assert html.count(a) == 1, a
        html = html.replace(a, b)
    assert "Camélia" not in html and "Claire" not in html
    tel = {k: s[k] for k in ("tel", "bulle", "toucher", "etoiles", "sortie")}
    js = (IA.JS.replace("__TEL__", str(tel).replace("'", "")).replace("__K__", str(K)).replace("__HORS__", "1450")
          .replace("__OMBRE__", f"{2 * K:g}").replace("__MENTION__", IA.MENTION))
    # le téléphone n'arrive plus en glissant du bas : il est POSÉ à plat par une main (de biais, un peu plus près de
    # l'objectif, ombre longue), dépasse à peine et se pose ; puis il est repris (soulevé) et part vers le bas
    entree = 'tl.fromTo("#tel", { y: 1450 }, { y: 0, duration: 0.75, ease: "power3.out" }, TEL.tel);'
    sortie = 'tl.to("#tel", { y: 1450, duration: 0.45, ease: "power2.in" }, TEL.sortie);'
    assert js.count(entree) == 1 and js.count(sortie) == 1
    js = js.replace(entree, """tl.set("#tel", { x: 150, y: 1150, rotation: 7, scale: 1.05, "--ox": 14, "--oy": 34, "--ob": 40, "--oa": 0.14 }, 0);   // état de repos avant l'entrée (seek dans n'importe quel ordre)
  tl.fromTo("#tel", { x: 150, y: 1150, rotation: 7, scale: 1.05 }, { x: 0, y: 0, rotation: 0, scale: 1, duration: 0.55, ease: "back.out(1.15)" }, TEL.tel);
  tl.fromTo("#tel", { "--ox": 14, "--oy": 34, "--ob": 40, "--oa": 0.14 }, { "--ox": 3, "--oy": 6, "--ob": 10, "--oa": 0.26, duration: 0.55, ease: "power2.in" }, TEL.tel);
  tl.fromTo("#tel", { scale: 0.992 }, { scale: 1, duration: 0.14, ease: "power1.out", immediateRender: false }, TEL.tel + 0.55);""")
    js = js.replace(sortie, """tl.fromTo("#tel", { scale: 1, "--ox": 3, "--oy": 6, "--ob": 10, "--oa": 0.26 }, { scale: 1.035, "--ox": 12, "--oy": 30, "--ob": 36, "--oa": 0.15, duration: 0.14, ease: "power2.out", immediateRender: false }, TEL.sortie);
  tl.fromTo("#tel", { x: 0, y: 0, rotation: 0 }, { x: 90, y: 1450, rotation: 5, duration: 0.42, ease: "power3.in", immediateRender: false }, TEL.sortie + 0.12);""")
    # le doigt passe sur les étoiles : déjà au point (02/12) ; la mention s'efface pendant le téléphone (IA.MENTION)
    return css, html, js


def page():
    css_tel, html_tel, js_tel = iphone()
    d = M["duree"]
    F, P, C, S, R, Fi = M["fiches"], M["poste"], M["caisse"], M["sms"], M["resultat"], M["fin"]
    sil = {"flacon": "sil-flacon", "lampe": "sil-lampe", "coussin": "sil-coussin"}
    obj = {n: v.replace("{TEX}", tex(sil[n], 0, 0)) for n, v in (("flacon", FLACON), ("lampe", LAMPE), ("coussin", COUSSIN))}
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Vokio Réputation · Style A · Nature morte · onglerie</title>
<!-- Fabriqué par outils/fabriquer.py (12/12/2026) : NE PAS éditer à la main. Comptoir vu de dessus, objets en papier
     découpé posés par une main hors champ (15 i/s), texte, app et iPhone à 30 i/s. Établissement fictif. -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}{css_tel}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
  <pattern id="tex-papier" patternUnits="userSpaceOnUse" width="512" height="512"><image href="assets/textures/papier.png" width="512" height="512"/></pattern>
</defs></svg>
<div id="root" data-composition-id="main" data-start="0" data-duration="{d}" data-width="1080" data-height="1920">

  <!-- le comptoir (le papier seul), puis la mention, puis ce qui est posé dessus : un objet qui passe couvre la mention -->
  <section id="s-fond" class="scene clip" data-start="0" data-duration="{d}" data-track-index="2">
    <div id="fond"></div>
  </section>

  <section id="s-mention" class="scene clip" data-start="0" data-duration="{d}" data-track-index="8">
    <p id="mention">Établissement fictif</p>
  </section>

  <section id="s-table" class="scene clip" data-start="0" data-duration="{d}" data-track-index="0">
    <div id="table">
      {fiche("fiche-a", "Ongles Garance", 5.0, "5,0 étoiles.", "13 avis.")}
      {obj["flacon"]}
      {fiche("fiche-b", "Nail Studio Lys", 4.8, f"La voisine{NB}:", "4,8 et 212 avis.", i1=True)}
      {obj["coussin"]}
      <div id="flaque"></div>
      {obj["lampe"]}
      {ticket()}
      <div class="obj" id="form"><img id="planche" src="assets/captures/saisie-planche-ines.png" alt=""></div>
      {fiche("fiche-a2", "Ongles Garance", 5.0, "5,0 étoiles.", "", compteur=True)}
    </div>
  </section>

  <section id="s-legendes" class="scene clip" data-start="0" data-duration="{d}" data-track-index="1">
    {situ("situ-devinez", *LEGENDES["devinez"])}
    {situ("situ-ravies", *LEGENDES["ravies"])}
    {situ("situ-caisse", *LEGENDES["caisse"])}
    {situ("situ-sms", *LEGENDES["sms"])}
    {situ("situ-resultat", *LEGENDES["resultat"])}
  </section>

  <section id="s-fin" class="scene clip" data-start="{Fi['halo'] - 0.05:g}" data-duration="{round(d - Fi['halo'] + 0.05, 2):g}" data-track-index="6">
    <div id="halo"></div>
    <div id="fin">
      <p id="mot" class="serif"><span class="seg" id="mot-a">Vok</span><span class="seg i" id="mot-i">ı<span id="mot-pt"></span></span><span class="seg" id="mot-o">o</span></p>
      <p id="sous" class="serif"><span class="m" data-layout-allow-overflow><span class="w r">Réputation</span></span></p>
      <p class="cta-l"><span id="cta">Dès 19,99&nbsp;€ par mois</span></p>
      <p id="site">vokio.fr/avis</p>
    </div>
  </section>

{html_tel}</div>
<script>
(function(){{
  const M = {json.dumps(M)};
  const tl = gsap.timeline({{ paused: true }});
  const P3o = "power3.out", P3i = "power3.in";
  // ── cadence « à pas » des objets de papier : la valeur n'avance que toutes les 1/15 s (image tenue deux fois) ──
  const PAS = 1 / 15;
  const apas = (nom, d) => {{
    const e = gsap.parseEase(nom);
    return p => (p >= 1 ? 1 : p <= 0 ? 0 : e(Math.min(1, Math.floor(p * d / PAS + 1e-6) * PAS / d)));
  }};
  const POSE = {{ "--ox": 3, "--oy": 5, "--ob": 6, "--oa": 0.22 }};
  const TENU = {{ "--ox": 12, "--oy": 30, "--ob": 34, "--oa": 0.13 }};
  // posé par une main hors champ : arrive de (dx, dy) un peu tourné et plus près de l'objectif, dépasse à peine,
  // l'échelle redescend au contact, petit écrasement, l'ombre se resserre
  const pose = (sel, t, dx, dy, r, dr) => {{
    const D = M.pose;
    tl.set(sel, {{ autoAlpha: 0 }}, 0);
    tl.set(sel, {{ autoAlpha: 1 }}, t);
    tl.fromTo(sel, {{ x: dx, y: dy, rotation: r + dr }}, {{ x: 0, y: 0, rotation: r, duration: D, ease: apas("back.out(1.1)", D), immediateRender: false }}, t);
    tl.fromTo(sel, {{ scale: 1.05 }}, {{ scale: 1, duration: D, ease: apas("power2.in", D), immediateRender: false }}, t);
    tl.fromTo(sel, {{ ...TENU }}, {{ ...POSE, duration: D, ease: apas("power2.in", D), immediateRender: false }}, t);
    tl.fromTo(sel, {{ scale: 0.988 }}, {{ scale: 1, duration: 2 * PAS, ease: apas("power1.out", 2 * PAS), immediateRender: false }}, t + D);
  }};
  // repris : soulevé sur place (ombre qui s'allonge), puis emporté vers (dx, dy)
  const reprend = (sel, t, dx, dy, r, dr) => {{
    const L = M.leve, A = M.part;
    tl.fromTo(sel, {{ scale: 1, ...POSE }}, {{ scale: 1.04, ...TENU, duration: L, ease: apas("power2.out", L), immediateRender: false }}, t);
    tl.fromTo(sel, {{ x: 0, y: 0, rotation: r }}, {{ x: dx, y: dy, rotation: r + dr, duration: A, ease: apas("power3.in", A), immediateRender: false }}, t + L);
    tl.set(sel, {{ autoAlpha: 0 }}, t + L + A);
  }};
  // ── légendes : mot par mot sous leur cache (30 i/s) ──
  const entre = (id, t, t2) => {{
    tl.fromTo(`#${{id}} .s1`, {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.6, ease: P3o, stagger: 0.06, immediateRender: false }}, t);
    if (document.getElementById(id).querySelector(".s2"))
      tl.fromTo(`#${{id}} .s2`, {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.65, ease: P3o, stagger: 0.06, immediateRender: false }}, t2 === undefined ? t + 0.28 : t2);
  }};
  const sort = (sel, t) => tl.fromTo(sel, {{ y: 0, opacity: 1 }}, {{ y: -50, opacity: 0, duration: 0.35, ease: P3i, stagger: 0.04, immediateRender: false }}, t);
  document.querySelectorAll(".situ .w").forEach(w => gsap.set(w, {{ yPercent: 160 }}));

  // 1 · l'accroche : la fiche d'Ongles Garance est déjà posée (image 0) ; on pose un flacon de vernis à côté
  tl.set("#fiche-a", {{ rotation: -1.2 }}, 0);
  pose("#flacon", M.fiches.flacon, 420, 140, 24, 14);
  // 2 · la voisine : le flacon est repris, sa fiche est posée sous la nôtre
  reprend("#flacon", M.fiches.flacon_reprise, 520, 60, 24, 10);
  pose("#fiche-b", M.fiches.b, 160, 760, 1.4, 5);
  // 3 · « Devinez qui on choisit. » : c'est sa fiche qu'on emporte
  entre("situ-devinez", M.fiches.devinez);
  reprend("#fiche-b", M.fiches.b_reprise, 640, -1050, 1.4, 9);
  sort("#situ-devinez", M.fiches.devinez_sortie);

  // panoramiques : la caméra parcourt le comptoir
  // (la caméra glisse en continu, à 30 i/s : à pas, un déplacement de 1 600 px faisait des sauts de 300 px)
  const pan = (t, d, y0, y1) => tl.fromTo(["#fond", "#table"], {{ y: y0 }}, {{ y: y1, duration: d, ease: "power3.inOut", immediateRender: false }}, t);
  tl.set(["#fond", "#table"], {{ y: 0 }}, 0);
  pan(M.pan1.debut, M.pan1.duree, 0, -1600);

  // 4 · le poste : lampe allumée, minuteur à 1, le poignet encore sur le repose-main ; bip, la lampe s'éteint
  gsap.set("#lampe", {{ y: 470 }}); gsap.set("#coussin", {{ y: 930 }}); gsap.set("#flaque", {{ y: 900 }});
  entre("situ-ravies", M.poste.ravies, M.poste.oublient);   // la seconde ligne attend le bip et la main qui part
  const minuteur = document.getElementById("minuteur");
  // le chiffre du minuteur : trois textes superposés, un seul visible (jamais de texte réécrit au rendu)
  ["00", "60"].forEach((v, k) => {{ const c = minuteur.cloneNode(); c.id = "minuteur-" + v; c.textContent = v; c.setAttribute("opacity", "0"); minuteur.after(c); }});
  tl.set("#minuteur", {{ opacity: 1 }}, 0);
  tl.set("#minuteur", {{ opacity: 0 }}, M.poste.bip);
  tl.set("#minuteur-00", {{ opacity: 1 }}, M.poste.bip);
  tl.set("#minuteur-00", {{ opacity: 0 }}, M.poste.bip + 0.4);
  tl.set("#minuteur-60", {{ opacity: 1 }}, M.poste.bip + 0.4);
  tl.set(["#interieur"], {{ visibility: "visible" }}, 0);
  tl.set(["#interieur"], {{ visibility: "hidden" }}, M.poste.bip);
  // la cliente retire sa main : le creux du repose-main se regonfle (à pas)
  tl.fromTo(["#creux", "#creux-bord"], {{ opacity: 1 }}, {{ opacity: 0, duration: 0.53, ease: apas("power2.out", 0.53), immediateRender: false }}, M.poste.creux);
  tl.fromTo("#coussin", {{ scaleY: 0.985 }}, {{ scaleY: 1, duration: 0.53, ease: apas("back.out(2)", 0.53), immediateRender: false }}, M.poste.creux);
  sort("#situ-ravies", M.poste.sortie);
  pan(M.pan2.debut, M.pan2.duree, -1600, -3200);

  // 5 · la caisse : le ticket est là, la carte de l'app est posée dessus ; numéro, prénom, bouton
  gsap.set("#ticket", {{ y: 1110, rotation: -3 }});
  gsap.set("#form", {{ y: 520, scale: 0.78 }});
  entre("situ-caisse", M.caisse.legende);
  {{
    const D = M.pose, t = M.caisse.carte;
    tl.set("#form", {{ autoAlpha: 0 }}, 0);
    tl.set("#form", {{ autoAlpha: 1 }}, t);
    tl.fromTo("#form", {{ x: -140, y: 520 + 700, rotation: -5 }}, {{ x: 0, y: 520, rotation: 0, duration: D, ease: apas("back.out(1.25)", D), immediateRender: false }}, t);
    tl.fromTo("#form", {{ scale: 0.78 * 1.05, ...TENU }}, {{ scale: 0.78, ...POSE, duration: D, ease: apas("power2.in", D), immediateRender: false }}, t);
  }}
  const H = 858, ETATS = 22;
  const montre = (k, t) => tl.set("#planche", {{ y: -H * k }}, t);
  tl.set("#planche", {{ y: 0 }}, 0);
  for (let n = 1; n <= 14; n++) montre(n, M.caisse.numero + M.caisse.pas * (n - 1));
  for (let n = 15; n <= 18; n++) montre(n, M.caisse.prenom + M.caisse.pas_prenom * (n - 15));
  montre(19, M.caisse.pleine);
  montre(20, M.caisse.presse);
  montre(21, M.caisse.note);
  tl.fromTo("#form", {{ height: 777 }}, {{ height: 861, duration: 0.3, ease: P3o, immediateRender: false }}, M.caisse.note);
  // la cliente s'en va avec son ticket : il est tiré de sous la carte, juste après son prénom (avant que la carte
  // ne s'allonge pour « C’est noté… » : sinon le bord de la carte coupait la 1re ligne du ticket)
  {{
    const t = M.caisse.ticket, A = 0.4;
    tl.fromTo("#ticket", {{ x: 0, y: 1110, rotation: -3 }}, {{ x: 420, y: 1600, rotation: 8, duration: A, ease: apas("power3.in", A), immediateRender: false }}, t);
    tl.set("#ticket", {{ autoAlpha: 0 }}, t + A);
  }}
  {{
    const t = M.caisse.carte_reprise, L = M.leve, A = M.part;
    tl.fromTo("#form", {{ scale: 0.78, ...POSE }}, {{ scale: 0.78 * 1.04, ...TENU, duration: L, ease: apas("power2.out", L), immediateRender: false }}, t);
    tl.fromTo("#form", {{ x: 0, y: 520, rotation: 0 }}, {{ x: -900, y: 520 + 180, rotation: -8, duration: A, ease: apas("power3.in", A), immediateRender: false }}, t + L);
    tl.set("#form", {{ autoAlpha: 0 }}, t + L + A);
  }}
  sort("#situ-caisse", M.caisse.sortie);

  // 6 · deux heures plus tard : l'iPhone posé à plat, le SMS, le toucher, les étoiles
  entre("situ-sms", M.sms.legende);
  sort("#situ-sms", M.sms.sortie);

  // 7 · en 2 mois : la fiche revient, le compteur monte de 13 à 41 (lent, rapide, lent)
  entre("situ-resultat", M.resultat.legende);
  pose("#fiche-a2", M.resultat.fiche, -120, 820, -1.2, -6);
  tl.set(".cpt-bande", {{ y: 0 }}, 0);
  // un nouvel avis à chaque instant de M.tics (outils/fabriquer.py, instants_compteur : lent, rapide, lent)
  // (posé 5 ms avant l'image : à l'instant exact, l'arrondi faisait parfois tomber le changement sur l'image suivante)
  M.tics.forEach((t, k) => tl.set(".cpt-bande", {{ y: -104 * (k + 1) }}, t - 0.005));
  sort("#situ-resultat", M.resultat.sortie);
  reprend("#fiche-a2", M.resultat.reprise, 0, -1100, -1.2, -4);

  // 8 · la fin
  tl.fromTo("#halo", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 1.3, ease: "sine.out" }}, M.fin.halo);
  tl.fromTo("#mot-a", {{ clipPath: "inset(-30% 114% -30% -14%)" }}, {{ clipPath: "inset(-30% -14% -30% -14%)", duration: 0.7, ease: P3o }}, M.fin.mot);
  tl.fromTo(["#mot-i", "#mot-o"], {{ clipPath: "inset(-30% 114% -30% -14%)" }}, {{ clipPath: "inset(-30% -14% -30% -14%)", duration: 0.42, ease: P3o, stagger: 0.11 }}, M.fin.mot + 0.42);
  tl.fromTo("#mot-pt", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: P3o }}, M.fin.mot + 0.9);
  tl.fromTo("#sous .r", {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.7, ease: P3o }}, M.fin.sous);
  tl.fromTo("#cta", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: P3o }}, M.fin.cta);
  tl.fromTo("#site", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "power2.out" }}, M.fin.site);
  tl.to({{}}, {{ duration: 0.01 }}, {d - 0.01:g});
{js_tel}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["main"] = tl;
}})();
</script>
</body>
</html>
"""
    return html


if __name__ == "__main__":
    (ICI / "index.html").write_text(page())
    (ICI / "minutage.json").write_text(json.dumps(M, ensure_ascii=False, indent=1))
    print("écrit", ICI / "index.html", M["duree"], "s")
