#!/usr/bin/env python3
"""Pubs courtes Vokio Réputation n° 4, 5 et 6 (02/12/2026, demande de Florian : « très efficace, cibler d'entrée »).

    python3 /opt/vokio-ads/videos/reputation/outils/courtes.py              # écrit les 3 projets (index.html + minutage.json + assets)
    python3 /opt/vokio-ads/videos/reputation/outils/courtes.py addition     # un seul

Trois films de 15 à 18 s, 9:16, même corps et trois accroches qui QUALIFIENT la cible dès la 1re image :
  addition  · « Restaurateurs, » + l'addition de La Table des Halles ; preuve propre au métier : jamais de SMS la nuit
  question  · « Coiffeurs, » + la phrase qu'on n'ose pas dire à la caisse (« Vous pourriez nous laisser un avis ? »)
  nuancier  · « Prothésistes ongulaires, » + le nuancier de vernis en éventail
Corps commun : la vraie saisie de app.vokio.fr (planche des films 1 et 2), le SMS dans le VRAI iPhone du film n° 3
(CSS, balisage et animation repris de outils/iphone_avis.py, K = 1,9 pour tenir dans les zones de sécurité), le toucher
du lien, la page d'avis aux 5 étoiles, la fin « Dès 19,99 € par mois · 14 jours d'essai », vokio.fr/avis.

ZONES DE SÉCURITÉ (en 1080 × 1920) : Meta Reels 14 % haut (269 px), 35 % bas (672 px, donc rien d'important sous
y 1248), 6 % côtés (65 px) ; TikTok, marges prudentes 250 haut, 660 bas, 100 gauche, 140 droite. Tout ce qui compte
tient dans x 100-940, y 270-1248. Le bas de l'iPhone (champ de texte, « Publier ») déborde dessous : décor, pas message.

Le minutage de chaque film (en secondes) est écrit dans <film>/minutage.json, que outils/son_courtes.py relit : image et
son partent de la même source. Les assets (polices, planche, textures) sont copiés depuis ticket/assets (non versionnés).
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import iphone_avis as IA  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
K = 1.9                      # px par point iOS : écran 393 pt → 747 px, texte du SMS 19 pt → 36 px
TEL_GAUCHE = 128             # iPhone de 808 px : x 128-936 (écran 158-906), dans la zone TikTok 100-940
TEL_HAUT = 530
SMS = "Bonjour Claire, merci pour votre visite. Votre avis compte beaucoup pour {nom} : "

# Légende du geste à 2,56 s dans « question » et « nuancier » (audit du 02/12) : à 2,45 s l'accent du « À » de
# « À l'encaissement » apparaissait sous le titre qui s'efface (même endroit, top 285) ; le titre finit son fondu à
# 2,55 s (sortie 2,2 + 0,35), la légende entre après. Aucun son n'est attaché à la légende.
# états de la planche (outils/preparer.py des films 1 et 2) : saisie-00…20, pleine, presse, note ; 858 px par état
H_ETAT = 858


def corps_commun(g):
    """Minutage du corps à partir de l'instant g où l'accroche s'en va (B et C) ; A ajoute la nuit."""
    return g


FILMS = {
    "addition": dict(
        titre="Restaurateurs · L'addition", cible="Restaurateurs", bpm=96, nom="La Table des Halles",
        heure="10:00", duree=20.0,
        accroche=dict(swap=1.25, sortie=2.3),
        # 07/12 (Florian : « on ne voit pas l'action faite lors du clic ») : « C’est noté : le SMS partira demain à 10:00. »
        # 0,15 s après le clic et 0,7 s à l'écran comme les films 5 et 6 (planche de outils/note_demain.py) ; les 0,2 s
        # sont pris sur l'entrée de la nuit (légende et horloge +0,2 s, roulement et sons inchangés)
        planche="saisie-planche-demain.png",
        geste=dict(legende=2.6, carte=2.9, numero=3.3, pas=0.06, prenom=4.2, pas_prenom=0.07, pleine=4.65, presse=4.9,
                   note=5.05, sortie=5.75),
        nuit=dict(legende=6.05, horloge=6.15, roule=6.9, sortie=8.2),
        sms=dict(legende=8.45, tel=8.55, bulle=9.25, legende2=11.9, toucher=12.25, etoiles=13.0, sortie=14.8),
        fin=dict(halo=15.05, mot=15.25, sous=16.0, phrase=16.6, cta=17.4, site=18.0),
        legendes=dict(geste=("À l'encaissement,", "son numéro."), sms=("Le lendemain,", "elle reçoit ce SMS."),
                      etoiles=("Un toucher sur le lien,", "elle laisse son avis."),
                      nuit=("Addition réglée à 21 h 40 ?", "Le SMS attend 10 h.")),
        phrase="Une table, un avis.",
    ),
    "question": dict(
        titre="Coiffeurs · La question", cible="Coiffeurs", bpm=100, nom="le Salon Marchand", titre_page="Salon Marchand",
        heure="12:42", duree=17.4,
        accroche=dict(swap=1.2, sortie=2.2),
        geste=dict(legende=2.56, carte=2.75, numero=3.15, pas=0.06, prenom=4.05, pas_prenom=0.07, pleine=4.5, presse=4.75,
                   note=4.9, sortie=5.6),
        sms=dict(legende=5.85, tel=5.95, bulle=6.65, legende2=9.4, toucher=9.75, etoiles=10.5, sortie=11.95),
        fin=dict(halo=12.1, mot=12.3, sous=13.05, phrase=13.65, cta=14.45, site=15.05),
        legendes=dict(geste=("À l'encaissement,", "son numéro."), sms=("Deux heures plus tard,", "elle reçoit ce SMS."),
                      etoiles=("Un toucher sur le lien,", "elle laisse son avis.")),
        phrase="Une coupe, un avis.",
    ),
    "nuancier": dict(
        titre="Prothésistes ongulaires · Le nuancier", cible="Prothésistes ongulaires", bpm=100, nom="L'Atelier des Ongles",
        heure="12:42", duree=17.4,
        accroche=dict(swap=1.2, sortie=2.2),
        geste=dict(legende=2.56, carte=2.75, numero=3.15, pas=0.06, prenom=4.05, pas_prenom=0.07, pleine=4.5, presse=4.75,
                   note=4.9, sortie=5.6),
        sms=dict(legende=5.85, tel=5.95, bulle=6.65, legende2=9.4, toucher=9.75, etoiles=10.5, sortie=11.95),
        fin=dict(halo=12.1, mot=12.3, sous=13.05, phrase=13.65, cta=14.45, site=15.05),
        legendes=dict(geste=("À l'encaissement,", "son numéro."), sms=("Deux heures plus tard,", "elle reçoit ce SMS."),
                      etoiles=("Un toucher sur le lien,", "elle laisse son avis.")),
        phrase="Une pose, un avis.",
    ),
}

# ── l'addition (police de reçu du film n° 3, 26 colonnes) ──────────────────────────────────────────────────────────
COLS = 26


def ligne(g, d=""):
    return g + " " * max(1, COLS - len(g) - len(d)) + d


ADDITION = [
    ("titre", "LA TABLE DES HALLES"),
    ("r", ligne("Table 7", "2 couverts")),
    ("r", ligne("mar. 01/12/2026", "21:40")),
    ("r", "-" * COLS),
    ("r", ligne("2 Menu du jour", "38,00")),
    ("r", ligne("1 Pichet de rouge", "14,00")),
    ("r", ligne("2 Café", "4,40")),
    ("r", "-" * COLS),
    ("total", ligne("TOTAL", "56,40 €")),
]

# ── le nuancier : 7 capsules de vernis en éventail autour d'un anneau ───────────────────────────────────────────────
VERNIS = ["#E9CBB8", "#F3A6B0", "#E0465A", "#8E1F33", "#FF8A6B", "#B7A2DA", "#2B2523"]

CSS_COMMUN = r"""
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
.m{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 .06em .14em;margin:0 -.06em -.14em}
.w{display:inline-block}
.serif{font-family:"Instrument Serif",Georgia,serif;font-weight:400}

/* l'accroche : la cible nommée en tête, présente dès la première image (zone sûre : y >= 270, x 100-940) */
#acc-t{position:absolute;left:100px;right:140px;top:280px;font-size:168px;line-height:.95;letter-spacing:-.03em}
.bascule{position:absolute;left:100px;right:140px;font-size:80px;line-height:1.1;letter-spacing:-.014em;font-style:italic;height:1.25em;overflow:hidden}
.bascule span{position:absolute;left:0;top:0;white-space:nowrap}

/* légendes du corps : deux lignes, la seconde en italique */
.situ{position:absolute;left:100px;right:140px;top:285px;font-size:76px;line-height:1.08;letter-spacing:-.014em}
.situ em{font-style:italic;display:block}

/* la vraie saisie de app.vokio.fr : une planche de tous les états, qu'on fait défiler (jamais d'image à décoder) */
.carte{position:absolute;overflow:hidden;border-radius:48px;border:3px solid rgba(38,32,25,.10);
       background:#F4F1E8;box-shadow:0 3px 9px rgba(38,32,25,.06),0 18px 40px rgba(38,32,25,.06);transform-origin:0 0}
.carte img{display:block;position:absolute;left:0;top:0}
#form{left:118px;top:560px;width:1050px;height:777px;transform:scale(.78)}

/* la fin, resserrée dans la zone sûre (y 270-1248) */
#halo{position:absolute;left:-260px;top:-60px;width:1600px;height:1300px;
      background:radial-gradient(50% 50% at 50% 50%,rgba(239,164,36,.30) 0%,rgba(248,214,155,.26) 34%,rgba(245,198,119,.12) 62%,rgba(244,241,232,0) 100%)}
#fin{position:absolute;inset:0;text-align:center}
#fin > p{position:absolute;left:0;right:40px}
#mot{top:300px;font-size:236px;letter-spacing:-.045em;line-height:.9;display:flex;justify-content:center;align-items:baseline}
#mot .seg{display:inline-block;clip-path:inset(-30% -14% -30% -14%)}
#mot .i{position:relative;font-style:normal}
#mot-pt{position:absolute;left:63.5%;margin-left:-.055em;top:.13em;width:.11em;height:.11em;border-radius:50%;background:#EFA424}
#sous{top:535px;font-size:130px;line-height:1;font-style:italic;letter-spacing:-.02em}
#phrase{top:745px;font-size:96px;line-height:1.08;letter-spacing:-.012em}
#fin > p.cta-l{top:905px}
#cta{display:inline-block;padding:26px 44px;border-radius:999px;background:#262019;color:#F4F1E8;font-size:37px;white-space:nowrap}
/* adresse en minuscules (02/12) : https://vokio.fr/AVIS répond 404, le chemin est sensible à la casse */
#site{top:1050px;font-family:"Geist Mono",monospace;font-size:42px;letter-spacing:.14em;color:#262019}
/* mention « Établissement fictif » EN CONTINU (06/12, décision de Florian : comme les films 1 et 2) : même texte, taille,
   couleur et position (top 1840, sous la zone sûre, informative) ; elle s'efface pendant que l'iPhone est là */
#mention{position:absolute;left:0;right:0;top:1840px;text-align:center;font-size:36px;line-height:1;color:#6F695F}
"""

CSS_ADDITION = r"""
/* l'addition : ticket thermique (textures du film n° 3), posé de biais */
#addition{position:absolute;left:170px;top:655px;width:720px;transform:rotate(-2deg);transform-origin:50% 0;
          filter:drop-shadow(0 2px 2px rgba(38,32,25,.10)) drop-shadow(0 16px 26px rgba(38,32,25,.12))}
#addition .papier{position:relative;width:720px;padding:34px 28px 40px;background:#FAF8F2 url("assets/textures/papier.png") 0 0/960px auto}
#addition .encre{color:#211F1B;font-family:"Ticket",monospace;font-weight:700;font-size:40px;line-height:50px;white-space:pre;
          -webkit-mask-image:url("assets/textures/encre.png");mask-image:url("assets/textures/encre.png");-webkit-mask-size:886px auto;mask-size:886px auto;filter:blur(.3px)}
#addition .titre{font-size:56px;line-height:72px;text-align:center;letter-spacing:-.02em}
#addition .total{font-size:40px;line-height:58px}
#acc-s{top:470px}
/* la nuit : l'heure de l'addition qui roule jusqu'à 10:00 le lendemain */
#horloge{position:absolute;left:100px;top:560px;height:300px;display:flex;align-items:flex-start;
         font-size:300px;line-height:300px;letter-spacing:-.03em}
.col{height:300px;overflow:hidden;clip-path:inset(0 -10% 0 -10%)}
.bande{display:flex;flex-direction:column}
.bande span{display:block;height:300px;text-align:center}
#dp{padding:0 .02em;height:300px}
#lendemain{position:absolute;left:104px;top:905px;font-family:"Geist Mono",monospace;font-size:40px;letter-spacing:.14em;text-transform:uppercase;color:#6F695F}
"""

CSS_QUESTION = r"""
/* la phrase qu'on n'ose pas dire, dans une bulle de parole (pas une bulle d'iMessage), puis rayée en orange */
#bulle-q{position:absolute;left:100px;width:840px;top:520px;padding:54px 60px 60px;background:#FFFDF8;border-radius:56px;
         border:3px solid rgba(38,32,25,.10);box-shadow:0 3px 9px rgba(38,32,25,.06),0 22px 44px rgba(38,32,25,.08)}
#bulle-q::after{content:"";position:absolute;left:86px;bottom:-34px;width:60px;height:60px;background:#FFFDF8;
         border-right:3px solid rgba(38,32,25,.10);border-bottom:3px solid rgba(38,32,25,.10);transform:skewX(28deg) rotate(45deg);border-radius:0 0 12px 0}
#bulle-q p{position:relative;font-size:92px;line-height:1.06;letter-spacing:-.016em}
.lg{position:relative;display:inline-block}
.rature{position:absolute;left:-10px;right:-10px;top:50%;height:12px;margin-top:-4px;border-radius:6px;background:#EFA424;transform-origin:0 50%;transform:scaleX(0)}
#acc-s{top:1110px}
"""

CSS_NUANCIER = r"""
#acc-t{font-size:150px}
/* le nuancier de vernis : capsules en amande sur leurs tiges, tenues par un anneau */
#eventail{position:absolute;left:0;top:0;width:1080px;height:1920px}
.capsule{position:absolute;left:503px;top:640px;width:74px;height:420px;transform-origin:37px 410px}
.tige{position:absolute;left:31px;top:150px;width:12px;height:260px;border-radius:6px;background:linear-gradient(90deg,rgba(255,255,255,.75),rgba(225,218,205,.9))}
.ongle{position:absolute;left:0;top:0;width:74px;height:170px;border-radius:37px 37px 30px 30px / 70px 70px 26px 26px;
       box-shadow:inset -8px -10px 18px rgba(0,0,0,.16),0 6px 14px rgba(38,32,25,.16)}
.ongle::after{content:"";position:absolute;left:15px;top:18px;width:14px;height:92px;border-radius:7px;background:linear-gradient(rgba(255,255,255,.65),rgba(255,255,255,0))}
#anneau{position:absolute;left:516px;top:1022px;width:48px;height:48px;border-radius:50%;border:9px solid #B9B2A6;background:#F4F1E8;
        box-shadow:0 3px 8px rgba(38,32,25,.2)}
#acc-s{top:1110px}
"""


def mots(t, cls):
    return " ".join(f'<span class="m" data-layout-allow-overflow><span class="w {cls}">{w}</span></span>' for w in t.split(" "))


def situ(id_, l1, l2):
    return (f'<p class="situ serif" id="{id_}"><span class="l1">{mots(l1, "s1")}</span> '
            f'<em>{mots(l2, "s2")}</em></p>')


def accroche_html(film, F):
    if film == "addition":
        rangs = []
        for genre, t in ADDITION:
            rangs.append(f'<div class="{genre}">{t}</div>' if genre != "r" else f"<div>{t}</div>")
        return ('<p id="acc-t" class="serif">Restaurateurs,</p>\n'
                '    <p class="bascule serif" id="acc-s"><span id="v1">ils ont tout fini.</span><span id="v2">Et sur Google ? Rien.</span></p>\n'
                f'    <div id="addition"><div class="papier"><div class="encre">{"".join(rangs)}</div></div></div>')
    if film == "question":
        lg = ["« Vous pourriez", "nous laisser", "un avis ? »"]
        return ('<p id="acc-t" class="serif">Coiffeurs,</p>\n'
                '    <div id="bulle-q"><p class="serif">'
                + "<br>".join(f'<span class="lg">{t}<i class="rature" id="r{k}"></i></span>' for k, t in enumerate(lg))
                + '</p></div>\n'
                '    <p class="bascule serif" id="acc-s"><span id="v1">On n\'ose jamais la dire.</span>'
                '<span id="v2">Ne la dites plus.</span></p>')
    caps = "".join(f'<div class="capsule" id="cap{k}"><i class="tige"></i><i class="ongle" style="background:{c}"></i></div>'
                   for k, c in enumerate(VERNIS))
    return ('<p id="acc-t" class="serif">Prothésistes<br>ongulaires,</p>\n'
            f'    <div id="eventail">{caps}<i id="anneau"></i></div>\n'
            '    <p class="bascule serif" id="acc-s"><span id="v1">Elle adore sa couleur.</span>'
            '<span id="v2">Google n\'en sait rien.</span></p>')


def accroche_js(film, F):
    a = F["accroche"]
    js = [f'  // 0 · l\'accroche, entière dès la première image ; la seconde ligne bascule à {a["swap"]} s',
          '  tl.set("#v2", { yPercent: 130 }, 0);',
          f'  tl.to("#v1", {{ yPercent: -130, duration: 0.45, ease: P3i }}, {a["swap"] - 0.2});',
          f'  tl.to("#v2", {{ yPercent: 0, duration: 0.55, ease: P3o }}, {a["swap"] + 0.1});']
    if film == "addition":
        js += [f'  tl.fromTo("#addition", {{ rotation: -2, y: 0 }}, {{ rotation: -1, y: -14, duration: {a["sortie"]}, ease: "sine.inOut" }}, 0);',
               f'  sort(["#acc-t", "#acc-s"], {a["sortie"]});',
               f'  tl.to("#addition", {{ y: 1300, rotation: 4, duration: 0.55, ease: P3i }}, {a["sortie"] - 0.05});']
    elif film == "question":
        # la rature : un trait orange par ligne, tiré de gauche à droite, l'un après l'autre
        js += [f'  ["#r0", "#r1", "#r2"].forEach((s, i) => tl.fromTo(s, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.16, ease: "power1.in" }}, {a["swap"]} + 0.14 * i));',
               f'  tl.to("#bulle-q p", {{ color: "rgba(38,32,25,.42)", duration: 0.4, ease: "power1.out" }}, {a["swap"]});',
               f'  sort(["#acc-t", "#bulle-q", "#acc-s"], {a["sortie"]});']
    else:
        js += ['  const ANG = [-45, -30, -15, 0, 15, 30, 45];',
               '  ANG.forEach((g, k) => tl.fromTo(`#cap${k}`, { rotation: g * 0.9 }, { rotation: g, duration: '
               f'{a["sortie"]}, ease: "sine.out" }}, 0));',
               f'  sort(["#acc-t", "#acc-s"], {a["sortie"]});',
               f'  tl.to("#eventail", {{ y: -60, opacity: 0, duration: 0.4, ease: P3i }}, {a["sortie"] + 0.05});']
    return "\n".join(js)


def iphone(F, piste):
    t = F["sms"]
    nom_page = F.get("titre_page", F["nom"])
    css = (IA.CSS.replace("__HAUT__", str(TEL_HAUT)).replace("__K__", str(K)).replace("__GAUCHE__", str(TEL_GAUCHE))
           .replace("__KFR__", f"{K:g}".replace(".", ",")))
    vieux = "Bonjour Claire, merci pour votre visite. Votre avis compte beaucoup pour l'Institut Camélia : "
    html = (IA.HTML.replace("__DEBUT__", f"{t['tel'] - 0.1:g}").replace("__DUREE__", f"{round(t['sortie'] + 0.6 - t['tel'] + 0.1, 2):g}")
            .replace("__PISTE__", str(piste)))
    assert html.count(vieux) == 1 and html.count("Institut Camélia") == 2 and html.count("12:42") == 2
    html = (html.replace(vieux, SMS.format(nom=F["nom"])).replace('<p id="w-titre">Institut Camélia</p>', f'<p id="w-titre">{nom_page}</p>')
            .replace("12:42", F["heure"]))
    assert "Camélia" not in html
    tel = {k: t[k] for k in ("tel", "bulle", "toucher", "etoiles", "sortie")}
    js = (IA.JS.replace("__TEL__", str(tel).replace("'", "")).replace("__K__", str(K)).replace("__HORS__", "1450")
          .replace("__OMBRE__", f"{2 * K:g}").replace("__MENTION__", IA.MENTION))
    return css, html, js


def page(film):
    F = FILMS[film]
    g, s, fin = F["geste"], F["sms"], F["fin"]
    css_tel, html_tel, js_tel = iphone(F, 9)
    css = CSS_COMMUN + {"addition": CSS_ADDITION, "question": CSS_QUESTION, "nuancier": CSS_NUANCIER}[film] + css_tel
    L = F["legendes"]
    nuit_html = ""
    if "nuit" in F:
        n = F["nuit"]
        nuit_html = f"""  <!-- la nuit : l'addition est réglée à 21:40, le SMS ne part pas avant 10:00 le lendemain (lib/avis.ts : 9 h - 20 h, report à 10 h) -->
  <section id="s-nuit" class="scene clip" data-start="{n['legende'] - 0.05:g}" data-duration="{round(n['sortie'] + 0.55 - n['legende'] + 0.05, 2):g}" data-track-index="2">
    {situ("situ-nuit", *L["nuit"])}
    <div id="horloge" class="serif"><div class="col" id="c0"><div class="bande"></div></div><div class="col" id="c1"><div class="bande"></div></div><span id="dp">:</span><div class="col" id="c2"><div class="bande"></div></div><div class="col" id="c3"><div class="bande"></div></div></div>
    <p id="lendemain">mer. 02/12</p>
  </section>
"""
    duree = F["duree"]
    acc = F["accroche"]
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Vokio Réputation · {F['titre']}</title>
<!-- Pub courte Vokio Réputation (02/12/2026), fabriquée par outils/courtes.py : NE PAS éditer à la main, changer FILMS
     dans le script et relancer. Cible nommée dès la 1re image ; corps = vraie saisie de app.vokio.fr, SMS dans le vrai
     iPhone du film n° 3, page d'avis aux 5 étoiles ; tout ce qui compte tient dans x 100-940, y 270-1248 (zones de
     sécurité Reels et TikTok). Trois éléments à l'écran au plus. Établissement fictif. -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{css}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{duree}" data-width="1080" data-height="1920">

  <!-- la mention du bas, de l'image 0 à la fin (une seule : la carte de fin n'a plus la sienne). Première dans le
       document : les objets qui passent (l'addition qui sort, l'iPhone) passent devant elle -->
  <section id="s-mention" class="scene clip" data-start="0" data-duration="{duree}" data-track-index="8">
    <p id="mention">Établissement fictif · captures réelles de app.vokio.fr</p>
  </section>

  <!-- 0 · l'accroche -->
  <section id="s-acc" class="scene clip" data-start="0" data-duration="{acc['sortie'] + 0.65:g}" data-track-index="0">
    {accroche_html(film, F)}
  </section>

  <!-- 1 · le geste à l'encaissement : la vraie app -->
  <section id="s-geste" class="scene clip" data-start="{g['legende'] - 0.05:g}" data-duration="{round(g['sortie'] + 0.5 - g['legende'] + 0.05, 2):g}" data-track-index="1">
    {situ("situ-geste", *L["geste"])}
    <div class="carte" id="form"><img id="planche" src="assets/captures/{F.get('planche', 'saisie-planche.png')}" alt=""></div>
  </section>

{nuit_html}  <!-- 2 · le SMS, le toucher, les étoiles : légendes au-dessus de l'iPhone -->
  <section id="s-sms" class="scene clip" data-start="{s['legende'] - 0.05:g}" data-duration="{round(s['sortie'] + 0.5 - s['legende'] + 0.05, 2):g}" data-track-index="3">
    {situ("situ-sms", *L["sms"])}
    {situ("situ-etoiles", *L["etoiles"])}
  </section>

  <section id="s-halo" class="scene clip" data-start="{fin['halo'] - 0.05:g}" data-duration="{round(duree - fin['halo'] + 0.05, 2):g}" data-track-index="5">
    <div id="halo"></div>
  </section>
  <section id="s-fin" class="scene clip" data-start="{fin['halo'] - 0.05:g}" data-duration="{round(duree - fin['halo'] + 0.05, 2):g}" data-track-index="6">
    <div id="fin">
      <p id="mot" class="serif"><span class="seg" id="mot-a">Vok</span><span class="seg i" id="mot-i">ı<span id="mot-pt"></span></span><span class="seg" id="mot-o">o</span></p>
      <p id="sous" class="serif"><span class="m" data-layout-allow-overflow><span class="w r">Réputation</span></span></p>
      <p id="phrase" class="serif">{mots(F['phrase'], 'p')}</p>
      <p class="cta-l"><span id="cta">Dès 19,99 € par mois · 14 jours d'essai</span></p>
      <p id="site">vokio.fr/avis</p>
    </div>
  </section>

{html_tel}</div>
<script>
(function(){{
  const tl = gsap.timeline({{ paused: true }});
  const P3o = "power3.out", P3i = "power3.in";
  const entre = (id, t) => {{
    tl.fromTo(`#${{id}} .s1`, {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.6, ease: P3o, stagger: 0.06 }}, t);
    tl.fromTo(`#${{id}} .s2`, {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.65, ease: P3o, stagger: 0.06 }}, t + 0.28);
  }};
  const sort = (sel, t) => tl.to(sel, {{ y: -50, opacity: 0, duration: 0.35, ease: P3i, stagger: 0.04 }}, t);
  ["situ-geste", "situ-sms", "situ-etoiles"{', "situ-nuit"' if 'nuit' in F else ''}].forEach(id => tl.set(`#${{id}} .w`, {{ yPercent: 160 }}, 0));

{accroche_js(film, F)}

  // 1 · le geste : numéro à la double croche, prénom, bouton
  const H = {H_ETAT};
  const ETATS = [];
  for (let n = 0; n <= 20; n++) ETATS.push(`saisie-${{String(n).padStart(2, "0")}}`);
  ETATS.push("saisie-pleine", "saisie-presse", "saisie-note");
  const montre = (e, t) => tl.set("#planche", {{ y: -H * ETATS.indexOf(e) }}, t);
  tl.set("#planche", {{ y: 0 }}, 0);
  entre("situ-geste", {g['legende']});
  tl.fromTo("#form", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: P3o }}, {g['carte']});
  for (let n = 1; n <= 14; n++) montre(`saisie-${{String(n).padStart(2, "0")}}`, {g['numero']} + {g['pas']} * (n - 1));
  for (let n = 15; n <= 20; n++) montre(`saisie-${{String(n).padStart(2, "0")}}`, {g['prenom']} + {g['pas_prenom']} * (n - 15));
  montre("saisie-pleine", {g['pleine']});
  montre("saisie-presse", {g['presse']});
{f'''  montre("saisie-pleine", {g['presse'] + 0.15});''' if not g['note'] else f'''  montre("saisie-note", {g['note']});
  tl.to("#form", {{ height: 861, duration: 0.3, ease: P3o }}, {g['note']});'''}
  sort(["#situ-geste", "#form"], {g['sortie']});
{nuit_js(F)}
  // 2 · le SMS puis le toucher : deux légendes au même endroit
  entre("situ-sms", {s['legende']});
  sort("#situ-sms", {s['legende2'] - 0.3});
  entre("situ-etoiles", {s['legende2']});
  sort("#situ-etoiles", {s['sortie']});

  // 3 · la fin
  tl.fromTo("#halo", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 1.3, ease: "sine.out" }}, {fin['halo']});
  tl.fromTo("#mot-a", {{ clipPath: "inset(-30% 114% -30% -14%)" }}, {{ clipPath: "inset(-30% -14% -30% -14%)", duration: 0.7, ease: P3o }}, {fin['mot']});
  tl.fromTo(["#mot-i", "#mot-o"], {{ clipPath: "inset(-30% 114% -30% -14%)" }}, {{ clipPath: "inset(-30% -14% -30% -14%)", duration: 0.42, ease: P3o, stagger: 0.11 }}, {fin['mot'] + 0.42});
  tl.fromTo("#mot-pt", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: P3o }}, {fin['mot'] + 0.9});
  tl.fromTo("#sous .r", {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.7, ease: P3o }}, {fin['sous']});
  tl.fromTo("#phrase .p", {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.65, ease: P3o, stagger: 0.06 }}, {fin['phrase']});
  tl.fromTo("#cta", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: P3o }}, {fin['cta']});
  tl.fromTo("#site", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "power2.out" }}, {fin['site']});
  tl.to({{}}, {{ duration: 0.01 }}, {duree - 0.01:g});
{js_tel}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["main"] = tl;
}})();
</script>
</body>
</html>
"""
    return html


def nuit_js(F):
    if "nuit" not in F:
        return ""
    n = F["nuit"]
    return f"""
  // 1 bis · la nuit : 21:40 roule jusqu'à 10:00 (chaque colonne vers l'avant), « mer. 02/12 » s'affiche
  const cols = ["#c0", "#c1", "#c2", "#c3"].map(s => document.querySelector(s + " .bande"));
  cols.forEach(b => {{ for (let r = 0; r < 2; r++) for (let d = 0; d < 10; d++) b.insertAdjacentHTML("beforeend", `<span>${{d}}</span>`); }});
  [2, 1, 4, 0].forEach((d, i) => tl.set(cols[i], {{ y: -300 * d }}, 0));
  entre("situ-nuit", {n['legende']});
  tl.fromTo("#horloge", {{ yPercent: 30, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: 0.7, ease: "power4.out" }}, {n['horloge']});
  // 21 → 10 : dizaines 2 → 1 (via 10 + 1), unités 1 → 0 (via 10) ; 40 → 00 : 4 → 10, 0 reste
  [[0, 11], [1, 10], [2, 10]].forEach(([i, d], k) => tl.to(cols[i], {{ y: -300 * d, duration: 0.75, ease: "power3.inOut" }}, {n['roule']} + 0.08 * k));
  tl.fromTo("#lendemain", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: P3o }}, {n['roule'] + 0.45});
  sort(["#situ-nuit", "#horloge", "#lendemain"], {n['sortie']});
"""


def assets(film):
    src, dst = ICI / "ticket" / "assets", ICI / film / "assets"
    for sous in ("fonts", "captures", "textures"):
        (dst / sous).mkdir(parents=True, exist_ok=True)
    for f in (src / "fonts").iterdir():
        shutil.copy2(f, dst / "fonts" / f.name)
    shutil.copy2(src / "captures" / "saisie-planche.png", dst / "captures" / "saisie-planche.png")
    planche = FILMS[film].get("planche")
    if planche:                     # planche propre au film (outils/note_demain.py), dans assets/captures (versionné)
        shutil.copy2(ICI / "assets" / "captures" / planche, dst / "captures" / planche)
    for t in ("papier.png", "encre.png"):
        shutil.copy2(src / "textures" / t, dst / "textures" / t)


def ecrire(film):
    F = FILMS[film]
    d = ICI / film
    d.mkdir(exist_ok=True)
    assets(film)
    (d / "index.html").write_text(page(film))
    (d / "minutage.json").write_text(json.dumps(F, ensure_ascii=False, indent=1))
    print(film, "→", d / "index.html", F["duree"], "s")


if __name__ == "__main__":
    for film in (sys.argv[1:] or FILMS):
        ecrire(film)
