#!/usr/bin/env python3
"""Bibliothèque d'objets de papier découpé, vus exactement de dessus, par métier (série du 12/12/2026).

Chaque objet est un SVG en aplats (couches avec une ombre d'épaisseur de papier, classe `c`), recouvert de la même tuile
de papier (`url(#tex-papier)`, multiplication). Règles : un objet n'est gardé que s'il est reconnaissable seul et en grand
(planche de contrôle `outils/serie.py --objets`) ; aucun objet ne forme un visage ; aucune main.

POSTES[metier] décrit le plan 4 (« Vos clients sont ravis… ») : deux objets qui comptent (au plus trois éléments avec la
légende), un geste A pendant la 1re ligne (la séance), un geste B pendant la 2e (la fin de la séance), leurs sons, et le
décor fixe des plans de fiches (jamais animé, sous la zone du message).
"""


def tex(sil):
    return f'<use href="#{sil}" fill="url(#tex-papier)" style="mix-blend-mode:multiply"/>'


def objet(id_, w, h, corps, sil=None, decor=False, style="", echelle=1.0):
    t = tex(sil) if sil else ""
    cls = "obj decor" if decor else "obj"
    return (f'<div class="{cls}" id="{id_}" style="{style}"><svg viewBox="0 0 {w} {h}" width="{w * echelle:g}" height="{h * echelle:g}">'
            f'{corps}{t}</svg></div>')


# ── onglerie ─────────────────────────────────────────────────────────────────────────────────────────────────────────
VERNIS = ["#E9CBB8", "#F3A6B0", "#E0465A", "#8E1F33", "#E5701F", "#B7A2DA", "#2B2523"]
ANGLES = [-54, -36, -18, 0, 18, 36, 54]


def flacon(id_="flacon", vernis="#E5701F", style=""):
    return objet(id_, 120, 290, f'''<defs><path id="sil-{id_}" d="M36 0h48a10 10 0 0 1 10 10v140h-8v12h-52v-12h-8V10A10 10 0 0 1 36 0z M28 160h64a22 22 0 0 1 22 22v82a22 22 0 0 1-22 22H28a22 22 0 0 1-22-22v-82a22 22 0 0 1 22-22z"/></defs>
      <rect class="c" x="6" y="160" width="108" height="126" rx="22" fill="#EFE8DC"/>
      <rect class="c" x="17" y="171" width="86" height="104" rx="14" fill="{vernis}"/>
      <rect class="c" x="25" y="182" width="9" height="74" rx="4.5" fill="#FFFFFF" opacity=".45"/>
      <rect class="c" x="36" y="146" width="48" height="18" rx="3" fill="#E9E2D6"/>
      <rect class="c" x="26" y="0" width="68" height="150" rx="10" fill="#262019"/>
      <rect class="c" x="35" y="10" width="9" height="128" rx="4.5" fill="#4A4239"/>''', sil=f"sil-{id_}", style=style)


def nuancier(id_="nuancier", style=""):
    caps = []
    for k, c in enumerate(VERNIS):
        caps.append(f'''<g id="cap{k}"><g id="cap{k}-in">
        <rect class="c" x="314" y="214" width="12" height="262" rx="6" fill="#F4EFE6"/>
        <path class="c" d="M289 222V150C289 104 305 78 320 78S351 104 351 150V222Q320 230 289 222Z" fill="{c}"/>
        <path d="M299 196V150C299 120 306 100 313 92" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="7" fill="none" stroke-linecap="round"/>
      </g></g>''')
    return objet(id_, 640, 520, "".join(caps) + '<circle class="c" cx="320" cy="470" r="24" fill="none" stroke="#B9B2A6" stroke-width="10"/>', style=style)


def lime(id_, style=""):
    return objet(id_, 620, 70, f'''<defs><rect id="sil-{id_}" x="0" y="0" width="620" height="70" rx="35"/></defs>
      <use href="#sil-{id_}" fill="#B8A69C"/><rect class="c" x="6" y="6" width="608" height="58" rx="29" fill="#C7B6AC"/>''',
                 sil=f"sil-{id_}", decor=True, style=style)


def coton(id_, style=""):
    return objet(id_, 194, 194, f'''<defs><pattern id="pique-{id_}" patternUnits="userSpaceOnUse" width="15" height="15"><circle cx="7.5" cy="7.5" r="2.3" fill="#E7E1D6"/></pattern>
      <clipPath id="clip-{id_}"><circle cx="97" cy="97" r="86"/></clipPath></defs>
      <circle cx="97" cy="97" r="97" fill="#FFFFFF"/><rect width="194" height="194" fill="url(#pique-{id_})" clip-path="url(#clip-{id_})"/>''',
                 decor=True, style=style)


# ── institut ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def galets(id_="galets", style="", echelle=1.0):
    # trois pierres chaudes de soin, posées en ligne et qui se chevauchent (formes un peu irrégulières, lisses)
    return objet(id_, 420, 260, f'''<defs><path id="sil-{id_}" d="M30 170c0-50 50-80 110-76c50 4 90 36 86 80c-4 46-56 70-110 66c-52-4-86-30-86-70z"/></defs>
      <path class="c" d="M30 170c0-50 50-80 110-76c50 4 90 36 86 80c-4 46-56 70-110 66c-52-4-86-30-86-70z" fill="#4B4743"/>
      <path class="c" d="M150 120c4-46 52-72 104-68c52 4 84 36 80 76c-4 40-50 62-100 58c-50-4-88-26-84-66z" fill="#5E5A55"/>
      <path class="c" d="M282 88c6-36 40-56 78-52c36 4 56 28 52 58c-4 30-36 48-72 44c-36-4-62-22-58-50z" fill="#6E6A64"/>
      <path d="M200 76q30-14 64-6" stroke="#85807A" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>
      <path d="M70 124q30-16 66-10" stroke="#6A655F" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>''',
                 sil=f"sil-{id_}", style=style, echelle=echelle)


def bougie(id_="bougie", style="", echelle=1.0):
    # pot de bougie vu de dessus : bord du pot, cire, mèche ; flamme vue d'en haut = point chaud et halo (papier calque)
    return objet(id_, 280, 280, f'''<defs><circle id="sil-{id_}" cx="140" cy="140" r="124"/></defs>
      <circle class="c" cx="140" cy="140" r="124" fill="#E4DED3"/>
      <circle cx="140" cy="140" r="108" fill="#CFC6B8"/>
      <circle class="c" cx="140" cy="140" r="100" fill="#F7F0E3"/>
      <circle cx="140" cy="140" r="34" fill="#EFE4D0" opacity=".8"/>
      <rect x="137" y="128" width="6" height="22" rx="3" fill="#262019" transform="rotate(18 140 140)"/>
      <g id="{id_}-flamme"><circle cx="140" cy="140" r="58" fill="#FFE7A3" opacity=".42"/>
        <circle cx="140" cy="140" r="24" fill="#FFCF5C"/><circle cx="140" cy="140" r="11" fill="#FFF6D8"/></g>
      <path id="{id_}-fumee" d="M146 132c16-22 -8-36 10-58s-4-34 6-52" stroke="#A9A298" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"/>''',
                 sil=f"sil-{id_}", style=style, echelle=echelle)


def serviette(id_, couleur="#FFFFFF", raie="#D9DFD2", style=""):
    # serviette roulée, posée sur le flanc : un cylindre vu de dessus (rectangle aux bouts arrondis, deux liserés)
    return objet(id_, 440, 150, f'''<defs><rect id="sil-{id_}" x="0" y="0" width="440" height="150" rx="40"/></defs>
      <use href="#sil-{id_}" fill="{couleur}"/>
      <rect x="40" y="0" width="14" height="150" fill="{raie}"/><rect x="386" y="0" width="14" height="150" fill="{raie}"/>
      <path d="M0 58h440M0 96h440" stroke="#000" stroke-opacity=".05" stroke-width="10"/>''', sil=f"sil-{id_}", decor=True, style=style)


def eucalyptus(id_, style=""):
    feuilles = "".join(f'<ellipse class="c" cx="{70 + 62 * k}" cy="{50 if k % 2 else 110}" rx="36" ry="30" fill="#9DB3A6"/>' for k in range(6))
    return objet(id_, 480, 160, f'<path d="M20 82C140 76 300 86 460 78" stroke="#7E8F7F" stroke-width="7" fill="none" stroke-linecap="round"/>{feuilles}',
                 decor=True, style=style)


# ── coiffure ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def miroir(id_="miroir", style=""):
    return objet(id_, 300, 640, f'''<defs><path id="sil-{id_}" d="M10 200a140 190 0 1 0 280 0a140 190 0 1 0-280 0z M128 372h44v246a22 22 0 0 1-44 0z"/></defs>
      <rect class="c" x="128" y="372" width="44" height="262" rx="22" fill="#262019"/>
      <ellipse class="c" cx="150" cy="200" rx="140" ry="190" fill="#262019"/>
      <ellipse cx="150" cy="200" rx="122" ry="172" fill="#D9E1E4"/>
      <path d="M70 120Q140 40 210 70L120 330Q60 260 70 120Z" fill="#F3F6F7" opacity=".75"/>''', sil=f"sil-{id_}", style=style)


def ciseaux(id_="ciseaux", style=""):
    # deux moitiés rigides croisées au pivot (110, 330) : lame vers le haut d'un côté, anneau de l'autre
    def moitie(s, cote):
        lame = f'<path class="c" d="M110 336L{110 + 12 * s} 330L{110 + 14 * s} 40Q{110 + 6 * s} 14 {110 - 2 * s} 26L{110 - 6 * s} 320Z" fill="#C8CBCE"/>'
        branche = f'<path class="c" d="M110 330L{110 - 34 * s} 430" stroke="#262019" stroke-width="20" stroke-linecap="round" fill="none"/>'
        anneau = f'<circle class="c" cx="{110 - 46 * s}" cy="478" r="46" fill="none" stroke="#262019" stroke-width="20"/>'
        return f'<g id="{id_}-{cote}">{branche}{anneau}{lame}</g>'
    return objet(id_, 220, 560, moitie(1, "a") + moitie(-1, "b") + '<circle cx="110" cy="330" r="9" fill="#8E9296"/>', style=style)


def peigne(id_, style=""):
    dents = "".join(f'<rect x="{12 + 11 * k}" y="30" width="6" height="{56 if k < 26 else 44}" rx="2" fill="#262019"/>' for k in range(48))
    return objet(id_, 560, 92, f'<rect class="c" x="0" y="0" width="560" height="34" rx="10" fill="#262019"/>{dents}', decor=True, style=style)


def pince(id_, style=""):
    return objet(id_, 300, 60, '''<path class="c" d="M0 30Q20 6 120 10L300 24L300 36L120 50Q20 54 0 30Z" fill="#2E2A26"/>
      <rect x="110" y="14" width="40" height="32" rx="6" fill="#9A9EA2"/>''', decor=True, style=style)


# ── barbier ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def rasoir(id_="rasoir", style=""):
    # coupe-chou ouvert à plat : manche (corne noire, deux rivets) et lame d'acier au pivot (300, 70)
    return objet(id_, 680, 140, f'''<rect class="c" x="290" y="46" width="380" height="48" rx="24" fill="#2C2620"/>
      <circle cx="318" cy="70" r="7" fill="#C9C2B6"/><circle cx="648" cy="70" r="7" fill="#C9C2B6"/>
      <g id="{id_}-lame"><path class="c" d="M318 56L310 52L60 40Q24 44 24 74L36 104L310 92L318 86Z" fill="#D2D5D8"/>
        <path d="M60 44L310 54" stroke="#9EA3A8" stroke-width="7" stroke-linecap="round"/></g>''', style=style)


def tondeuse(id_="tondeuse", style=""):
    dents = "".join(f'<rect x="{26 + 10 * k}" y="22" width="5" height="34" rx="2" fill="#5E6368"/>' for k in range(16))
    return objet(id_, 210, 560, f'''<defs><path id="sil-{id_}" d="M30 120h150v370a60 60 0 0 1-60 60h-30a60 60 0 0 1-60-60z"/></defs>
      <rect class="c" x="30" y="110" width="150" height="440" rx="60" fill="#2F2A25"/>
      <rect class="c" x="16" y="24" width="178" height="104" rx="18" fill="#8A8F94"/>{dents}
      <rect class="c" x="88" y="230" width="34" height="70" rx="17" fill="#C9A24A"/>
      <path d="M56 160V500" stroke="#46403A" stroke-width="10" stroke-linecap="round"/>''', sil=f"sil-{id_}", style=style)


def blaireau(id_, style=""):
    return objet(id_, 400, 170, '''<rect class="c" x="210" y="50" width="180" height="70" rx="30" fill="#5A3E2B"/>
      <rect x="200" y="46" width="24" height="78" rx="6" fill="#C9C2B6"/>
      <path class="c" d="M200 30Q40 -6 14 85Q40 176 200 140Z" fill="#D8C7A8"/>
      <path d="M200 36Q90 20 64 85Q90 150 200 134" stroke="#8C7A60" stroke-width="16" fill="none" opacity=".55"/>''',
                 decor=True, style=style)


# ── garage ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def planchette(id_="planchette", style=""):
    lignes = "".join(f'<rect x="64" y="{196 + 38 * k}" width="{330 if k % 3 else 250}" height="8" rx="4" fill="#D6D2CA"/>' for k in range(9))
    return objet(id_, 460, 620, f'''<defs><rect id="sil-{id_}" x="0" y="0" width="460" height="620" rx="18"/></defs>
      <use href="#sil-{id_}" fill="#B9895A"/>
      <rect class="c" x="30" y="70" width="400" height="530" fill="#FFFEFA"/>
      <rect x="64" y="120" width="210" height="22" rx="4" fill="#3C3731"/>{lignes}
      <rect class="c" x="150" y="18" width="160" height="72" rx="12" fill="#A7ABAF"/><rect x="186" y="32" width="88" height="20" rx="8" fill="#7E8287"/>
      <path id="{id_}-coche" d="M290 330l36 42l70-96" stroke="#1E4DB7" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"
        stroke-dasharray="190" stroke-dashoffset="190"/>''', sil=f"sil-{id_}", style=style)


def cle_plate(id_="cle", style="", decor=False):
    return objet(id_, 560, 120, '''<path class="c" fill-rule="evenodd" fill="#BFC3C7" d="M60 12a48 48 0 1 1 0 96a48 48 0 1 1 0-96zM60 36a24 24 0 1 0 0 48a24 24 0 1 0 0-48z"/>
      <rect class="c" x="96" y="46" width="372" height="28" rx="12" fill="#BFC3C7"/>
      <path class="c" d="M462 34Q500 6 536 26L520 48L486 50L486 70L520 72L536 94Q500 114 462 86Z" fill="#BFC3C7"/>
      <rect x="140" y="54" width="280" height="8" rx="4" fill="#E3E6E8"/>''', decor=decor, style=style)


def cles(id_="ticket", style=""):
    # trousseau rendu au client : anneau, clé de voiture (télécommande + panneton), étiquette cartonnée numérotée
    return objet(id_, 400, 280, '''<path d="M96 124L66 190" stroke="#8B7A5C" stroke-width="4"/>
      <circle class="c" cx="104" cy="96" r="36" fill="none" stroke="#9EA3A8" stroke-width="9"/>
      <rect class="c" x="132" y="66" width="128" height="70" rx="26" fill="#1F1C19"/>
      <circle cx="168" cy="101" r="11" fill="#4A4540"/><circle cx="204" cy="101" r="11" fill="#4A4540"/>
      <path class="c" d="M258 88h110l10 8l-10 8h-10l-6 8h-12l-6-8h-10l-6 8h-12l-6-8h-42z" fill="#C9CCCF"/>
      <g transform="rotate(-12 80 220)"><rect class="c" x="20" y="178" width="130" height="86" rx="10" fill="#E3CCA0"/>
        <circle cx="42" cy="200" r="8" fill="#C9B184"/><text x="96" y="242" text-anchor="middle" font-family="Ticket" font-weight="700" font-size="48" fill="#262019">14</text></g>''',
                 style=style)


def ecrou(id_, style=""):
    return objet(id_, 120, 120, '''<path class="c" fill-rule="evenodd" fill="#A9AEB3" d="M60 6L107 33V87L60 114L13 87V33ZM60 34a26 26 0 1 0 0.1 0z"/>
      <circle cx="60" cy="60" r="18" fill="none" stroke="#8E9398" stroke-width="5"/>''', decor=True, style=style)


def cle_allen(id_, style=""):
    return objet(id_, 300, 120, '<path class="c" d="M14 20h240a32 32 0 0 1 32 32v54h-26V56a10 10 0 0 0-10-10H14z" fill="#3A3F44"/>', decor=True, style=style)


# ── les postes (plan 4) : objets, gestes A et B, sons, décor ─────────────────────────────────────────────────────────
# Les positions sont en coordonnées d'écran du poste (le poste est à y + 1600 sur la table). JS : chaîne qui reçoit
# A, B (instants) et utilise tl, apas, pose(), PAS. Sons : (décalage, nom, genre) relatifs à A ou B.
POSTES = {
    "onglerie": dict(
        html=nuancier(style="left:90px;top:2140px") + flacon(style="left:770px;top:2330px"),
        js='''  const ANG = %s, PIV = "320 470";
  ANG.forEach((a, k) => tl.set("#cap" + k, { rotation: a, svgOrigin: PIV }, 0));
  tl.set("#cap4-in", { y: 0 }, 0);
  tl.fromTo("#cap4-in", { y: 0 }, { y: -46, duration: 0.4, ease: apas("back.out(1.4)", 0.4), immediateRender: false }, A);
  pose("#flacon", A + 0.47, 420, 160, 10, 12);
  tl.fromTo("#cap4-in", { y: -46 }, { y: 0, duration: 0.27, ease: apas("power2.in", 0.27), immediateRender: false }, B);
  ANG.forEach((a, k) => tl.fromTo("#cap" + k, { rotation: a }, { rotation: a * 0.06, svgOrigin: PIV, duration: 0.6, ease: apas("back.out(1.2)", 0.6), immediateRender: false }, B + 0.2));''' % ANGLES,
        sons=[("A", 0.0, "objet", "capsule"), ("A", 0.52, "objet", "papier"), ("A", 0.86, "tape", "verre"),
              ("B", 0.2, "papier", "part"), ("B", 0.79, "tape", "pose")],
        decor=lambda n: [lime(f"lime-{n}a", "left:150px;top:{Y0}px;transform:rotate(-9deg)"),
                         coton(f"coton-{n}a", "left:700px;top:{Y1}px"), coton(f"coton-{n}b", "left:820px;top:{Y2}px")],
        apercu=[nuancier("ap-nuancier"), flacon("ap-flacon"), lime("ap-lime"), coton("ap-coton")],
    ),
    "institut": dict(
        html=bougie(style="left:560px;top:2180px", echelle=1.3) + galets(style="left:110px;top:2520px", echelle=1.4),
        js='''  // la flamme vit (à pas : un halo qui respire), les galets chauds sont posés ; au B, on souffle la bougie
  for (let k = 0; P0 + k * PAS < B; k++) tl.set("#bougie-flamme", { scale: 1 + 0.05 * Math.sin(k * 1.9) + 0.03 * Math.sin(k * 4.3), svgOrigin: "140 140" }, P0 + k * PAS);
  pose("#galets", A, -380, 120, -6, -10);
  tl.set("#bougie-flamme", { autoAlpha: 1 }, 0);
  tl.set("#bougie-flamme", { autoAlpha: 0 }, B + 0.13);
  tl.fromTo("#bougie-fumee", { opacity: 0, y: 0 }, { opacity: 0.8, y: -6, duration: 0.2, ease: apas("power1.out", 0.2), immediateRender: false }, B + 0.13);
  tl.fromTo("#bougie-fumee", { opacity: 0.8, y: -6 }, { opacity: 0, y: -40, duration: 1.0, ease: apas("power1.in", 1.0), immediateRender: false }, B + 0.4);''',
        sons=[("A", 0.0, "papier", "papier"), ("A", 0.39, "tape", "pose"), ("B", 0.0, "souffle", "souffle_geste")],
        decor=lambda n: [serviette(f"serv-{n}", style="left:120px;top:{Y0}px;transform:rotate(-6deg)"),
                         eucalyptus(f"euca-{n}", style="left:560px;top:{Y1}px;transform:rotate(14deg)")],
        apercu=[bougie("ap-bougie"), galets("ap-galets"), serviette("ap-serv"), eucalyptus("ap-euca")],
    ),
    "coiffure": dict(
        html=miroir(style="left:170px;top:2120px") + ciseaux(style="left:640px;top:2150px"),
        js='''  tl.set("#ciseaux", { rotation: 14 }, 0);
  tl.set("#ciseaux-a", { rotation: 12, svgOrigin: "110 330" }, 0);
  tl.set("#ciseaux-b", { rotation: -12, svgOrigin: "110 330" }, 0);
  pose("#miroir", A, -420, 220, -18, -12);
  tl.fromTo("#ciseaux-a", { rotation: 12 }, { rotation: 1, svgOrigin: "110 330", duration: 0.2, ease: apas("power2.in", 0.2), immediateRender: false }, B);
  tl.fromTo("#ciseaux-b", { rotation: -12 }, { rotation: -1, svgOrigin: "110 330", duration: 0.2, ease: apas("power2.in", 0.2), immediateRender: false }, B);''',
        sons=[("A", 0.0, "papier", "papier"), ("A", 0.39, "tape", "pose"), ("B", 0.13, "ciseaux", "ciseaux")],
        decor=lambda n: [peigne(f"peigne-{n}", style="left:140px;top:{Y0}px;transform:rotate(-7deg)"),
                         pince(f"pince-{n}a", style="left:640px;top:{Y1}px;transform:rotate(18deg)"),
                         pince(f"pince-{n}b", style="left:680px;top:{Y2}px;transform:rotate(4deg)")],
        apercu=[miroir("ap-miroir"), ciseaux("ap-ciseaux"), peigne("ap-peigne"), pince("ap-pince")],
    ),
    "barbier": dict(
        html=tondeuse(style="left:170px;top:2130px") + rasoir(style="left:330px;top:2700px;transform:scale(.8)"),
        js='''  tl.set("#tondeuse", { rotation: -10 }, 0);
  tl.set("#rasoir", { rotation: -24, scale: 0.8 }, 0);
  // la tondeuse tourne (elle vibre, à pas) puis s'arrête ; au B, le rasoir se replie dans son manche
  for (let k = 0; k * PAS < 0.9; k++) tl.set("#tondeuse", { x: (k % 2 ? 2.5 : -2.5), y: (k % 3 - 1) * 1.5 }, A + k * PAS);
  tl.set("#tondeuse", { x: 0, y: 0 }, A + 0.93);
  tl.set("#rasoir-lame", { rotation: 0, svgOrigin: "318 70" }, 0);
  tl.fromTo("#rasoir-lame", { rotation: 0 }, { rotation: 178, svgOrigin: "318 70", duration: 0.53, ease: apas("power2.inOut", 0.53), immediateRender: false }, B);''',
        sons=[("A", 0.0, "tondeuse", "tondeuse"), ("B", 0.0, "papier", "part"), ("B", 0.5, "clic", "clic")],
        decor=lambda n: [peigne(f"peigne-b{n}", style="left:110px;top:{Y0}px;transform:rotate(-10deg) scale(.85)"),
                         serviette(f"serv-{n}", couleur="#F7F5F0", raie="#C9BBA4", style="left:520px;top:{Y1}px;transform:rotate(10deg)")],
        apercu=[tondeuse("ap-tondeuse"), rasoir("ap-rasoir"), blaireau("ap-blai"), serviette("ap-serv2", couleur="#F7F5F0", raie="#C9BBA4")],
    ),
    "garage": dict(
        html=planchette(style="left:130px;top:2120px") + cle_plate(style="left:400px;top:2560px"),
        js='''  tl.set("#planchette", { rotation: -4 }, 0);
  pose("#cle", A, 420, 160, -58, -14);
  // au B : la réparation est cochée sur le bon (le trait se dessine à pas)
  tl.set("#planchette-coche", { strokeDashoffset: 190 }, 0);
  tl.fromTo("#planchette-coche", { strokeDashoffset: 190 }, { strokeDashoffset: 0, duration: 0.4, ease: apas("power1.inOut", 0.4), immediateRender: false }, B);''',
        sons=[("A", 0.0, "papier", "papier"), ("A", 0.39, "metal", "verre"), ("B", 0.0, "stylo", "stylo")],
        decor=lambda n: [ecrou(f"ecrou-{n}a", style="left:180px;top:{Y0}px;transform:rotate(12deg)"),
                         ecrou(f"ecrou-{n}b", style="left:330px;top:{Y1}px;transform:rotate(-20deg)"),
                         cle_allen(f"allen-{n}", style="left:600px;top:{Y2}px;transform:rotate(-14deg)")],
        apercu=[planchette("ap-planchette"), cle_plate("ap-cle"), cles("ap-cles"), ecrou("ap-ecrou"), cle_allen("ap-allen")],
    ),
}
