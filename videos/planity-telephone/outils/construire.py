#!/usr/bin/env python3
"""« Et le téléphone ? » (Vokio classique face à Planity, 26/12/2026) : projet HyperFrames calé sur les mots dits par une voix,
avec l'extrait du VRAI appel de démo coiffure (assets du site, horodaté mot à mot) inséré entre la 2e et la 3e réplique.
Même atelier que ../reputation/tele.   python3 outils/construire.py <voix> [accélération]"""
import json, os, re, subprocess, sys
import numpy as np
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000
nom, acc = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
P = os.path.join(ICI, "projets", nom); os.makedirs(P, exist_ok=True)
if not os.path.islink(P + "/assets"): os.symlink("../../assets", P + "/assets")
pcm = lambda f, *af: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, dtype=np.float32)
def wav(f, x): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "-c:a", "pcm_s24le", f], input=x.astype(np.float32).tobytes(), check=True)
M = [{**m, "t": m["t"] / acc, "t1": m["t1"] / acc} for m in json.load(open(f"{ICI}/son/{nom}/mots.json"))["mots"]]
v = pcm(f"{ICI}/son/{nom}/voix.wav", "-af", f"atempo={acc}")
# l'extrait : deux tours entiers du vrai appel (l'assistante, puis la cliente), seul le silence entre eux est raccourci
A = json.load(open("/opt/vokio-site/assets/appels/coiffure.json"))["l"]; ap = pcm("/opt/vokio-site/assets/appel-coiffure.mp3", "-af", "loudnorm=I=-15:TP=-2:LRA=7")
TOURS = [(A[0], .52, 4.95), (A[1], 6.04, 9.85)]; f = int(.015 * SR); r = np.linspace(0, 1, f, dtype=np.float32); parts, dits, pos = [], [], 0.0
for (qui, mots, ts, fin), a, b in TOURS:
    y = ap[int(a * SR):int(b * SR)].copy(); y[:f] *= r; y[-f:] *= r[::-1]
    dits.append({"qui": qui, "a": pos, "mots": [(m.replace(" ", " "), round(t - a + pos, 3)) for m, t in zip(mots, ts)]}); parts += [y, np.zeros(int(.12 * SR), np.float32)]; pos += len(y) / SR + .12
appel = np.concatenate(parts); DA = len(appel) / SR
r1f = [m for m in M if m["r"] == 1][-1]["t1"]; r2d = next(m["t"] for m in M if m["r"] == 2); c = (r1f + r2d) / 2
T0A = r1f + .3; suite = T0A + DA + .1; dec = suite - r2d
x = np.concatenate([v[:int(c * SR)], np.zeros(int((dec) * SR), np.float32), v[int(c * SR):]]); wav(P + "/voix.wav", x)
wav(P + "/appel.wav", np.concatenate([np.zeros(int(T0A * SR), np.float32), appel, np.zeros(max(0, len(x) - int(T0A * SR) - len(appel)), np.float32)]))
for m in M:
    if m["r"] >= 2: m["t"] += dec; m["t1"] += dec

S = {0: ["Planity, c'est *pratique.*", "Sauf quand le *téléphone* sonne."], 1: ["T'as les mains dans *une couleur.*", "*Troisième* appel *raté.*", "Elle ira chez *la voisine.*"],
     2: ["Vokio décroche à ta place, *24 h/24.*<=4", "Il note *la demande,*", "et toi, tu as *le résumé.*"], 3: ["Vokio *décroche.*", "Même quand t'as les *mains prises.*"]}
reste = {k: [m for m in M if m["r"] == k] for k in S}; ch = []
for k, ls in S.items():
    for li in ls:
        mots, fort = [], False
        for w in li.replace("24 h/24", "24 h/24").split(" "):
            n = 1
            if "<=" in w: w, n = w.split("<="); n = int(n)
            fort = fort or w.startswith("*"); s = [reste[k].pop(0) for _ in range(n)]
            if n == 1: assert re.sub(r"\W", "", w).lower() == re.sub(r"\W", "", s[0]["m"]).lower(), (w, s)
            mots.append({"m": w.replace("*", ""), "t": round(s[0]["t"], 3), "f": fort})
            if w.endswith("*"): fort = False
        ch.append({"a": mots[0]["t"], "b": s[-1]["t1"], "mots": mots})
val = lambda i, s: next(w["t"] for w in ch[i]["mots"] if s in w["m"])
# 0 pratique 1 sonne 2 couleur 3 raté 4 voisine | appel | 5 décroche 24h 6 note 7 résumé 8 décroche 9 mains
fin = ch[9]["b"] + .3
T = {k: round(x, 3) for k, x in {"duree": fin + 3.6, "manques": ch[2]["a"], "troisieme": ch[3]["a"], "voisine": ch[4]["a"], "appel": T0A, "cliente": T0A + dits[1]["a"], "finappel": T0A + DA,
     "decroche": ch[5]["a"], "note": ch[6]["a"], "resume": val(7, "résumé"), "chute": ch[8]["a"], "fin": fin}.items()}
json.dump({**T, "chunks": ch}, open(P + "/instants.json", "w"), ensure_ascii=False, indent=1)
src = open(ICI + "/../reputation/planity/index.html").read(); css = re.search(r"<style>(.*?)</style>", src, re.S)[1]
etat = re.search(r'<div id="etat">.*?</div>', src, re.S)[0]
D = T["duree"]; sec = lambda i, a, b, tr, h: f'<section id="{i}" class="scene clip" data-start="{max(0, a):.3f}" data-duration="{b - max(0, a):.3f}" data-track-index="{tr}">{h}</section>\n'
FOND = {4: "sombre", 5: "orange", 8: "sombre", 9: "sombre"}; COUL = {"sombre": "#262019", "orange": "#EFA424"}; GR = {4, 5, 8, 9}; st = ""
for i, k in enumerate(ch):
    b = T["appel"] - .06 if i == 4 else T["fin"] if i == 9 else ch[i + 1]["a"] - .06
    w = " ".join(f'<span class="m"><span class="w c{i} {"fort" if w["f"] else ""}" data-t="{w["t"]}">{w["m"]}</span></span>' for w in k["mots"])
    st += sec(f"c{i}", k["a"] - .06, b, 10 + i % 2, f'<div class="fond {FOND.get(i, "")}" style="background:{COUL.get(FOND.get(i), "transparent")}"><p class="st serif {"grand" if i in GR else ""} p{i}">{w}</p></div>')
for j, d in enumerate(dits):
    t0, t1 = T["appel"] + d["a"], T["cliente"] - .04 if j == 0 else ch[5]["a"] - .06
    mots = " ".join(f'<span class="m"><span class="w" data-t="{T["appel"] + t:.3f}">{m}</span></span>' for m, t in d["mots"])
    st += sec(f"d{j}", t0 - .04, t1, 10 + j, f'<p class="qui q{j}">{"Vokio" if d["qui"] == "v" else "Camille, au téléphone"}</p><p class="st serif dit">{mots}</p>')
notif = "".join(f'<div class="notif" id="n{i}"><span class="ico"><svg viewBox="0 0 24 24" fill="#fff"><path d="M6.6 3.2 9 3a1 1 0 0 1 1 .8l.7 3.3a1 1 0 0 1-.4 1L8.500 9.500a12 12 0 0 0 6 6l1.400-1.800a1 1 0 0 1 1-.4l3.300.7a1 1 0 0 1 .8 1l-.2 2.400a2.200 2.200 0 0 1-2.200 2A15.400 15.400 0 0 1 4.600 5.400a2.200 2.200 0 0 1 2-2.200z"/></svg></span><span class="tx"><b>{n}</b><br>Appel manqué</span><span class="h">{h}</span></div>'
                for i, (n, h) in enumerate((("Camille", "10:42"), ("06 39 98 21 07", "10:47"), ("Sonia", "10:51"))))
def tel(i, contenu, boutons=True): return f'<div class="tel" id="{i}"><i class="bouton" style="left:-5px;top:264px;height:92px"></i><i class="bouton" style="left:-5px;top:372px;height:92px"></i><i class="bouton" style="right:-5px;top:308px;height:145px"></i><div class="verre"></div><div class="ecran">{contenu}<div class="ile"></div>{etat}</div></div>'
html = f"""<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>Et le téléphone ? · {nom}</title>
<!-- FICHIER GÉNÉRÉ par planity-telephone/outils/construire.py : ne pas retoucher. -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script><style>{css}
.st{{position:absolute;left:100px;width:850px;top:285px;font-size:92px;line-height:1.04;letter-spacing:-.018em;text-wrap:balance;z-index:3}}
.st .m{{padding-top:.16em;margin-top:-.16em}} .st.grand{{font-size:168px;line-height:.98;letter-spacing:-.028em;top:470px}} .st.p5{{font-size:150px}} .st.p9{{font-size:160px}}
.st .fort{{font-style:italic;color:#D9650F}} .fond{{position:absolute;inset:0}} .sombre .st{{color:#F4F1E8}} .sombre .fort{{color:#EFA424}} .orange .fort{{color:#262019}}
.st.dit{{top:395px;font-size:96px}} .qui{{position:absolute;left:100px;top:285px;font-size:40px;padding:12px 32px 14px;border-radius:99px}} .q0{{background:#EFA424;color:#262019}} .q1{{border:3px solid #262019}}
.tel{{--k:1.48;position:absolute;left:225px;top:560px;width:629px;height:1308px;border-radius:105px;background:linear-gradient(90deg,#77736D 0%,#C9C5BE 1.2%,#9C9891 3%,#8E8A84 50%,#9C9891 97%,#C9C5BE 98.800%,#77736D 100%);box-shadow:0 40px 80px rgba(38,32,25,.26),0 8px 20px rgba(38,32,25,.16);font-family:"Inter",system-ui,sans-serif}}
.verre{{position:absolute;inset:9px;border-radius:96px;background:#0A0A0B}} .ecran{{position:absolute;inset:24px;border-radius:81px;overflow:hidden;color:#fff;background:linear-gradient(175deg,#5B4A3A 0%,#2E251D 45%,#15110D 100%)}}
.ile{{position:absolute;left:197px;top:16px;width:186px;height:55px;border-radius:28px;background:#000;z-index:3}} .ecran #etat svg rect,.ecran #etat svg path{{fill:#fff}} .ecran #etat svg path[stroke]{{stroke:#fff}} .ecran #etat svg rect[fill=none]{{fill:none;stroke:#fff}}
.ecran #etat{{position:absolute;right:38px;top:31px;height:19px}} #ecran-h{{position:absolute;left:44px;top:25px;font-size:25px;font-weight:600}}
.ap-nom{{position:absolute;left:0;right:0;top:190px;text-align:center;font-size:62px;font-weight:600;letter-spacing:-.02em}} .ap-sous{{position:absolute;left:0;right:0;top:140px;text-align:center;font-size:30px;color:rgba(255,255,255,.72)}}
.rond{{position:absolute;width:112px;height:112px;border-radius:50%;top:1010px;display:flex;align-items:center;justify-content:center}} .rond svg{{width:62px}} .rl{{position:absolute;top:1136px;width:180px;text-align:center;font-size:24px}}
.avatar{{position:absolute;left:171px;top:380px;width:240px;height:240px;border-radius:50%;background:linear-gradient(180deg,#A6ABB7,#868A96);display:flex;align-items:center;justify-content:center;font-size:112px;font-weight:500}}
.onde2{{position:absolute;left:171px;top:380px;width:240px;height:240px;border-radius:50%;border:4px solid rgba(255,255,255,.6)}}
#verrou-h{{position:absolute;left:0;right:0;top:150px;text-align:center;font-size:150px;font-weight:600;letter-spacing:-.03em;line-height:1}} #verrou-d{{position:absolute;left:0;right:0;top:108px;text-align:center;font-size:30px;font-weight:500}}
.notif{{position:absolute;left:18px;right:18px;height:122px;border-radius:36px;background:rgba(250,247,242,.93);color:#1b1713;display:flex;align-items:center;gap:20px;padding:0 24px;font-size:28px;line-height:1.28}} #n0{{top:350px}} #n1{{top:486px}} #n2{{top:622px}}
.notif .ico{{width:68px;height:68px;border-radius:16px;background:#E5382B;display:flex;align-items:center;justify-content:center;flex:none}} .notif .ico svg{{width:42px}} .notif b{{font-weight:600}} .notif .tx{{flex:1}} .notif .h{{color:#7a736a;font-size:24px;align-self:flex-start;margin-top:22px}}
.onde{{position:absolute;left:100px;right:130px;top:890px;height:330px;display:flex;align-items:center;justify-content:space-between}} .onde i{{width:34px;height:320px;border-radius:17px;background:#262019;transform:scaleY(.1)}}
#fiche{{position:absolute;left:100px;top:560px;width:850px;padding:50px 54px 54px;border-radius:48px;background:#fff;border:3px solid rgba(38,32,25,.12);box-shadow:0 24px 60px rgba(38,32,25,.13)}}
#fiche .tag{{display:inline-block;font-family:"Geist Mono",monospace;font-size:36px;background:#DCE5D2;padding:8px 24px 10px;border-radius:14px}} #fiche .n{{font-size:62px;margin:28px 0 4px}} #fiche .d{{font-size:38px;color:#6F695F}} #fiche .t{{margin-top:32px;padding:30px 0 6px 34px;border-left:6px solid #EFA424;font-size:45px;line-height:1.38;min-height:200px}}
#m2,#r0{{white-space:normal}} #fin #phrase{{top:640px;font-size:118px}} #fin > p.cta-l{{top:985px}} #mention{{opacity:0}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
""" + sec("s-sonne", 0, T["manques"] - .05, 0, tel("t1", '<p class="ap-sous">mobile</p><p class="ap-nom">Camille</p><i class="onde2" id="o1"></i><i class="onde2" id="o2"></i><div class="avatar">C</div><div class="rond" style="left:78px;background:#EB4E3D"><svg viewBox="0 0 24 24" fill="#fff" style="transform:rotate(135deg)"><path d="M6.600 3.200 9 3a1 1 0 0 1 1 .8l.7 3.300a1 1 0 0 1-.4 1L8.500 9.500a12 12 0 0 0 6 6l1.400-1.800a1 1 0 0 1 1-.4l3.300.7a1 1 0 0 1 .8 1l-.2 2.400a2.200 2.200 0 0 1-2.200 2A15.400 15.400 0 0 1 4.600 5.400a2.200 2.200 0 0 1 2-2.200z"/></svg></div><div class="rond" style="right:78px;background:#34C759"><svg viewBox="0 0 24 24" fill="#fff"><path d="M6.600 3.200 9 3a1 1 0 0 1 1 .8l.7 3.300a1 1 0 0 1-.4 1L8.500 9.500a12 12 0 0 0 6 6l1.400-1.800a1 1 0 0 1 1-.4l3.300.7a1 1 0 0 1 .8 1l-.2 2.400a2.200 2.200 0 0 1-2.200 2A15.400 15.400 0 0 1 4.600 5.400a2.200 2.200 0 0 1 2-2.200z"/></svg></div><p class="rl" style="left:44px">Refuser</p><p class="rl" style="right:44px">Accepter</p><p id="ecran-h">10:42</p>')) \
 + sec("s-manques", T["manques"] - .05, T["voisine"] - .04, 1, tel("t2", f'<p id="verrou-d">mardi 12 janvier</p><p id="verrou-h">10:51</p>{notif}')) \
 + sec("s-onde", T["appel"] - .06, ch[5]["a"] - .06, 0, '<div class="onde">' + "<i></i>" * 15 + "</div>") \
 + sec("s-fiche", T["note"] - .05, T["chute"] - .04, 0, '<div id="fiche"><span class="tag">DEMANDE DE RDV</span><p class="n">Camille</p><p class="d">Appel de 10:42 · 1 min</p><p class="t" id="resu"></p></div>') \
 + sec("s-halo", T["fin"] - .05, D, 3, '<div id="halo"></div>') \
 + sec("s-fin", T["fin"] - .02, D, 4, '<div id="fin"><p id="mot" class="serif"><span class="seg" id="mot-a">Vok</span><span class="seg i" id="mot-i">ı<span id="mot-pt"></span></span><span class="seg" id="mot-o">o</span></p><p id="phrase" class="serif"><span class="m"><span class="w p">Planity, l\'agenda.</span></span><br><em><span class="m"><span class="w p">Vokio, le téléphone.</span></span></em></p><p class="cta-l"><span id="cta">Dès 59 € par mois · 14 jours d\'essai</span></p><p id="site">vokio.fr</p></div>') \
 + st + sec("s-mention", 0, D, 9, '<p id="mention">Établissement fictif · vrai appel de démonstration</p>') + f"""</div>
<script>(function(){{const T={json.dumps(T)};const tl=gsap.timeline({{paused:true}}),X="expo.out",O="power3.out";
document.querySelectorAll(".st .w").forEach(w=>{{const t=+w.dataset.t;if(w.classList.contains("c0")){{if(t>.05)tl.fromTo(w,{{scale:1}},{{scale:1.07,duration:.09,yoyo:true,repeat:1,transformOrigin:"0% 80%"}},t);}}else tl.fromTo(w,{{yPercent:125}},{{yPercent:0,duration:.26,ease:X}},t-.05);}});
// l'appel qui sonne dès l'image 0 : le téléphone vibre par salves, les anneaux partent de la photo
const S1=T.manques-.05;for(let t=0;t<S1;t+=1.25)for(let k=0;k<10&&t+.05*k<S1-.1;k++)tl.to("#t1",{{x:k%2?-9:9,rotation:k%2?-.9:.9,duration:.05,ease:"none"}},t+.05*k),k===9&&tl.to("#t1",{{x:0,rotation:0,duration:.05}},t+.5);
["#o1","#o2"].forEach((o,i)=>{{for(let t=i*.6;t<S1;t+=1.25)tl.fromTo(o,{{scale:1,opacity:.75}},{{scale:1.75,opacity:0,duration:1.2,ease:"power1.out",immediateRender:false}},t);}});
// les appels manqués tombent un par un, le troisième sur « Troisième »
tl.fromTo("#t2",{{y:60}},{{y:0,duration:.35,ease:X}},T.manques-.05);
const p=(T.troisieme-T.manques)/2;["#n0","#n1","#n2"].forEach((n,i)=>{{const t=i<2?T.manques+.15+p*i:T.troisieme;tl.fromTo(n,{{y:-60,scale:.8,opacity:0}},{{y:0,scale:1,opacity:1,duration:.32,ease:"back.out(1.8)"}},t);tl.fromTo("#t2",{{x:0}},{{x:i<2?7:14,duration:.05,yoyo:true,repeat:5,immediateRender:false}},t);}});
const ON=ONDE;ON.forEach((l,k)=>l.forEach((v,i)=>tl.to(".onde i:nth-child("+(i+1)+")",{{scaleY:v,duration:.09,ease:"none"}},T.appel-.05+k*.09)));
tl.set(".onde i",{{backgroundColor:"#EFA424"}},0);tl.to(".onde i",{{backgroundColor:"#262019",duration:.15}},T.cliente-.05);
tl.to("#mention",{{opacity:1,duration:.2}},T.appel);tl.to("#mention",{{opacity:0,duration:.1}},T.decroche-.15);
// le résumé s'écrit
tl.fromTo("#fiche",{{y:800}},{{y:0,duration:.45,ease:X}},T.note-.03);
const q="Souhaite un balayage demain, vers dix heures.",d0=T.note+.35,dd=Math.max(.8,T.chute-T.note-1.1);tl.set("#resu",{{textContent:""}},0);for(let i=1;i<=q.length;i++)tl.set("#resu",{{textContent:q.slice(0,i)}},d0+dd*i/q.length);
tl.fromTo("#halo",{{opacity:0,scale:.86}},{{opacity:1,scale:1,duration:.9,ease:"sine.out"}},T.fin);
tl.fromTo("#mot-a",{{clipPath:"inset(-30% 114% -30% -14%)"}},{{clipPath:"inset(-30% -14% -30% -14%)",duration:.4,ease:O}},T.fin);tl.fromTo(["#mot-i","#mot-o"],{{clipPath:"inset(-30% 114% -30% -14%)"}},{{clipPath:"inset(-30% -14% -30% -14%)",duration:.3,ease:O,stagger:.08}},T.fin+.2);
tl.fromTo("#mot-pt",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},T.fin+.5);tl.fromTo("#phrase .p",{{yPercent:160}},{{yPercent:0,duration:.45,ease:X,stagger:.4}},T.fin+.5);
tl.fromTo("#cta",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:X}},T.fin+1.4);tl.fromTo("#site",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.4,ease:O}},T.fin+1.7);
tl.to({{}},{{duration:.01}},T.duree-.02);window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;}})();</script></body></html>"""
n = int((T["finappel"] - T["appel"] + .1) / .09); on = []
for k in range(n):
    a = int(k * .09 * SR); s = appel[a:a + int(.09 * SR)]; q = float(np.sqrt((s ** 2).mean() + 1e-9)) if len(s) else 0
    on.append([round(max(.1, min(1, q * 10 * (.35 + .65 * abs(np.sin(i * 1.9 + k * .8))) * (1 - .06 * abs(i - 7)))), 3) for i in range(15)])
open(P + "/index.html", "w").write(html.replace("ON=ONDE", "ON=" + json.dumps(on)))
print(nom, "durée", D, "| appel", T["appel"], "→", T["finappel"], "| fin", T["fin"])
