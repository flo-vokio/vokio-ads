#!/usr/bin/env python3
"""« La télé ou Google » : fabrique le projet HyperFrames d'une voix, chaque scène calée sur les MOTS dits (son/<voix>/mots.json).
Reprend de ../planity : police, vrai iPhone, fiches comparées, saisie filmée, carte de fin.
  python3 outils/construire.py <voix> [accélération]   → projets/<voix>/index.html + instants.json + voix.wav (accélérée)
Pour la voix de Florian : déposer son/florian/{voix.wav,mots.json} et relancer.
"""
import json, os, re, subprocess, sys
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
nom, acc = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
P = os.path.join(ICI, "projets", nom); os.makedirs(P, exist_ok=True)
if not os.path.islink(os.path.join(P, "assets")): os.symlink("../../assets", os.path.join(P, "assets"))
J = json.load(open(os.path.join(ICI, "son", nom, "mots.json")))
M = [{**m, "t": m["t"] / acc, "t1": m["t1"] / acc} for m in J["mots"]]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(ICI, "son", nom, "voix.wav"), "-af", f"atempo={acc}", "-ar", "48000", "-c:a", "pcm_s24le",
                os.path.join(P, "voix.wav")], check=True)

# Sous-titres = titres de scène. « 2 € <= Deux euros » : ce qu'on lit <= ce qui est dit. *mot* = en couleur.
S = {0: ["Planity augmente *encore.*", "Et t'as vu ce qu'ils ont *répondu ?*"],
     1: ["*2 €*<=2 de plus par mois,", "entre autres pour leurs *pubs* à la *télé.*", "À la *télé !*"],
     2: ["Ta future cliente, elle regarde *pas* la télé.", "Elle cherche sur *Google.*"],
     3: ["Et elle choisit celle qui a *240*<=3 *avis.*", "Même si la meilleure, c'est *toi.*"],
     4: ["Tes avis Planity ?", "Ils restent sur *Planity.*"],
     5: ["Avec Vokio, tu tapes *son numéro.*", "Deux heures après, elle reçoit *un SMS,*", "et elle arrive direct sur ta *fiche Google.*"],
     6: (["Vokio, c'est un gars *tout seul.*", "Il a *pas* de pub à la télé.", "Il a *un micro.*"] if nom == "manon" else
         ["Moi c'est Florian, j'ai créé Vokio *tout seul.*", "J'ai *pas* de pub à la télé.", "J'ai *un micro.*"])}
chunks, reste = [], {r: [m for m in M if m["r"] == r] for r in range(7)}
for r, lignes in S.items():
    for li in lignes:
        li, mots, fort = li.replace("2 €", "2 €"), [], False
        for w in re.sub(r" ([?!])", " \\1", li).split(" "):
            n = 1
            if "<=" in w: w, n = w.split("<="); n = int(n)
            if w.startswith("*"): fort = True
            src = [reste[r].pop(0) for _ in range(n)]
            if n == 1:
                a, b = (re.sub(r"\W", "", x).lower() for x in (w, src[0]["m"])); assert a == b, (r, a, b)
            mots.append({"m": w.strip("*") if not w.endswith("*") else w.replace("*", ""), "t": round(src[0]["t"], 3), "f": fort})
            if w.endswith("*"): fort = False
        chunks.append({"r": r, "mots": mots, "a": mots[0]["t"], "b": src[-1]["t1"]})
C = {i: c["a"] for i, c in enumerate(chunks)}      # 0 augmente 1 répondu 2 2€ 3 pubs 4 télé! 5 cliente 6 google 7 240 8 toi 9 avis 10 restent 11 numéro 12 sms 13 fiche 14 seul 15 pas pub 16 micro
prix = reste[6][0]["t"]
val = lambda i, s: next(w["t"] for w in chunks[i]["mots"] if s in w["m"])
fin_voix = M[-1]["t1"]
T = {"duree": round(fin_voix + 2.0, 2), "tele": C[4], "eteint": val(5, "pas"), "google": C[6], "fiches": C[7], "n240": val(7, "240"), "toi": val(8, "toi"),
     "planity": C[9], "form": C[11], "tel": C[12], "bulle": val(12, "SMS") - .1, "toucher": C[13] + .05, "seul": C[14], "paspub": C[15], "micro": C[16], "fin": prix - .12}
T["etoiles"] = T["toucher"] + .72
T["sortie"] = T["seul"] - .15
assert T["etoiles"] + .9 < T["sortie"], ("étoiles trop courtes", T)
T = {k: round(v, 3) for k, v in T.items()}
json.dump({**T, "chunks": chunks}, open(os.path.join(P, "instants.json"), "w"), ensure_ascii=False, indent=1)

src = open(os.path.join(ICI, "..", "planity", "index.html")).read()
css = re.search(r"<style>(.*?)</style>", src, re.S)[1]
tel = re.search(r'<div id="tel">.*?\n    </div>\n  </section>', src, re.S)[0].rsplit("</section>", 1)[0]
etoile = "M50 4l13.5 28.4 31.1 3.9-22.9 21.4 5.9 30.8L50 73.4 22.4 88.5l5.9-30.8L5.4 36.3l31.1-3.9z"
D = T["duree"]
sec = lambda i, a, b, tr, h: f'<section id="{i}" class="scene clip" data-start="{max(0, a):.3f}" data-duration="{b - max(0, a):.3f}" data-track-index="{tr}">{h}</section>\n'
grands = {0, 1, 4, 9, 10, 14}
st = ""
FOND = {1: "sombre", 9: "orange", 14: "sombre"}; COUL = {"sombre": "#262019", "orange": "#EFA424"}   # 10 se pose sur le fond de 9
for i, c in enumerate(chunks):
    fin = chunks[i + 1]["a"] - .04 if i + 1 < len(chunks) else T["fin"]
    if i == 9: fin = chunks[11]["a"] - .04
    mots = " ".join(f'<span class="m"><span class="w c{i} {"fort" if w["f"] else ""}{" sur" if i == 10 else ""}" data-t="{w["t"]}">{w["m"]}</span></span>' for w in c["mots"])
    st += sec(f"c{i}", c["a"] - .06, fin, 10 + i % 2 if i not in (9, 10) else (12 if i == 9 else 10), f'<div class="fond {FOND.get(i, "")}" style="background:{COUL.get(FOND.get(i), "transparent")}"><p class="st serif {"grand" if i in grands else ""} p{i}">{mots}</p></div>')

html = f"""<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>La télé ou Google · {nom}</title>
<!-- FICHIER GÉNÉRÉ par tele/outils/construire.py : ne pas retoucher. -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{css}
.st{{position:absolute;left:100px;width:850px;top:285px;font-size:88px;line-height:1.04;letter-spacing:-.018em}}
.st.grand{{font-size:150px;line-height:.98;letter-spacing:-.028em;top:520px}}
.st{{text-wrap:balance;z-index:3}} .st .m{{padding-top:.16em;margin-top:-.16em}}
.fond{{position:absolute;inset:0}} .sombre .st{{color:#F4F1E8}} .sombre .fort{{color:#EFA424!important}} .orange .fort{{color:#262019!important}}
.st .fort{{font-style:italic;color:#D9650F}}
.st .fort.sur{{color:#262019}}
#fB .nb,#fB .nom,#fB .note{{transition:none}}
.st.p0{{font-size:178px;top:470px}} .st.p4{{font-size:200px;top:285px}} .st.p9{{top:430px}} .st.p10{{top:800px}} .st.p14{{font-size:138px;top:480px}}
#cit{{position:absolute;left:100px;top:560px;width:850px;padding:50px 54px 52px;border-radius:44px;background:#262019;color:#F4F1E8}}
#cit .qui{{font-size:36px;color:#BDB4A5;margin-bottom:26px}} #cit .q{{font-size:45px;line-height:1.36}}
#cit mark{{color:inherit;background:linear-gradient(#EFA424,#EFA424) no-repeat 0 0/var(--s,0%) 100%;border-radius:8px;padding:0 .08em;margin:0 -.08em}}
#tv{{position:absolute;left:140px;top:640px;width:760px;height:600px}}
#cadre{{position:absolute;left:0;top:90px;width:760px;height:510px;border-radius:64px;background:#262019}}
#dalle{{position:absolute;left:38px;top:128px;width:684px;height:434px;border-radius:44px;background:#0F0C09;overflow:hidden}}
#image{{position:absolute;inset:0;background:#EFA424;display:flex;align-items:center;justify-content:center;font-family:"Instrument Serif",Georgia,serif;font-size:300px;letter-spacing:-.04em;color:#262019}}
#image::after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(38,32,25,.13) 0 5px,transparent 5px 12px)}}
#balayage{{position:absolute;left:0;right:0;height:110px;background:rgba(255,255,255,.28)}}
.ant{{position:absolute;width:12px;height:190px;border-radius:6px;background:#262019;top:-62px;transform-origin:50% 100%}}
#mention{{opacity:0}}
#champ{{position:absolute;left:100px;top:640px;width:850px;height:150px;border-radius:75px;background:#fff;border:3px solid rgba(38,32,25,.16);box-shadow:0 18px 44px rgba(38,32,25,.12);display:flex;align-items:center;padding:0 48px;gap:30px;font-size:47px;white-space:nowrap}}
#champ svg{{width:58px;height:58px;flex:none}} #cur{{display:inline-block;width:4px;height:56px;background:#D9650F;margin-left:4px;vertical-align:-12px}}
.badge{{position:absolute;right:44px;top:42px;padding:12px 30px 14px;border-radius:99px;background:#262019;color:#F4F1E8;font-size:42px}}
#onde{{position:absolute;left:100px;right:130px;top:700px;height:420px;display:flex;align-items:center;justify-content:space-between}}
#onde i{{width:34px;height:400px;border-radius:17px;background:#262019;transform:scaleY(.09)}} #onde i:nth-child(5n+3){{background:#EFA424}}
#fA{{top:560px}} #fB{{top:880px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
""" + sec("s-cit", C[2] - .1, T["tele"] - .02, 0, '<div id="cit"><p class="qui">Planity, en commentaire sur TikTok, décembre 2026</p><p class="q">« Cette évolution de <mark id="m1">2 € par mois</mark> est notamment liée à l\'inflation […]. Elle nous permet de continuer […] à renforcer la visibilité des professionnels, notamment grâce à nos <mark id="m2">campagnes TV</mark>. »</p></div>') \
 + sec("s-tv", T["tele"] - .05, T["google"] - .03, 1, '<div id="tv"><i class="ant" style="left:330px;transform:rotate(-32deg)"></i><i class="ant" style="left:418px;transform:rotate(32deg)"></i><div id="cadre"></div><div id="dalle"><div id="image">+2&nbsp;€<div id="balayage"></div></div></div></div>') \
 + sec("s-google", T["google"] - .05, T["fiches"] - .04, 0, '<div id="champ"><svg viewBox="0 0 24 24" fill="none" stroke="#262019" stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg><span><span id="tape"></span><i id="cur"></i></span></div>') \
 + sec("s-fiches", T["fiches"] - .05, T["planity"] - .04, 1, '<div class="fiche" id="fA"></div><div class="fiche" id="fB"></div>') \
 + sec("s-form", T["form"] - .05, T["tel"] + .25, 0, '<div class="carte" id="form"><img id="planche" src="assets/captures/saisie-planche.png" alt=""></div>') \
 + sec("s-tel", T["tel"] - .05, T["seul"] - .02, 2, tel) \
 + sec("s-onde", T["paspub"] - .05, T["fin"], 1, '<div id="onde">' + "<i></i>" * 15 + "</div>") \
 + sec("s-halo", T["fin"] - .05, D, 3, '<div id="halo"></div>') \
 + sec("s-fin", T["fin"] - .02, D, 4, '<div id="fin"><p id="mot" class="serif"><span class="seg" id="mot-a">Vok</span><span class="seg i" id="mot-i">ı<span id="mot-pt"></span></span><span class="seg" id="mot-o">o</span></p><p id="sous" class="serif"><span class="m"><span class="w r">Réputation</span></span></p><p id="phrase" class="serif"><span class="m"><span class="w p">Garde Planity.</span></span><br><em><span class="m"><span class="w p">Ajoute Google.</span></span></em></p><p class="cta-l"><span id="cta">Dès 19,99 € par mois · 14 jours d\'essai</span></p><p id="site">vokio.fr/avis</p></div>') \
 + st + sec("s-mention", 0, D, 9, '<p id="mention">Établissements fictifs · captures réelles de app.vokio.fr</p>') + f"""</div>
<script>(function(){{
const T={json.dumps(T)};
const E="{etoile}";let u=0;
const rang=n=>Array.from({{length:5}},(_,k)=>{{const f=Math.max(0,Math.min(1,n-k)),d="cp"+u++;return `<svg viewBox="0 0 100 100"><defs><clipPath id="${{d}}"><rect width="${{100*f}}" height="100"/></clipPath></defs><path class="vide" d="${{E}}"/><path class="sol" clip-path="url(#${{d}})" d="${{E}}"/></svg>`}}).join("");
const fiche=(e,nom,n,a,b)=>document.getElementById(e).innerHTML=`<p class="nom">${{nom}}</p><div class="ligne"><span class="note">${{n.toFixed(1).replace(".",",")}}</span><span class="et">${{rang(n)}}</span><span class="nb"><b>${{a}}</b> avis</span></div>${{b?`<span class="badge" id="badge">${{b}}</span>`:""}}`;
fiche("fA","Institut Camélia",4.9,"12","Toi");fiche("fB","L'institut d'à côté",4.6,"240");
const tl=gsap.timeline({{paused:true}}),X="expo.out",O="power3.out";
document.querySelectorAll(".st .w").forEach(w=>{{const t=+w.dataset.t;
  if(w.classList.contains("c0")){{if(t>0.05)tl.fromTo(w,{{scale:1}},{{scale:1.07,duration:.09,yoyo:true,repeat:1,ease:"power2.out",transformOrigin:"0% 80%"}},t);}}
  else tl.fromTo(w,{{yPercent:125}},{{yPercent:0,duration:.26,ease:X}},t-.05);}});
// la citation
tl.fromTo("#cit",{{y:120,opacity:0}},{{y:0,opacity:1,duration:.42,ease:X}},{C[2] - .1:.3f});
tl.fromTo("#m1",{{"--s":"0%",color:"#F4F1E8"}},{{"--s":"100%",color:"#262019",duration:.3,ease:"power2.out"}},{C[2] + .25:.3f});
tl.fromTo("#m2",{{"--s":"0%",color:"#F4F1E8"}},{{"--s":"100%",color:"#262019",duration:.3,ease:"power2.out"}},{val(3, "pubs"):.3f});
// la télé : surgit, balaie, s'éteint comme un vieux poste
tl.fromTo("#tv",{{scale:.5,rotation:-7,opacity:0}},{{scale:1,rotation:0,opacity:1,duration:.42,ease:"back.out(1.9)"}},T.tele-.04);
tl.fromTo("#image",{{scale:1.18}},{{scale:1,duration:.3,ease:O}},T.tele+.05);
tl.fromTo("#balayage",{{y:-120}},{{y:560,duration:.8,ease:"none",repeat:4}},T.tele);
tl.to("#image",{{scaleY:.012,duration:.13,ease:"power3.in"}},T.eteint);tl.to("#image",{{backgroundColor:"#FFF6E2",color:"rgba(0,0,0,0)",duration:.05}},T.eteint+.08);
tl.to("#image",{{scaleX:0,duration:.16,ease:"power3.in"}},T.eteint+.14);
tl.to("#tv",{{rotation:4,y:70,duration:.35,ease:"power2.out"}},T.eteint+.12);
// la recherche
tl.fromTo("#champ",{{y:70,opacity:0}},{{y:0,opacity:1,duration:.32,ease:X}},T.google-.03);
const q="institut près de chez moi",dq=Math.min(.95,T.fiches-T.google-.3);for(let i=1;i<=q.length;i++)tl.set("#tape",{{textContent:q.slice(0,i)}},T.google+.1+dq*i/q.length);tl.set("#tape",{{textContent:""}},0);
// les deux fiches
tl.fromTo("#fA",{{x:-1000}},{{x:0,duration:.45,ease:X}},T.fiches-.04);tl.fromTo("#fB",{{x:1000}},{{x:0,duration:.45,ease:X}},T.fiches+.1);
tl.to("#fB",{{backgroundColor:"#262019",color:"#F4F1E8",duration:.18}},T.n240);tl.to("#fB .nb",{{color:"#F4F1E8",duration:.18}},T.n240);tl.to("#fB .nb b",{{color:"#EFA424",duration:.18}},T.n240);tl.fromTo("#fB",{{scale:1}},{{scale:1.045,duration:.16,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},T.n240);tl.to("#fA",{{opacity:.45,duration:.25}},T.n240);
tl.set("#badge",{{scale:0}},0);tl.to("#fA",{{opacity:1,duration:.2}},T.toi-.1);tl.to("#fB",{{opacity:.4,duration:.25}},T.toi-.1);tl.to("#badge",{{scale:1,duration:.38,ease:"back.out(2.4)"}},T.toi-.02);
// la saisie
const EE=[];for(let n=0;n<=20;n++)EE.push(n);EE.push("pleine","presse","note");const mo=(e,t)=>tl.set("#planche",{{y:-858*EE.indexOf(e)}},t);
tl.set("#planche",{{y:0}},0);tl.fromTo("#form",{{y:900}},{{y:0,duration:.45,ease:X}},T.form-.03);
const f0=T.form+.35,fd=Math.max(.9,T.tel-T.form-.75);for(let n=1;n<=20;n++)mo(n,f0+fd*n/21);mo("pleine",f0+fd);mo("presse",f0+fd+.1);mo("note",f0+fd+.24);tl.to("#form",{{height:861,duration:.2,ease:O}},f0+fd+.24);
tl.to("#form",{{y:1400,duration:.28,ease:"power2.in"}},T.tel-.03);
// l'iPhone (repris de planity)
tl.fromTo("#tel",{{y:1450}},{{y:0,duration:.55,ease:X}},T.tel+.02);
tl.fromTo("#horo",{{opacity:0}},{{opacity:1,duration:.2}},T.bulle);tl.fromTo("#bulle",{{opacity:0,scale:.86}},{{opacity:1,scale:1,duration:.34,ease:"back.out(1.5)",transformOrigin:"0% 100%"}},T.bulle);
const tt=T.toucher;tl.fromTo("#doigt-lien",{{opacity:0,scale:.55}},{{opacity:1,scale:1,duration:.12}},tt-.03);tl.to("#lien",{{backgroundColor:"rgba(0,0,0,.13)",duration:.08}},tt);tl.to("#doigt-lien",{{opacity:0,scale:1.15,duration:.2}},tt+.18);
const to=tt+.26;tl.set("#web",{{opacity:1}},to);tl.fromTo("#web",{{scale:.86}},{{scale:1,duration:.36,ease:O,transformOrigin:"50% 45%"}},to);tl.to("#msg",{{opacity:0,duration:.18}},to+.1);tl.to("#heure",{{opacity:0,duration:.1}},to);tl.fromTo("#fil",{{opacity:0}},{{opacity:1,duration:.18}},to+.12);
const te=T.etoiles,PA=68*1.9;tl.set("#doigt-etoiles",{{x:0}},0);tl.set(".pleine",{{scale:0,opacity:0,transformOrigin:"50% 55%"}},0);tl.fromTo("#doigt-etoiles",{{opacity:0,scale:.55}},{{opacity:1,scale:1,duration:.1}},te-.02);
for(let k=0;k<5;k++){{if(k)tl.to("#doigt-etoiles",{{x:PA*k,duration:.1,ease:"power1.inOut"}},te+.14*k-.08);tl.fromTo("#we"+k,{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.24,ease:"back.out(2.2)",immediateRender:false}},te+.14*k);}}
tl.to("#doigt-etoiles",{{opacity:0,duration:.2}},te+.74);tl.fromTo("#w-publier",{{backgroundColor:"#E3E3E3",color:"#9A9A9A"}},{{backgroundColor:"#0B57D0",color:"#FFFFFF",duration:.22}},te+.66);
tl.to("#tel",{{y:1500,duration:.28,ease:"power2.in"}},T.sortie);
tl.set("#mention",{{opacity:0}},0);tl.to("#mention",{{opacity:1,duration:.2}},T.fiches);tl.to("#mention",{{opacity:0,duration:.1}},T.planity-.12);tl.to("#mention",{{opacity:1,duration:.2}},T.form+.1);tl.to("#mention",{{opacity:0,duration:.2}},T.tel-.1);
// l'onde : la voix elle-même (niveaux mesurés dans la piste, posés par ONDE)
const ON=ONDE;ON.forEach((l,k)=>l.forEach((v,i)=>tl.to("#onde i:nth-child("+(i+1)+")",{{scaleY:v,duration:.09,ease:"none"}},T.paspub-.05+k*.09)));
// la fin
tl.fromTo("#halo",{{opacity:0,scale:.86}},{{opacity:1,scale:1,duration:.9,ease:"sine.out"}},T.fin);
tl.fromTo("#mot-a",{{clipPath:"inset(-30% 114% -30% -14%)"}},{{clipPath:"inset(-30% -14% -30% -14%)",duration:.4,ease:O}},T.fin);tl.fromTo(["#mot-i","#mot-o"],{{clipPath:"inset(-30% 114% -30% -14%)"}},{{clipPath:"inset(-30% -14% -30% -14%)",duration:.3,ease:O,stagger:.08}},T.fin+.2);
tl.fromTo("#mot-pt",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},T.fin+.5);tl.fromTo("#sous .r",{{yPercent:160}},{{yPercent:0,duration:.45,ease:X}},T.fin+.3);
tl.fromTo("#phrase .p",{{yPercent:160}},{{yPercent:0,duration:.45,ease:X,stagger:.35}},T.fin+.7);
tl.fromTo("#cta",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:X}},T.fin+1.5);tl.fromTo("#site",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.4,ease:O}},T.fin+1.8);
tl.to({{}},{{duration:.01}},T.duree-.02);
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;}})();</script></body></html>"""
# onde : niveau de la voix par tranche de 90 ms, réparti sur 15 barres (forme fixe, pas de hasard)
import numpy as np
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(P, "voix.wav"), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, dtype=np.float32)
n = int((T["fin"] - T["paspub"] + .1) / .09); on = []
for k in range(n):
    a = int((T["paspub"] - .05 + k * .09) * 16000); s = x[max(0, a):a + 1440]; r = float(np.sqrt((s ** 2).mean() + 1e-9)) if len(s) else 0
    on.append([round(max(.09, min(1, r * 5.2 * (.35 + .65 * abs(np.sin(i * 1.9 + k * .8))) * (1 - .06 * abs(i - 7)))), 3) for i in range(15)])
open(os.path.join(P, "index.html"), "w").write(html.replace("ON=ONDE", "ON=" + json.dumps(on)))
print(nom, "durée", D, "| prix", round(prix, 2), "| fin de voix", round(fin_voix, 2), "| carte de fin", round(D - T["fin"], 2), "s")
