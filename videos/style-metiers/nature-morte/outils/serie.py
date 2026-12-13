#!/usr/bin/env python3
"""Style A « Nature morte » · série par métier (12/12/2026, BRIEF-METIERS.md) : une composition commune, une fiche par
métier (metiers/<metier>.json), une bibliothèque d'objets (outils/objets.py).

    python3 /opt/vokio-ads/videos/style-metiers/nature-morte/outils/serie.py <metier>      → films/<metier>/ (index.html,
                                                                                          minutage.json, assets), et
                                                                                          minutage-<metier>.md

Minutage calculé à partir des textes avec la GRILLE DE RYTHME du brief (priorité de Florian : « le spectateur ne doit
jamais attendre, ni courir ») :
  · phrase seule visible et immobile 0,25 s par mot + 0,6 s (1,2 s au moins, 2,4 s au plus) ; accroche ≥ 1,6 s ;
  · SMS : le doigt touche le lien 2,3 s après l'arrivée de la bulle (le disque s'approche dès +2,05 s), scène iPhone
    entière 5 à 6 s ; étoiles : un appui sur la 5e, cascade 0,2 s, tenue 0,6 s ; « C’est noté » 1,2 s ;
  · mouvements de caméra 0,45 s ; compteur 1,6 s (lent, rapide, lent), chiffre final + « En 2 mois : » tenus 1,6 s ;
  · fin : 2,5 s lisibles après l'adresse, son jusqu'au bout.
Tout le reste vient de la version onglerie auditée (outils/fabriquer.py) : papier découpé à pas (15 i/s), texte, app et
iPhone à 30 i/s, mention « Établissements fictifs », jamais « Julie », étoiles en un appui, page d'avis inchangée.
"""
import json
import math
import shutil
import sys
from pathlib import Path

sys.path.insert(0, "/opt/vokio-ads/videos/reputation/outils")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import iphone_avis as IA  # noqa: E402
import objets as O  # noqa: E402

ICI = Path(__file__).resolve().parent.parent
NB = " "
COMPTOIRS = dict(ivoire=("#F4F1E8", "comptoir.png"), lin=("#EDE6D8", "comptoir-lin.png"), perle=("#ECEAE5", "comptoir-perle.png"),
                 bois=("#E8D8BF", "comptoir-bois.png"), beton=("#E3E1DC", "comptoir-beton.png"))
K, TEL_GAUCHE, TEL_HAUT = 1.9, 128, 530
POSE, LEVE, PART, PAN = 0.55, 0.1333, 0.42, 0.5


def g(t):
    return round(round(t * 15) / 15, 4)


def mots_de(*lignes):
    return sum(len([w for w in l.replace(NB + ":", "").split() if w not in (":",)]) for l in lignes if l)


def lisible(n):
    return round(min(2.4, max(1.2, 0.25 * n + 0.6)), 2)


def revele(n):
    """Temps pour qu'une ligne de n mots soit entièrement posée (montée 0,6 s, décalage 0,06 s par mot)."""
    return 0.6 + 0.06 * (n - 1)


def note_arrondie(x):
    return math.floor(x * 10 + 0.5) / 10


def minutage(F):
    T, regles = {}, []

    def r(instant, quoi, duree, regle):
        regles.append((round(instant, 2), quoi, duree, regle))

    # 13/12, après l'audit de la série (audit-nature-morte-metiers/RAPPORT.md) : poses à 30 i/s (0,55 s, sans
    # téléportation), panoramiques 0,55 s, aucune image figée plus de 1,5 s, aucune légende qui en croise une autre,
    # le doigt entre en mouvement à + 1,2 s et appuie à + 2,25 s, la page s'ouvre 0,1 s après l'appui.
    SORT = 0.32                                        # durée de sortie d'une légende (0,3 s) + une image
    # 1 · accroche (fiche A posée, lisible dès l'image 0) ; la fiche voisine entre à 1,45 s (rien de figé > 1,5 s)
    n_acc = mots_de(*F["accroche"])
    T["b"] = g(1.45)
    contact_b = round(T["b"] + POSE, 3)
    r(0, "accroche sur la fiche : " + " ".join(F["accroche"]), contact_b, f"≥ 1,6 s (0,25 × {n_acc} + 0,6 = {lisible(n_acc)})")
    n_c = mots_de(F["concurrent"]["etiquette"], F["concurrent"]["ligne"])
    T["devinez"] = round(contact_b + min(lisible(n_c) - 0.6, 1.35), 2)
    r(contact_b, "fiche du concurrent : " + F["concurrent"]["etiquette"] + " " + F["concurrent"]["ligne"], lisible(n_c), f"0,25 × {n_c} + 0,6")
    dv0 = T["devinez"] + revele(4)
    # « Devinez qui on choisit. » : c'est la fiche du CONCURRENT qu'on prend : elle est soulevée et vient devant la nôtre
    T["b_reprise"] = round(dv0 + 0.35, 2)
    T["devinez_sortie"] = round(dv0 + lisible(4), 2)
    r(dv0, "« Devinez qui on choisit. »", lisible(4), "0,25 × 4 + 0,6 ; la fiche voisine passe devant la nôtre")
    T["pan1"] = round(T["devinez_sortie"] + SORT, 2)   # la légende est partie avant que la caméra bouge
    P = T["pan1"] + PAN
    # 4 · le poste : la 1re ligne, puis le geste A une fois la ligne posée ; la 2e ligne, puis le geste B
    l1, l2 = F["clients"]
    n1, n2 = mots_de(l1), mots_de(l2)
    T["ravies"] = round(P - 0.1, 2)
    T["A"] = round(T["ravies"] + revele(n1) + 0.05, 2)
    T["oublient"] = round(T["ravies"] + revele(n1) + 0.65, 2)
    T["B"] = round(T["oublient"] + revele(n2) + 0.55, 2)   # au milieu de la lecture : jamais plus de 1,5 s figé
    T["poste_sortie"] = round(T["oublient"] + revele(n2) + lisible(n2), 2)
    T["poste_legende_sortie"] = T["poste_sortie"]
    r(T["ravies"] + revele(n1), "« " + l1 + " »", round(T["poste_sortie"] - T["ravies"] - revele(n1), 2), "reste à l'écran avec la 2e ligne")
    r(T["oublient"] + revele(n2), "« " + l2 + " »", lisible(n2), f"0,25 × {n2} + 0,6")
    T["pan2"] = round(T["poste_sortie"] + SORT, 2)
    C = T["pan2"] + PAN
    # 5 · la caisse
    c1, c2 = F["caisse"]
    nc = mots_de(c1, c2)
    T["caisse_legende"] = round(C + 0.02, 2)   # contre-audit N1 : la légende entre quand la caméra est arrêtée
    T["ticket_pose"] = round(C - 0.35, 2)
    T["carte"] = round(C - 0.1, 2)
    T["numero"] = round(T["carte"] + POSE + 0.03, 2)
    T["pas"] = 0.045
    T["prenom"] = round(T["numero"] + 14 * T["pas"] + 0.1, 2)
    T["pas_prenom"] = 0.06
    fin_prenom = T["prenom"] + len(F["prenom"]) * T["pas_prenom"]
    T["ticket"] = round(fin_prenom, 2)
    T["pleine"] = round(fin_prenom + 0.12, 2)
    T["presse"] = round(T["pleine"] + 0.2, 2)
    T["note"] = round(T["presse"] + 0.15, 2)
    T["carte_reprise"] = round(T["note"] + 0.2 + 1.2, 2)        # la ligne agrandie se pose en 0,3 s, lisible 1,2 s
    T["caisse_sortie"] = round(T["carte_reprise"] - 0.05, 2)
    r(T["caisse_legende"] + revele(mots_de(c1)), "« " + c1 + " " + c2 + " »", round(T["caisse_sortie"] - T["caisse_legende"] - 0.9, 2), f"≥ 0,25 × {nc} + 0,6 = {lisible(nc)}")
    r(T["note"] + 0.3, "« C’est noté : le SMS partira aujourd’hui à 12:42. » (ligne de la vraie capture à ≈ 36 px)", 1.2, "1,2 s")
    # 6 · le SMS
    s1, s2 = F["sms_legende"]
    ns = mots_de(s1, s2)
    T["sms_legende"] = round(T["caisse_sortie"] + SORT, 2)
    T["tel"] = round(T["carte_reprise"] + 0.25, 2)
    T["bulle"] = round(T["tel"] + 0.65, 2)
    # 13/12 (coordinateur, toute la série) : le doigt entre en mouvement dès + 0,8 s, appuie à + 1,7 s
    T["doigt"] = round(T["bulle"] + 0.8, 2)
    T["toucher"] = round(T["bulle"] + 1.7, 2)
    T["etoiles"] = round(T["toucher"] + 0.8, 2)
    T["sms_sortie"] = round(T["etoiles"] + 0.25 + 0.7, 2)
    r(T["sms_legende"] + revele(mots_de(s1)) + 0.3, "« " + s1 + " " + s2 + " »", round(T["sms_sortie"] - T["sms_legende"] - 1.0, 2), f"≥ 0,25 × {ns} + 0,6 = {lisible(ns)}")
    r(T["bulle"], "SMS reçu ; le doigt entre en mouvement à + 0,8 s (lente poussée vers la bulle), appuie à + 1,7 s, la page s'ouvre 0,1 s après", 1.7, "appui + 1,6 à 1,8 s, page < 0,15 s")
    r(T["etoiles"], "appui sur la 5e étoile, cascade, « Publier »", 0.85, "cascade 0,2 s + tenue 0,6 s")
    r(T["tel"], "scène iPhone entière", round(T["sms_sortie"] + 0.54 - T["tel"], 2), "5 à 6 s")
    # 7 · le compteur
    T["resultat_legende"] = round(T["sms_sortie"] + SORT, 2)
    T["fiche"] = round(T["sms_sortie"] + 0.3, 2)   # contre-audit D4 : elle entre par la gauche, le téléphone parti
    T["compte"] = round(T["fiche"] + POSE + 0.05, 2)
    T["fin_compte"] = round(T["compte"] + 1.8, 2)
    T["resultat_sortie"] = round(T["fin_compte"] + 1.5, 2)
    T["reprise"] = round(T["resultat_sortie"], 2)
    r(T["compte"], f"compteur {F['avis']} → {F['fin_avis']}", 1.8, "1,5 à 2 s, accélère puis ralentit")
    r(T["fin_compte"], f"« {F['fin_avis']} avis. » + « En 2 mois : » (les étoiles saluent le dernier avis)", 1.6, "1,6 s")
    # 8 · la fin : le wordmark arrive quand la fiche a quitté l'écran (elle ne le traverse plus)
    W = round(T["reprise"] + LEVE + PART + 0.03, 2)   # contre-audit N5 : le wordmark s'allume quand la fiche a quitté l'écran
    T.update(halo=W - 0.1, mot=W, sous=W + 0.1, cta=W + 0.18, site=W + 0.25)
    T["duree"] = math.floor((W + 0.25 + 0.3 + 2.45) * 10) / 10   # contre-audit N3 : fin raccourcie, ≤ 27,0 s
    r(W + 0.55, "fin : wordmark, Réputation, prix, adresse (le halo respire : jamais figé)", round(T["duree"] - W - 0.55, 2), "2,5 s lisibles")
    T["P"], T["C"] = round(P, 2), round(C, 2)
    T["contacts"] = dict(fiche_b=contact_b, carte_app=round(T["carte"] + POSE, 3), fiche_retour=round(T["fiche"] + POSE, 3),
                         ticket=round(T["ticket_pose"] + POSE, 3))
    T["pose"], T["leve"], T["part"] = POSE, LEVE, PART
    # compteur : un avis par image au plus, instants lent-rapide-lent ; la note change quand l'arrondi bascule
    n = F["fin_avis"] - F["avis"]
    tics = []
    for k in range(1, n + 1):
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mi = (lo + hi) / 2
            lo, hi = (mi, hi) if -(math.cos(math.pi * mi) - 1) / 2 < k / n else (lo, mi)
        i = round((T["compte"] + 1.8 * hi) * 30)
        if tics and i <= round(tics[-1] * 30):
            i = round(tics[-1] * 30) + 1
        tics.append(round(i / 30, 4))
    T["tics"] = tics
    notes = [note_arrondie((F["note"] * F["avis"] + 5 * k) / (F["avis"] + k)) for k in range(0, n + 1)]
    T["notes"] = notes
    return T, regles


# ── gabarits communs (repris de outils/fabriquer.py, version auditée) ────────────────────────────────────────────────
def etoiles(note, id_=None, taille=44):
    out = []
    for k in range(5):
        part = max(0.0, min(1.0, note - k))
        fond = f'<path d="{IA.ETOILE}" fill="#E4DCCD"/>' if part < 1 else ""
        cid = f"et-{id_ or 'x'}-{int(note * 10)}-{k}"
        clip = (f'<clipPath id="{cid}"><rect id="{cid}-r" x="0" y="0" width="{5.4 + 89.2 * part:.1f}" height="100"/></clipPath>'
                if 0 < part < 1 or (id_ and k == 4) else "")
        plein = (f'<path d="{IA.ETOILE}" fill="#EFA424"{f" clip-path=\"url(#{cid})\"" if clip else ""}/>' if part > 0 else "")
        if id_ and k == 4 and part >= 1:
            fond = f'<path d="{IA.ETOILE}" fill="#E4DCCD"/>'
        out.append(f'<svg class="et" viewBox="0 0 100 100" width="{taille}" height="{taille}">{clip}{fond}{plein}</svg>')
    return "".join(out)


def fiche(id_, nom, note, l1, l2, i1=False, compteur=None):
    l1h = f'<em>{l1}</em>' if i1 else l1
    if compteur:
        notes, debut, fin = compteur
        vues = sorted(set(notes), key=notes.index)
        l1h = '<span class="cpt"><span class="cpt-notes">' + "".join(
            f'<span>{f"{v:.1f}".replace(".", ",")} étoiles.</span>' for v in vues) + '</span></span>'
        l2 = '<span class="cpt"><span class="cpt-bande">' + "".join(f"<span>{k} avis.</span>" for k in range(debut, fin + 1)) + '</span></span>'
    return f"""<div class="obj fiche" id="{id_}">
      <div class="f-tete"><span class="f-nom">{nom}</span><span class="f-et">{etoiles(note, id_ if compteur else None)}</span></div>
      <p class="f-l serif">{l1h}</p>
      <p class="f-l serif">{l2}</p>
    </div>"""


def ticket(F):
    if F["ticket"] is None:
        return O.cles("ticket", style="left:540px;top:3200px")
    a, b = F["ticket"]
    return f'<div class="obj" id="ticket" style="left:520px;top:3200px"><div class="t-papier"><p class="t-nom">{a}</p><p>{b}</p></div></div>'


CSS = (ICI / "outils" / "fabriquer.py").read_text().split('CSS = r"""', 1)[1].split('"""', 1)[0]


def mots(t, cls):
    return " ".join(f'<span class="m" data-layout-allow-overflow><span class="w {cls}">{w}</span></span>' for w in t.split(" "))


def situ(id_, l1, l2=None):
    em = f' <em>{mots(l2, "s2")}</em>' if l2 else ""
    return f'<p class="situ serif" id="{id_}"><span class="l1">{mots(l1, "s1")}</span>{em}</p>'


def iphone(F, T):
    css = (IA.CSS.replace("__HAUT__", str(TEL_HAUT)).replace("__K__", str(K)).replace("__GAUCHE__", str(TEL_GAUCHE))
           .replace("__KFR__", f"{K:g}".replace(".", ",")))
    html = (IA.HTML.replace("__DEBUT__", f"{T['tel'] - 0.05:g}").replace("__DUREE__", f"{round(T['sms_sortie'] + 0.6 - T['tel'] + 0.05, 2):g}")
            .replace("__PISTE__", "9"))
    sms = f"Bonjour {F['prenom']}, merci pour votre {F['merci']}. Votre avis compte beaucoup pour {F['nom']} : "
    for a, b in [("Bonjour Claire, merci pour votre visite. Votre avis compte beaucoup pour l'Institut Camélia : ", sms),
                 ("https://vokio.fr/a/k7Qm2Xe", f"https://vokio.fr/a/{F['lien']}"),
                 ('<p id="w-titre">Institut Camélia</p>', f'<p id="w-titre">{F["nom"]}</p>'),
                 ('<span id="w-avatar">C</span><p id="w-nom">Claire Morel</p>',
                  f'<span id="w-avatar">{F["prenom"][0]}</span><p id="w-nom">{F["prenom"]} {F["famille"]}</p>')]:
        assert html.count(a) == 1, a
        html = html.replace(a, b)
    tel = {"tel": T["tel"], "bulle": T["bulle"], "toucher": T["toucher"], "etoiles": T["etoiles"], "sortie": T["sms_sortie"]}
    js = (IA.JS.replace("__TEL__", str(tel).replace("'", "")).replace("__K__", str(K)).replace("__HORS__", "1450")
          .replace("__OMBRE__", f"{2 * K:g}").replace("__MENTION__", IA.MENTION))
    entree = 'tl.fromTo("#tel", { y: 1450 }, { y: 0, duration: 0.75, ease: "power3.out" }, TEL.tel);'
    sortie = 'tl.to("#tel", { y: 1450, duration: 0.45, ease: "power2.in" }, TEL.sortie);'
    js = js.replace(entree, """tl.set("#tel", { x: 150, y: 1150, rotation: 7, scale: 1.05, "--ox": 14, "--oy": 34, "--ob": 40, "--oa": 0.14 }, 0);
  tl.fromTo("#tel", { x: 150, y: 1150, rotation: 7, scale: 1.05 }, { x: 0, y: 0, rotation: 0, scale: 1, duration: 0.55, ease: "back.out(1.15)" }, TEL.tel);
  tl.fromTo("#tel", { "--ox": 14, "--oy": 34, "--ob": 40, "--oa": 0.14 }, { "--ox": 3, "--oy": 6, "--ob": 10, "--oa": 0.26, duration: 0.55, ease: "power2.in" }, TEL.tel);
  tl.fromTo("#tel", { scale: 0.992 }, { scale: 1, duration: 0.14, ease: "power1.out", immediateRender: false }, TEL.tel + 0.55);""")
    js = js.replace(sortie, """tl.fromTo("#tel", { scale: 1.025, "--ox": 3, "--oy": 6, "--ob": 10, "--oa": 0.26 }, { scale: 1.035, "--ox": 12, "--oy": 30, "--ob": 36, "--oa": 0.15, duration: 0.14, ease: "power2.out", immediateRender: false }, TEL.sortie);
  tl.fromTo("#tel", { x: 0, y: 0, rotation: 0 }, { x: 90, y: 1450, rotation: 5, duration: 0.42, ease: "power3.in", immediateRender: false }, TEL.sortie + 0.12);""")
    # toucher du lien (13/12 : le doigt part dès la bulle + 0,8 s et appuie à + 1,7 s) : l'ombre du doigt arrive
    # d'en bas à droite, large et pâle, se resserre et se pose sur le lien ; le texte reste lisible pendant l'approche
    a = 'tl.fromTo("#doigt-lien", { opacity: 0, scale: 0.55 }, { opacity: 1, scale: 1, duration: 0.12, ease: "power2.out" }, tt - 0.03);'
    assert js.count(a) == 1
    js = js.replace(a, 'tl.set("#doigt-lien", { opacity: 0 }, 0);\n'
                    '  tl.fromTo("#doigt-lien", { opacity: 0 }, { opacity: 0.7, duration: 0.12, immediateRender: false }, tt - 0.9);\n'
                    '  tl.fromTo("#doigt-lien", { scale: 1.9, x: 150, y: 210 }, { scale: 1, x: 0, y: 0, duration: 0.85, ease: "power1.inOut", immediateRender: false }, tt - 0.9);\n'
                    '  tl.fromTo("#doigt-lien", { opacity: 0.7 }, { opacity: 1, duration: 0.3, immediateRender: false }, tt - 0.35);\n'
                    '  // contre-audit N4 : de la bulle à l\'appui, l\'iPhone s\'approche lentement (jamais d\'écran figé)\n'
                    '  tl.fromTo("#tel", { scale: 1 }, { scale: 1.025, duration: tt - TEL.bulle + 0.1, ease: "sine.inOut", immediateRender: false }, TEL.bulle);\n'
                    '  tl.fromTo("#doigt-lien", { scale: 1 }, { scale: 0.84, duration: 0.08, ease: "power2.out", immediateRender: false }, tt);   // l\'appui : le doigt s\'enfonce')
    # la page d'avis s'ouvre 0,1 s après l'appui (audit : le doigt restait posé 0,9 s sans effet)
    assert js.count("const to = tt + 0.3;") == 1
    js = js.replace("const to = tt + 0.3;", "const to = tt + 0.1;")
    i = js.index('  tl.set("#doigt-etoiles", { x: 0 }, 0);')
    j = js.index("\n", js.index('tl.fromTo("#w-publier"')) + 1
    js = js[:i] + """  tl.set("#doigt-etoiles", { x: PAS_ETOILE * 4 }, 0);
  tl.set(".pleine", { scale: 0, opacity: 0, transformOrigin: "50% 55%" }, 0);
  tl.fromTo("#doigt-etoiles", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.18, ease: "power2.out" }, te - 0.18);
  for (let k = 0; k < 5; k++)
    tl.fromTo("#we" + k, { scale: 0.55, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.2, ease: "back.out(2.2)", immediateRender: false }, te + 0.05 * k);
  tl.to("#doigt-etoiles", { opacity: 0, scale: 1.15, duration: 0.2, ease: "power1.in" }, te + 0.15);
  tl.fromTo("#w-publier", { backgroundColor: "#E3E3E3", color: "#9A9A9A" }, { backgroundColor: "#0B57D0", color: "#FFFFFF", duration: 0.2, ease: "power1.out" }, te + 0.25);
""" + js[j:]
    return css, html, js


def decor(F, n, y):
    objs = O.POSTES[F["poste"]]["decor"](n)
    return "".join(o.replace("{Y0}", str(y)).replace("{Y1}", str(y - 50)).replace("{Y2}", str(y + 20)) for o in objs)


def page(F, T):
    css_tel, html_tel, js_tel = iphone(F, T)
    d = T["duree"]
    fond, tuile = COMPTOIRS[F["comptoir"]]
    P = O.POSTES[F["poste"]]
    nb_etats = 15 + len(F["prenom"]) + 3
    css = (CSS.replace('#fond{background:#F4F1E8 url("assets/textures/comptoir.png")', f'#fond{{background:{fond} url("assets/textures/{tuile}")')
           .replace("html,body{width:1080px;height:1920px;overflow:hidden;background:#F4F1E8}", f"html,body{{width:1080px;height:1920px;overflow:hidden;background:{fond}}}")
           .replace("#root{position:relative;width:100%;height:100%;overflow:hidden;background:#F4F1E8;", f"#root{{position:relative;width:100%;height:100%;overflow:hidden;background:{fond};"))
    css = css.replace(".situ{position:absolute;left:100px;right:140px;top:285px;", ".situ{position:absolute;left:120px;right:130px;top:285px;")
    css += """
#note{position:absolute;left:152px;top:1128px;width:775px;height:77px;border-radius:24px;overflow:hidden;
      border:2px solid rgba(38,32,25,.10);background:#F4F1E8}
#note img{display:block;width:775px;height:77px}
.cpt-notes{display:flex;flex-direction:column}.cpt-notes span{display:block;height:104px;line-height:104px}
.decor{pointer-events:none}
#ticket{left:520px}
"""
    c = F["concurrent"]
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Vokio Réputation · Nature morte · {F['metier']}</title>
<!-- Fabriqué par outils/serie.py {F['metier']} (12/12/2026) : NE PAS éditer à la main. Établissements fictifs. -->
<script src="assets/gsap.min.js"></script>
<style>{css}{css_tel}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
  <pattern id="tex-papier" patternUnits="userSpaceOnUse" width="512" height="512"><image href="assets/textures/papier.png" width="512" height="512"/></pattern>
</defs></svg>
<div id="root" data-composition-id="main" data-start="0" data-duration="{d}" data-width="1080" data-height="1920">
  <section id="s-fond" class="scene clip" data-start="0" data-duration="{d}" data-track-index="2"><div id="fond"></div></section>
  <section id="s-mention" class="scene clip" data-start="0" data-duration="{d}" data-track-index="8">
    <p id="mention">Établissements fictifs</p>
  </section>
  <section id="s-table" class="scene clip" data-start="0" data-duration="{d}" data-track-index="0">
    <div id="table">
      {decor(F, 1, 1320)}
      {fiche("fiche-a", F["nom"], F["note"], F["accroche"][0], F["accroche"][1])}
      {fiche("fiche-b", c["nom"], c["note"], c["etiquette"], c["ligne"], i1=True)}
      {P["html"]}
      {ticket(F)}
      <div class="obj" id="form"><img id="planche" src="assets/captures/saisie-planche-{F['metier']}.png" alt=""></div>
      <div class="obj" id="note"><img src="assets/captures/note-ligne.png" alt=""></div>
      {fiche("fiche-a2", F["nom"], F["note"], "", "", compteur=(T["notes"], F["avis"], F["fin_avis"]))}
    </div>
  </section>
  <section id="s-legendes" class="scene clip" data-start="0" data-duration="{d}" data-track-index="1">
    {situ("situ-devinez", "Devinez qui on choisit.")}
    {situ("situ-ravies", *F["clients"])}
    {situ("situ-caisse", *F["caisse"])}
    {situ("situ-sms", *F["sms_legende"])}
    {situ("situ-resultat", f"En 2 mois{NB}:")}
  </section>
  <section id="s-fin" class="scene clip" data-start="{T['halo'] - 0.05:g}" data-duration="{round(d - T['halo'] + 0.05, 2):g}" data-track-index="6">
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
  // les lignes des fiches s'ajustent à leur largeur (« Le garage d’à côté : » est plus long que « La voisine : »)
  document.querySelectorAll(".f-l").forEach(p => {{ let f = 104; while (p.scrollWidth > p.clientWidth + 1 && f > 60) {{ f -= 2; p.style.fontSize = f + "px"; }} }});
  const M = {json.dumps(T)};
  const A = M.A, B = M.B, P0 = M.P;
  const tl = gsap.timeline({{ paused: true }});
  const P3o = "power3.out", P3i = "power3.in";
  const PAS = 1 / 15;
  const apas = (nom, d) => {{ const e = gsap.parseEase(nom); return p => (p >= 1 ? 1 : p <= 0 ? 0 : e(Math.min(1, Math.floor(p * d / PAS + 1e-6) * PAS / d))); }};
  const POSE = {{ "--ox": 3, "--oy": 5, "--ob": 6, "--oa": 0.22 }};
  const TENU = {{ "--ox": 12, "--oy": 30, "--ob": 34, "--oa": 0.13 }};
  const pose = (sel, t, dx, dy, r, dr) => {{
    const D = M.pose;
    tl.set(sel, {{ autoAlpha: 0 }}, 0);
    tl.set(sel, {{ autoAlpha: 1 }}, t);
    // 13/12 (audit) : le trajet est à 30 i/s (power3.out, sans téléportation) ; seuls les petits gestes restent à pas
    tl.fromTo(sel, {{ x: dx, y: dy, rotation: r + dr }}, {{ x: 0, y: 0, rotation: r, duration: D, ease: "power3.out", immediateRender: false }}, t);
    tl.fromTo(sel, {{ scale: 1.05 }}, {{ scale: 1, duration: D, ease: "power2.in", immediateRender: false }}, t);
    tl.fromTo(sel, {{ ...TENU }}, {{ ...POSE, duration: D, ease: "power2.in", immediateRender: false }}, t);
    tl.fromTo(sel, {{ scale: 0.988 }}, {{ scale: 1, duration: 2 * PAS, ease: apas("power1.out", 2 * PAS), immediateRender: false }}, t + D);
  }};
  const reprend = (sel, t, dx, dy, r, dr) => {{
    const L = M.leve, Ar = M.part;
    tl.fromTo(sel, {{ scale: 1, ...POSE }}, {{ scale: 1.04, ...TENU, duration: L, ease: apas("power2.out", L), immediateRender: false }}, t);
    tl.fromTo(sel, {{ x: 0, y: 0, rotation: r }}, {{ x: dx, y: dy, rotation: r + dr, duration: Ar, ease: "power2.in", immediateRender: false }}, t + L);
    tl.set(sel, {{ autoAlpha: 0 }}, t + L + Ar);
  }};
  const entre = (id, t, t2) => {{
    tl.fromTo("#" + id + " .s1", {{ yPercent: 160, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: 0.6, ease: P3o, stagger: 0.06, immediateRender: false }}, t);
    if (document.getElementById(id).querySelector(".s2"))
      tl.fromTo("#" + id + " .s2", {{ yPercent: 160, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: 0.6, ease: P3o, stagger: 0.06, immediateRender: false }}, t2 === undefined ? t + 0.2 : t2);
  }};
  const sort = (sel, t) => tl.fromTo(sel, {{ y: 0, opacity: 1 }}, {{ y: -50, opacity: 0, duration: 0.3, ease: P3i, stagger: 0.04, immediateRender: false }}, t);
  document.querySelectorAll(".situ .w").forEach(w => gsap.set(w, {{ yPercent: 160, opacity: 0 }}));

  // 1 · accroche, 2 · concurrent, 3 · « Devinez qui on choisit. » (sa fiche est emportée vers la droite)
  tl.set("#fiche-a", {{ rotation: -1.2 }}, 0);
  // contre-audit N7 : la fiche du concurrent part de sous le cadre (hors champ) et monte sans saut (power2.inOut)
  tl.set("#fiche-b", {{ autoAlpha: 0 }}, 0);
  tl.set("#fiche-b", {{ autoAlpha: 1 }}, M.b);
  tl.fromTo("#fiche-b", {{ x: 40, y: 1150, rotation: 6, scale: 1.05, ...TENU }}, {{ x: 0, y: 0, rotation: 1.4, scale: 1, ...POSE, duration: M.pose, ease: "power2.inOut", immediateRender: false }}, M.b);
  entre("situ-devinez", M.devinez);
  // c'est la fiche du concurrent qu'on choisit : elle est soulevée et vient se poser par-dessus la nôtre
  tl.fromTo("#fiche-b", {{ scale: 1, ...POSE }}, {{ scale: 1.04, ...TENU, duration: M.leve, ease: apas("power2.out", M.leve), immediateRender: false }}, M.b_reprise);
  tl.fromTo("#fiche-b", {{ y: 0, rotation: 1.4 }}, {{ y: -420, rotation: -2.5, duration: 0.5, ease: "power3.inOut", immediateRender: false }}, M.b_reprise + M.leve);
  tl.fromTo("#fiche-b", {{ scale: 1.04, ...TENU }}, {{ scale: 1.01, "--ox": 6, "--oy": 12, "--ob": 16, "--oa": 0.2, duration: 0.3, ease: "power2.out", immediateRender: false }}, M.b_reprise + M.leve + 0.5);
  sort("#situ-devinez", M.devinez_sortie);
  const pan = (t, d, y0, y1) => tl.fromTo(["#fond", "#table"], {{ y: y0 }}, {{ y: y1, duration: d, ease: "power3.inOut", immediateRender: false }}, t);
  tl.set(["#fond", "#table"], {{ y: 0 }}, 0);
  pan(M.pan1, {PAN}, 0, -1600);
  // 4 · le poste du métier
  entre("situ-ravies", M.ravies, M.oublient);
{P["js"]}
  sort("#situ-ravies", M.poste_legende_sortie);
  pan(M.pan2, {PAN}, -1600, -3200);
  // 5 · la caisse : le ticket (ou les clés) posé par la droite, la carte de l'app posée, numéro, prénom, envoi
  entre("situ-caisse", M.caisse_legende);
  {{
    const t = M.ticket_pose, D = M.pose;
    tl.set("#ticket", {{ autoAlpha: 0, y: 1110 }}, 0);
    tl.set("#ticket", {{ autoAlpha: 1 }}, t);
    tl.fromTo("#ticket", {{ x: 560, rotation: 6, scale: 1.05, ...TENU }}, {{ x: 0, rotation: -3, scale: 1, ...POSE, duration: D, ease: "power3.out", immediateRender: false }}, t);
    tl.fromTo("#ticket", {{ x: 0, y: 1110, rotation: -3 }}, {{ x: 700, y: 1150, rotation: 6, duration: 0.4, ease: "power2.in", immediateRender: false }}, M.ticket);
    tl.set("#ticket", {{ autoAlpha: 0 }}, M.ticket + 0.4);
  }}
  gsap.set("#form", {{ y: 520, scale: 0.78 }});
  {{
    const D = M.pose, t = M.carte;
    tl.set("#form", {{ autoAlpha: 0 }}, 0);
    tl.set("#form", {{ autoAlpha: 1 }}, t);
    tl.fromTo("#form", {{ x: -140, y: 520 + 700, rotation: -5 }}, {{ x: 0, y: 520, rotation: 0, duration: D, ease: "power3.out", immediateRender: false }}, t);
    tl.fromTo("#form", {{ scale: 0.78 * 1.05, ...TENU }}, {{ scale: 0.78, ...POSE, duration: D, ease: "power2.in", immediateRender: false }}, t);
  }}
  const H = 858, NP = {len(F["prenom"])};
  const montre = (k, t) => tl.set("#planche", {{ y: -H * k }}, t);
  tl.set("#planche", {{ y: 0 }}, 0);
  for (let n = 1; n <= 14; n++) montre(n, M.numero + M.pas * (n - 1));
  for (let n = 1; n <= NP; n++) montre(14 + n, M.prenom + M.pas_prenom * (n - 1));
  montre(15 + NP, M.pleine);
  montre(16 + NP, M.presse);
  montre(17 + NP, M.note);
  tl.set("#form", {{ height: 777 }}, 0);
  tl.set("#form", {{ height: 735 }}, M.note);   // la petite ligne de la capture reste sous le bord : seule la grande se lit
  // « C’est noté » : la ligne de la VRAIE capture, recadrée au pixel, vient sous la carte à son échelle (≈ 36 px) ;
  // la carte ne zoome pas et garde sa hauteur (sa propre petite ligne reste cachée sous le bord)
  tl.set("#note", {{ autoAlpha: 0, y: 3200 }}, 0);
  tl.fromTo("#note", {{ autoAlpha: 0, y: 3200 + 24 }}, {{ autoAlpha: 1, y: 3200, duration: 0.3, ease: P3o, immediateRender: false }}, M.note + 0.02);
  {{
    const t = M.carte_reprise, L = M.leve, Ar = M.part;
    tl.fromTo("#form", {{ scale: 0.78, ...POSE }}, {{ scale: 0.78 * 1.04, ...TENU, duration: L, ease: "power2.out", immediateRender: false }}, t);
    tl.fromTo("#form", {{ x: 0, y: 520, rotation: 0 }}, {{ x: -900, y: 520 + 180, rotation: -8, duration: Ar, ease: "power2.in", immediateRender: false }}, t + L);
    tl.set("#form", {{ autoAlpha: 0 }}, t + L + Ar);
    tl.fromTo("#note", {{ x: 0, y: 3200, rotation: 0 }}, {{ x: -900, y: 3200 + 180, rotation: -8, duration: Ar, ease: "power2.in", immediateRender: false }}, t + L);
    tl.set("#note", {{ autoAlpha: 0 }}, t + L + Ar);
  }}
  sort("#situ-caisse", M.caisse_sortie);
  // 6 · le SMS
  entre("situ-sms", M.sms_legende);
  sort("#situ-sms", M.sms_sortie);
  // 7 · le compteur ; la note de la fiche bascule quand l'arrondi change (les nouveaux avis sont des 5 étoiles)
  entre("situ-resultat", M.resultat_legende);
  pose("#fiche-a2", M.fiche, -1000, 60, -1.2, -6);   // par la gauche : rien ne dépasse derrière l'iPhone qui sort
  tl.set(".cpt-bande", {{ y: 0 }}, 0);
  tl.set(".cpt-notes", {{ y: 0 }}, 0);
  const vues = [...new Set(M.notes)];
  M.tics.forEach((t, k) => {{
    tl.set(".cpt-bande", {{ y: -104 * (k + 1) }}, t - 0.005);
    if (M.notes[k + 1] !== M.notes[k]) {{
      tl.set(".cpt-notes", {{ y: -104 * vues.indexOf(M.notes[k + 1]) }}, t - 0.005);
      const r = document.getElementById("et-fiche-a2-" + Math.round({F["note"]} * 10) + "-4-r");
      if (r) tl.set(r, {{ attr: {{ width: 5.4 + 89.2 * Math.min(1, Math.max(0, M.notes[k + 1] - 4)) }} }}, t - 0.005);
    }}
  }});
  tl.fromTo("#fiche-a2 .f-et .et", {{ scale: 1 }}, {{ scale: 1.18, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, stagger: 0.05, transformOrigin: "50% 50%", immediateRender: false }}, M.fin_compte + 0.55);
  sort("#situ-resultat", M.resultat_sortie);
  reprend("#fiche-a2", M.reprise, 60, 1450, -1.2, 5);
  // 8 · la fin
  tl.fromTo("#halo", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "sine.out" }}, M.halo);
  tl.fromTo("#halo", {{ scale: 1 }}, {{ scale: 1.06, duration: M.duree - M.halo - 0.6, ease: "sine.inOut", immediateRender: false }}, M.halo + 0.6);
  // la carte de fin s'approche très lentement (2 %) : jamais d'image figée, le texte reste lisible
  tl.fromTo("#fin", {{ scale: 1 }}, {{ scale: 1.025, duration: M.duree - M.site, ease: "none", transformOrigin: "50% 40%", immediateRender: false }}, M.site);
  tl.fromTo("#mot", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: P3o }}, M.mot);
  tl.fromTo("#mot-pt", {{ scale: 1 }}, {{ scale: 1.35, duration: 0.16, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, M.mot + 0.3);
  tl.fromTo("#sous .r", {{ yPercent: 160 }}, {{ yPercent: 0, duration: 0.5, ease: P3o }}, M.sous);
  tl.fromTo("#cta", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: P3o }}, M.cta);
  tl.fromTo("#site", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, M.site);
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


def assets(F, dst):
    src = ICI / "assets"
    for sous in ("fonts", "textures", "captures"):
        (dst / "assets" / sous).mkdir(parents=True, exist_ok=True)
    for f in (src / "fonts").iterdir():
        shutil.copy2(f, dst / "assets" / "fonts" / f.name)
    for t in ("papier.png", COMPTOIRS[F["comptoir"]][1]):
        shutil.copy2(src / "textures" / t, dst / "assets" / "textures" / t)
    shutil.copy2(src / "captures" / "note-ligne.png", dst / "assets" / "captures" / "note-ligne.png")
    p = f"saisie-planche-{F['metier']}.png"
    shutil.copy2(src / "captures" / p, dst / "assets" / "captures" / p)
    shutil.copy2(src / "gsap.min.js", dst / "assets" / "gsap.min.js")


def ecrire(metier):
    F = json.loads((ICI / "metiers" / f"{metier}.json").read_text())
    T, regles = minutage(F)
    dst = ICI / "films" / metier
    dst.mkdir(parents=True, exist_ok=True)
    assets(F, dst)
    (dst / "index.html").write_text(page(F, T))
    (dst / "minutage.json").write_text(json.dumps(T, ensure_ascii=False, indent=1))
    lignes = [f"# Minutage · nature morte · {metier} ({str(T['duree']).replace('.', ',')} s)", "",
              "Calculé par `outils/serie.py` avec la grille de rythme du brief (avant rendu). Mesures réelles : `CONTROLE-" + metier + ".md`.", "",
              "| Instant | Ce qui entre | Durée lisible prévue | Règle |", "|---|---|---|---|"]
    for t, quoi, du, regle in regles:
        fr = lambda x: f"{x:.2f}".replace(".", ",")
        lignes.append(f"| {fr(t)} s | {quoi} | {fr(du)} s | {regle} |")
    (ICI / f"minutage-{metier}.md").write_text("\n".join(lignes) + "\n")
    print(metier, "→", dst / "index.html", T["duree"], "s")
    return T


if __name__ == "__main__":
    for m in sys.argv[1:]:
        ecrire(m)
