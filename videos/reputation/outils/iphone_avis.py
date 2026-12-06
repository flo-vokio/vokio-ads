#!/usr/bin/env python3
"""Pose dans les films n° 1 (contents) et n° 2 (planity) la séquence iPhone du film n° 3 « Le ticket » (30/11/2026,
demande de Florian) : le SMS reçu dans un VRAI iPhone (Messages d'iOS, mêmes réglages que ticket/index.html), le toucher
sur le lien, puis la page d'avis Google ouverte dans Safari, où les 5 étoiles se remplissent.

    python3 /opt/vokio-ads/videos/reputation/outils/iphone_avis.py            # vérifie (ne touche à rien)
    python3 /opt/vokio-ads/videos/reputation/outils/iphone_avis.py --go       # écrit les index.html (9:16 n° 1 et 2, 16:9 n° 1)

Remplace UNIQUEMENT l'ancienne bulle sans téléphone (#exp, #bulle) et les grandes étoiles (#etoiles) : légendes, plans,
durée et musique inchangés. Les instants (bulle = notification, toucher, étoiles = son de montée) sont ceux de
outils/bruitages.py : les changer ensemble. Idempotent : relancé sur un fichier déjà posé, il ne fait rien.
"""
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent

# Instants par film. tel = entrée du téléphone, bulle = arrivée du SMS (son de notification), toucher = doigt sur le lien,
# etoiles = 1re étoile (puis + 0,17 s chacune, son de montée), sortie = le téléphone redescend.
# 02/12/2026 (audit, zones de sécurité Reels + TikTok) : les deux 9:16 ont été recalés À LA MAIN dans leur index.html
# comme les films 4 à 6 (K 1,9, iPhone x 128-936, haut 592 / 530, mention du bas effacée pendant le téléphone) ; les
# valeurs ci-dessous décrivent cet état (synchro_iphone.py les lit). Relancé sur les fichiers d'avant le 30/11, l'outil
# donnerait donc le nouveau placement, pas celui du 30/11.
FILMS = {
    "contents": dict(debut=11.75, fin=22.1, piste=10, haut=592, tel=12.0, bulle=13.08, toucher=18.5, etoiles=19.45,
                     sortie=21.6, k=1.9, gauche=128, mention=True),
    "planity": dict(debut=13.4, fin=21.8, piste=9, haut=530, tel=13.5, bulle=14.38, toucher=18.65, etoiles=19.5,
                    sortie=21.3, k=1.9, gauche=128, mention=True),
    # 16:9 du film n° 1 (01/12/2026) : mêmes instants que contents ; iPhone dans la colonne droite (cartes à x 960-1800),
    # haut aligné sur l'horloge et les cartes (195). K réduit pour que « Publier » tienne dans les 1 080 px (voir NOTES).
    "contents-16x9": dict(debut=11.75, fin=22.1, piste=10, haut=195, tel=12.0, bulle=13.08, toucher=18.5, etoiles=19.45,
                          sortie=21.6, k=1.75, gauche=1010, hors=1050, cadre=(1920, 1080), son="contents",
                          mention=True),
}
# valeurs par défaut (9:16) : K = 2,3 px/pt, iPhone à 51 px du bord gauche, sorti du cadre par y + 1 450 px
DEFAUT = dict(k=2.3, gauche=51, hors=1450, cadre=(1080, 1920), mention=False)

ETOILE = "M50 4l13.5 28.4 31.1 3.9-22.9 21.4 5.9 30.8L50 73.4 22.4 88.5l5.9-30.8L5.4 36.3l31.1-3.9z"

CSS = r"""/* ── le téléphone : le VRAI iPhone du film n° 3 « Le ticket » (règle Florian 25/11 : jamais de silhouette), mêmes
   réglages : proportions d'un iPhone 15/16 Pro en points iOS (écran 393 × 852 pt, verre noir 10 pt, cadre titane 6 pt,
   coins d'écran 55 pt, Dynamic Island 126 × 37 pt à 11 pt du haut) × K = __KFR__ px/pt. Messages d'iOS en clair, texte
   « plus grand » (19 pt) ; le bas de l'iPhone sort du cadre. Posé le 30/11 par outils/iphone_avis.py. ── */
@font-face{font-family:"Inter";font-weight:100 900;font-style:normal;font-display:block;src:url("assets/fonts/Inter-Variable-latin.woff2") format("woff2");}
#s-tel{z-index:2}
#tel{--k:__K__;position:absolute;left:__GAUCHE__px;top:__HAUT__px;width:calc(425 * var(--k) * 1px);height:calc(884 * var(--k) * 1px);
     border-radius:calc(71 * var(--k) * 1px);
     background:linear-gradient(90deg,#77736D 0%,#C9C5BE 1.2%,#9C9891 3%,#8E8A84 50%,#9C9891 97%,#C9C5BE 98.8%,#77736D 100%);
     box-shadow:0 40px 80px rgba(38,32,25,.22),0 8px 20px rgba(38,32,25,.14);font-family:"Inter",system-ui,sans-serif}
#tel::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;
     background:linear-gradient(180deg,rgba(255,255,255,.22) 0%,rgba(255,255,255,0) 6%,rgba(255,255,255,0) 94%,rgba(0,0,0,.12) 100%)}
.bouton{position:absolute;width:calc(3 * var(--k) * 1px);border-radius:3px;background:linear-gradient(90deg,#6E6A64,#B3AFA8)}
#verre{position:absolute;inset:calc(6 * var(--k) * 1px);border-radius:calc(65 * var(--k) * 1px);background:#0A0A0B}
#ecran{position:absolute;inset:calc(16 * var(--k) * 1px);border-radius:calc(55 * var(--k) * 1px);background:#FFFFFF;overflow:hidden;color:#000}
#ecran > *, #msg > *, #web > *{position:absolute}
#msg, #web{inset:0}
#ile{left:calc(133.5 * var(--k) * 1px);top:calc(11 * var(--k) * 1px);width:calc(126 * var(--k) * 1px);height:calc(37 * var(--k) * 1px);
     border-radius:calc(18.5 * var(--k) * 1px);background:#000;z-index:3}
#entete{left:0;right:0;top:0;height:calc(134 * var(--k) * 1px);background:rgba(246,246,246,.96);border-bottom:1px solid rgba(60,60,67,.18)}
#heure{left:calc(30 * var(--k) * 1px);width:calc(72 * var(--k) * 1px);top:calc(17 * var(--k) * 1px);text-align:center;
       font-size:calc(17 * var(--k) * 1px);font-weight:600;letter-spacing:-.01em;line-height:1.3}
/* retour vers l'app d'origine : iOS remplace l'heure par « ◀ Messages » quand un lien ouvre Safari */
#fil{left:calc(24 * var(--k) * 1px);top:calc(19.5 * var(--k) * 1px);display:flex;align-items:center;gap:calc(2.5 * var(--k) * 1px);
     font-size:calc(13.5 * var(--k) * 1px);font-weight:600;letter-spacing:-.01em;line-height:1.3;opacity:0}
#fil svg{height:calc(9.5 * var(--k) * 1px);width:auto;display:block}
#etat{right:calc(26 * var(--k) * 1px);top:calc(21 * var(--k) * 1px);height:calc(13 * var(--k) * 1px);display:flex;align-items:center;gap:calc(5 * var(--k) * 1px)}
#etat svg{height:100%;width:auto;display:block}
#retour{left:calc(9 * var(--k) * 1px);top:calc(66 * var(--k) * 1px);height:calc(22 * var(--k) * 1px);width:auto}
#pastille{left:calc(174.5 * var(--k) * 1px);top:calc(58 * var(--k) * 1px);width:calc(44 * var(--k) * 1px);height:calc(44 * var(--k) * 1px);border-radius:50%;
          background:linear-gradient(180deg,#A6ABB7,#868A96);overflow:hidden}
#pastille svg{width:100%;height:100%;display:block}
#nom{left:0;right:0;top:calc(106 * var(--k) * 1px);text-align:center;font-size:calc(13 * var(--k) * 1px);line-height:1.2;color:#000}
#nom span{color:#A1A1A6;font-size:.9em;margin-left:.2em}
#horo{left:0;right:0;top:calc(146 * var(--k) * 1px);text-align:center;font-size:calc(12.5 * var(--k) * 1px);line-height:1.3;color:#8A8A8E}
#horo b{font-weight:600}
#bulle{left:calc(18 * var(--k) * 1px);top:calc(186 * var(--k) * 1px);max-width:calc(285 * var(--k) * 1px);
       padding:calc(8 * var(--k) * 1px) calc(13 * var(--k) * 1px) calc(9 * var(--k) * 1px);background:#E9E9EB;
       border-radius:calc(19 * var(--k) * 1px);font-size:calc(19 * var(--k) * 1px);line-height:1.27;letter-spacing:-.012em;color:#000}
#bulle::before{content:"";position:absolute;left:calc(-7 * var(--k) * 1px);bottom:0;width:calc(20 * var(--k) * 1px);height:calc(20 * var(--k) * 1px);
       background:#E9E9EB;border-bottom-right-radius:calc(16 * var(--k) * 1px)}
#bulle::after{content:"";position:absolute;left:calc(-10 * var(--k) * 1px);bottom:0;width:calc(10 * var(--k) * 1px);height:calc(20 * var(--k) * 1px);
       background:#FFFFFF;border-bottom-right-radius:calc(10 * var(--k) * 1px)}
#lien{position:relative;color:#0A6CDC;text-decoration:underline;text-decoration-thickness:calc(1 * var(--k) * 1px);text-underline-offset:.12em;
      border-radius:calc(5 * var(--k) * 1px);box-shadow:0 0 0 calc(2 * var(--k) * 1px) rgba(0,0,0,0);background-color:rgba(0,0,0,0)}
/* le toucher : le disque gris d'iOS (« afficher les touchers »), centré sur le point touché */
.doigt{position:absolute;width:calc(42 * var(--k) * 1px);height:calc(42 * var(--k) * 1px);margin:calc(-21 * var(--k) * 1px) 0 0 calc(-21 * var(--k) * 1px);
       border-radius:50%;background:rgba(60,60,67,.30);box-shadow:0 0 0 calc(1.5 * var(--k) * 1px) rgba(255,255,255,.55) inset;opacity:0;z-index:4}
#doigt-lien{left:58%;top:55%}

/* ── la page d'avis Google ouverte dans Safari (« Noter et donner votre avis »), reconstruite sans logo : nom de
   l'établissement, compte de la cliente, 5 étoiles, champ de texte, bouton Publier (grisé tant qu'il n'y a pas de note).
   La barre d'adresse de Safari est en bas de l'écran, hors du cadre. ── */
#web{background:#FFFFFF;opacity:0;border-radius:calc(55 * var(--k) * 1px);overflow:hidden;box-shadow:0 0 calc(30 * var(--k) * 1px) rgba(0,0,0,.18)}
#w-fermer{left:calc(18 * var(--k) * 1px);top:calc(70 * var(--k) * 1px);width:calc(22 * var(--k) * 1px);height:calc(22 * var(--k) * 1px)}
#w-titre{left:calc(58 * var(--k) * 1px);right:calc(18 * var(--k) * 1px);top:calc(66 * var(--k) * 1px);font-size:calc(22 * var(--k) * 1px);
         line-height:1.3;font-weight:500;letter-spacing:-.01em;color:#1F1F1F}
#w-qui{left:calc(20 * var(--k) * 1px);right:calc(20 * var(--k) * 1px);top:calc(128 * var(--k) * 1px);height:calc(42 * var(--k) * 1px)}
#w-avatar{position:absolute;left:0;top:0;width:calc(42 * var(--k) * 1px);height:calc(42 * var(--k) * 1px);border-radius:50%;background:#8E5BC8;
          color:#fff;font-size:calc(20 * var(--k) * 1px);font-weight:500;display:flex;align-items:center;justify-content:center}
#w-nom{position:absolute;left:calc(54 * var(--k) * 1px);top:calc(1 * var(--k) * 1px);font-size:calc(16.5 * var(--k) * 1px);font-weight:500;color:#1F1F1F;line-height:1.25}
#w-public{position:absolute;left:calc(54 * var(--k) * 1px);top:calc(23 * var(--k) * 1px);font-size:calc(13.5 * var(--k) * 1px);color:#5E5E5E;line-height:1.25;
          display:flex;align-items:center;gap:calc(4 * var(--k) * 1px)}
#w-public svg{width:calc(14 * var(--k) * 1px);height:calc(14 * var(--k) * 1px);display:block}
#w-etoiles{left:calc(36.5 * var(--k) * 1px);top:calc(202 * var(--k) * 1px);width:calc(320 * var(--k) * 1px);height:calc(48 * var(--k) * 1px)}
#w-etoiles svg{position:absolute;top:0;width:calc(48 * var(--k) * 1px);height:calc(48 * var(--k) * 1px);overflow:visible}
#w-etoiles .vide{fill:none;stroke:#5E5E5E;stroke-width:3.2;stroke-linejoin:round}
#w-etoiles .pleine{fill:#F6B400;stroke:#F6B400;stroke-width:3.2;stroke-linejoin:round}
#doigt-etoiles{left:calc(24 * var(--k) * 1px);top:calc(26 * var(--k) * 1px)}
#w-champ{left:calc(20 * var(--k) * 1px);right:calc(20 * var(--k) * 1px);top:calc(282 * var(--k) * 1px);height:calc(132 * var(--k) * 1px);
         border:calc(1 * var(--k) * 1px) solid #8E8E8E;border-radius:calc(8 * var(--k) * 1px);padding:calc(14 * var(--k) * 1px) calc(16 * var(--k) * 1px);
         font-size:calc(16 * var(--k) * 1px);line-height:1.4;color:#6B6B6B}
#w-publier{right:calc(20 * var(--k) * 1px);top:calc(440 * var(--k) * 1px);padding:calc(10 * var(--k) * 1px) calc(24 * var(--k) * 1px);
           border-radius:999px;font-size:calc(15 * var(--k) * 1px);font-weight:500;line-height:1.3;background:#E3E3E3;color:#9A9A9A}
"""

ETAT = """<div id="etat">
          <svg viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx=".8"/><rect x="5" y="5.5" width="3" height="6.5" rx=".8"/><rect x="10" y="3" width="3" height="9" rx=".8"/><rect x="15" y="0" width="3" height="12" rx=".8"/></svg>
          <svg viewBox="0 0 16 12"><!-- Wi-Fi d'iOS : éventail de 3 niveaux (secteur plein + 2 arcs) sur un même centre, coins adoucis -->
            <path stroke="#000" stroke-width=".6" stroke-linejoin="round" d="M8 11.5L6.02 9.52A2.8 2.8 0 0 1 9.98 9.52ZM3.19 6.69A6.8 6.8 0 0 1 12.81 6.69L11.11 8.39A4.4 4.4 0 0 0 4.89 8.39ZM0.29 3.79A10.9 10.9 0 0 1 15.71 3.79L13.94 5.56A8.4 8.4 0 0 0 2.06 5.56Z"/></svg>
          <svg viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.6" fill="none" stroke="#000" stroke-opacity=".36"/><rect x="2" y="2" width="16" height="9" rx="2.2"/><path d="M25 4.3v4.4c.9-.3 1.5-1.2 1.5-2.2S25.9 4.6 25 4.3z" fill-opacity=".4"/></svg>
        </div>"""

ETOILES = "".join(
    f'<svg viewBox="0 0 100 100" style="left:calc({k * 68} * var(--k) * 1px)"><path class="vide" d="{ETOILE}"/>'
    f'<path class="pleine" id="we{k}" d="{ETOILE}"/></svg>' for k in range(5))

HTML = f"""  <!-- le SMS dans un vrai iPhone, le toucher sur le lien, la page d'avis (30/11, outils/iphone_avis.py) -->
  <section id="s-tel" class="scene clip" data-start="__DEBUT__" data-duration="__DUREE__" data-track-index="__PISTE__">
    <div id="tel">
      <i class="bouton" style="left:-6px;top:calc(124 * var(--k) * 1px);height:calc(32 * var(--k) * 1px)"></i>
      <i class="bouton" style="left:-6px;top:calc(178 * var(--k) * 1px);height:calc(62 * var(--k) * 1px)"></i>
      <i class="bouton" style="left:-6px;top:calc(252 * var(--k) * 1px);height:calc(62 * var(--k) * 1px)"></i>
      <i class="bouton" style="right:-6px;top:calc(208 * var(--k) * 1px);height:calc(98 * var(--k) * 1px)"></i>
      <div id="verre"></div>
      <div id="ecran">
        <div id="msg">
          <div id="entete"></div>
          <svg id="retour" viewBox="0 0 12 22"><path d="M10.5 1.5 1.5 11l9 9.5" fill="none" stroke="#0A7AFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <div id="pastille"><!-- expéditeur alphanumérique (pas un contact) : iOS montre la silhouette grise, pas d'initiale -->
            <svg viewBox="0 0 100 100"><circle cx="50" cy="37.5" r="17.5" fill="#fff"/><path fill="#fff" d="M14 84.5A50 50 0 0 0 86 84.5C84 70.5 69 61 50 61S16 70.5 14 84.5Z"/></svg></div>
          <p id="nom">Vokio<span>›</span></p>
          <p id="horo">SMS<br><b>Aujourd’hui</b> 12:42</p>
          <p id="bulle">Bonjour Claire, merci pour votre visite. Votre avis compte beaucoup pour l'Institut Camélia : <span id="lien">https://vokio.fr/a/k7Qm2Xe<i class="doigt" id="doigt-lien"></i></span></p>
        </div>
        <div id="web">
          <svg id="w-fermer" viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19" stroke="#444746" stroke-width="2.2" stroke-linecap="round"/></svg>
          <p id="w-titre">Institut Camélia</p>
          <div id="w-qui"><span id="w-avatar">C</span><p id="w-nom">Claire Morel</p>
            <p id="w-public">Publication publique <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="#5E5E5E" stroke-width="1.8"/><path d="M12 10.5v6" stroke="#5E5E5E" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="7.3" r="1.25" fill="#5E5E5E"/></svg></p></div>
          <div id="w-etoiles">{ETOILES}<i class="doigt" id="doigt-etoiles"></i></div>
          <p id="w-champ">Partagez des détails sur votre expérience dans cet établissement</p>
          <p id="w-publier">Publier</p>
        </div>
        <div id="ile"></div>
        <p id="heure">12:42</p>
        <p id="fil"><svg viewBox="0 0 8 12"><path d="M7 .8L1.2 6 7 11.2Z" fill="#000"/></svg>Messages</p>
        {ETAT}
      </div>
    </div>
  </section>

"""

JS = """
  // ── le téléphone (30/11, outils/iphone_avis.py) : entre, reçoit le SMS, le lien est touché, Safari ouvre la page d'avis,
  //    le doigt passe sur les 5 étoiles (une toutes les 0,17 s, sur le son de montée), Publier s'active, il redescend ──
  const TEL = __TEL__;
  tl.fromTo("#tel", { y: __HORS__ }, { y: 0, duration: 0.75, ease: "power3.out" }, TEL.tel);
  tl.fromTo("#horo", { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power1.out" }, TEL.bulle);
  tl.fromTo("#bulle", { opacity: 0, scale: 0.86 }, { opacity: 1, scale: 1, duration: 0.38, ease: "back.out(1.4)", transformOrigin: "0% 100%" }, TEL.bulle);
  // le toucher sur le lien : le disque apparaît, iOS surligne le lien en gris, puis Safari s'ouvre
  const tt = TEL.toucher;
  tl.fromTo("#doigt-lien", { opacity: 0, scale: 0.55 }, { opacity: 1, scale: 1, duration: 0.12, ease: "power2.out" }, tt - 0.03);
  tl.fromTo("#lien", { backgroundColor: "rgba(0,0,0,0)", boxShadow: "0 0 0 __OMBRE__px rgba(0,0,0,0)" },
            { backgroundColor: "rgba(0,0,0,0.13)", boxShadow: "0 0 0 __OMBRE__px rgba(0,0,0,0.13)", duration: 0.08, ease: "none" }, tt);
  tl.to("#doigt-lien", { opacity: 0, scale: 1.15, duration: 0.22, ease: "power1.in" }, tt + 0.2);
  // Safari s'ouvre comme une app iOS : sa fenêtre, opaque, grandit depuis le centre PAR-DESSUS Messages (jamais de fondu
  // enchaîné entre les deux textes), Messages s'efface derrière ; l'heure laisse la place à « ◀ Messages »
  const to = tt + 0.3;
  tl.set("#web", { opacity: 1 }, to);
  tl.fromTo("#web", { scale: 0.86 }, { scale: 1, duration: 0.42, ease: "power3.out", transformOrigin: "50% 45%" }, to);
  tl.to("#msg", { opacity: 0, duration: 0.2, ease: "power1.in" }, to + 0.12);
  tl.to("#heure", { opacity: 0, duration: 0.12, ease: "power1.out" }, to);
  tl.fromTo("#fil", { opacity: 0 }, { opacity: 1, duration: 0.2, ease: "power1.out" }, to + 0.15);
  // les étoiles : le doigt se pose sur la 1re, glisse de l'une à l'autre ; chaque étoile se remplit à son passage
  const te = TEL.etoiles, PAS_ETOILE = 68 * __K__;
  tl.set("#doigt-etoiles", { x: 0 }, 0);
  tl.set(".pleine", { scale: 0, opacity: 0, transformOrigin: "50% 55%" }, 0);
  tl.fromTo("#doigt-etoiles", { opacity: 0, scale: 0.55 }, { opacity: 1, scale: 1, duration: 0.1, ease: "power2.out" }, te - 0.02);  // posé au départ du son de montée (02/12 : -0,02 et non -0,05 : à K 1,9 le doigt couvre la 1re étoile et se voyait 41 ms avant le son, plus d'une image)
  for (let k = 0; k < 5; k++) {
    if (k) tl.to("#doigt-etoiles", { x: PAS_ETOILE * k, duration: 0.12, ease: "power1.inOut" }, te + 0.17 * k - 0.1);
    tl.fromTo(`#we${k}`, { scale: 0.55, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2.2)", immediateRender: false }, te + 0.17 * k);
  }
  tl.to("#doigt-etoiles", { opacity: 0, scale: 1.15, duration: 0.22, ease: "power1.in" }, te + 0.17 * 4 + 0.18);
  tl.fromTo("#w-publier", { backgroundColor: "#E3E3E3", color: "#9A9A9A" }, { backgroundColor: "#0B57D0", color: "#FFFFFF", duration: 0.25, ease: "power1.out" }, te + 0.17 * 4 + 0.1);
  tl.to("#tel", { y: __HORS__, duration: 0.45, ease: "power2.in" }, TEL.sortie);
__MENTION__"""

# Mention du bas effacée pendant le téléphone (16:9, 9:16 des films 1-2, films 4-6 via outils/courtes.py depuis le 06/12) :
# 16:9 : l'iPhone (colonne droite) ne couvre que la moitié droite de la mention du bas, qui se lirait tronquée
# (« Établissement fictif · captures ») ; elle s'efface pendant que le téléphone est à l'écran (en 9:16, il la couvre en entier)
MENTION = """  tl.to("#mention", { opacity: 0, duration: 0.3, ease: "power1.out" }, TEL.tel);
  tl.to("#mention", { opacity: 1, duration: 0.3, ease: "power1.in" }, TEL.sortie + 0.45);
"""

MARQUE = 'id="s-tel"'


def poser(film, go):
    f = ICI / film / "index.html"
    src = f.read_text()
    if MARQUE in src:
        print(film, ": déjà posé, rien à faire")
        return
    p = {**DEFAUT, **FILMS[film]}
    out = src

    def remplace(a, b, n=1):
        nonlocal out
        assert out.count(a) == n, (film, a[:80], out.count(a))
        out = out.replace(a, b)

    # CSS : l'ancienne bulle et les grandes étoiles s'en vont, le téléphone arrive
    debut = out.index("#exp{")
    vieille_note = "/* le SMS : une bulle reçue, sans téléphone autour (aucun chrome factice) */\n"
    if out.rfind(vieille_note, 0, debut) == debut - len(vieille_note):
        debut -= len(vieille_note)
    fin = out.index("#etoiles .plein{fill:#EFA424}") + len("#etoiles .plein{fill:#EFA424}")
    vieux = out[debut:fin]
    assert "#bulle" in vieux and "#etoiles" in vieux and len(vieux) < 1400, vieux
    out = out[:debut] + (CSS.replace("__HAUT__", str(p["haut"])).replace("__K__", str(p["k"]))
                           .replace("__GAUCHE__", str(p["gauche"])).replace("__KFR__", f"{p['k']:g}".replace(".", ","))) + out[fin:]
    # HTML : #exp/#bulle et #etoiles retirés de leurs plans (légendes gardées), le téléphone dans son propre plan
    i = out.index('    <p id="exp">Vokio</p>')
    j = out.index("</p>", out.index('<p id="bulle">')) + len("</p>\n")
    out = out[:i] + out[j:]
    remplace('    <div id="etoiles"></div>\n', "")
    sec = (HTML.replace("__DEBUT__", f"{p['debut']}").replace("__DUREE__", f"{round(p['fin'] - p['debut'], 2)}")
           .replace("__PISTE__", str(p["piste"])))
    remplace('  <section id="s-mention"', sec + '  <section id="s-mention"')
    # JS : l'ancien remplissage des grandes étoiles et de la bulle
    i = out.index("  const et = document.getElementById(\"etoiles\");")
    j = out.index("\n", out.index("`<svg viewBox=\"0 0 100 100\"><path class=\"fond\"", i)) + 1
    out = out[:i] + out[j:]
    for l in [l for l in out.split("\n") if l.lstrip().startswith(('tl.fromTo("#exp"', 'tl.fromTo("#bulle"', 'tl.to("#lien"',
                                                                    'tl.fromTo("#etoiles svg"'))]:
        remplace(l + "\n", "")
    remplace(', "#exp", "#bulle"]', ']')
    for l in [l for l in out.split("\n") if 'tl.set(".plein"' in l or "tl.to(`#e${k}`" in l]:
        remplace(l + "\n", "")
    remplace('["#situ-etoiles", "#etoiles"]', '["#situ-etoiles"]')
    tel = {k: p[k] for k in ("tel", "bulle", "toucher", "etoiles", "sortie")}
    js = (JS.replace("__TEL__", str(tel).replace("'", "")).replace("__K__", str(p["k"])).replace("__HORS__", str(p["hors"]))
          .replace("__OMBRE__", f"{2 * p['k']:g}").replace("__MENTION__", MENTION if p["mention"] else ""))
    remplace("\n  window.__timelines = window.__timelines || {};", js + "\n  window.__timelines = window.__timelines || {};")
    # garde-fous : plus aucune trace de l'ancienne bulle ni des grandes étoiles
    for mot in ('id="exp"', 'id="etoiles"', "#e${k}", 'getElementById("etoiles")'):
        assert mot not in out, (film, mot)
    if go:
        f.write_text(out)
    print(film, ":", "écrit" if go else "prêt (essai)", f, len(src), "→", len(out), "octets")


if __name__ == "__main__":
    for film in FILMS:
        poser(film, "--go" in sys.argv)
