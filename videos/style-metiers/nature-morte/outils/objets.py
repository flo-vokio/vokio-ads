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
      <g id="{id_}-fumee" opacity="0"><path d="M146 132c22-24-12-40 12-66s-8-40 8-62" stroke="#8F877C" stroke-width="13" fill="none" stroke-linecap="round" opacity=".7"/>
        <path d="M136 120c-18-20 10-34-8-56" stroke="#A39B90" stroke-width="9" fill="none" stroke-linecap="round" opacity=".55"/></g>''',
                 sil=f"sil-{id_}", style=style, echelle=echelle)


def serviette(id_, couleur="#B7C3AE", dessous="#A3B09A", liseré="#EEF0E8", style=""):
    # serviette PLIÉE en quatre vue de dessus (13/12, audit : la roulée faisait « masque ») : deux épaisseurs décalées,
    # le coin du dessus replié (on voit l'envers, plus sombre), un seul liseré tissé près d'un bord
    return objet(id_, 420, 280, f'''<defs><path id="sil-{id_}" d="M8 14h400v258H8z"/></defs>
      <rect class="c" x="16" y="22" width="396" height="254" rx="8" fill="{dessous}"/>
      <path class="c" d="M8 8h396v196l-70 70H8z" fill="{couleur}"/>
      <path class="c" d="M404 204l-70 70v-70z" fill="{dessous}"/>
      <rect x="8" y="30" width="396" height="16" fill="{liseré}" opacity=".85"/>
      <path d="M8 120h396" stroke="#000" stroke-opacity=".06" stroke-width="4"/>''', sil=f"sil-{id_}", decor=True, style=style)


def eucalyptus(id_, style=""):
    feuilles = "".join(f'<ellipse class="c" cx="{70 + 62 * k}" cy="{50 if k % 2 else 110}" rx="36" ry="30" fill="#9DB3A6"/>' for k in range(6))
    return objet(id_, 480, 160, f'<path d="M20 82C140 76 300 86 460 78" stroke="#7E8F7F" stroke-width="7" fill="none" stroke-linecap="round"/>{feuilles}',
                 decor=True, style=style)


# ── coiffure ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def seche_cheveux(id_="seche", style=""):
    # sèche-cheveux posé sur le flanc, vu de dessus : corps, grille arrière, concentrateur, poignée, câble
    return objet(id_, 520, 470, f'''<defs><path id="sil-{id_}" d="M40 40h300l120 30v80l-120 30H40a70 70 0 0 1 0-140z"/></defs>
      <path class="c" d="M170 170h90v250a24 24 0 0 1-24 24h-42a24 24 0 0 1-24-24z" fill="#2B2621"/>
      <path d="M215 444c0 20 60 6 110 20" stroke="#2B2621" stroke-width="10" fill="none" stroke-linecap="round"/>
      <path class="c" d="M40 40h300v140H40a70 70 0 0 1 0-140z" fill="#2F2A25"/>
      <path class="c" d="M338 52l130 28v60l-130 28z" fill="#5C5853"/>
      <rect x="456" y="78" width="12" height="64" rx="4" fill="#3E3A35"/>
      <ellipse cx="44" cy="110" rx="26" ry="58" fill="#46403A"/>
      <path d="M32 70v80M44 62v96M56 70v80" stroke="#2B2621" stroke-width="5"/>
      <rect x="196" y="230" width="38" height="70" rx="12" fill="#C9C2B6"/>
      <path d="M90 62h220" stroke="#4A433C" stroke-width="8" stroke-linecap="round"/>''', sil=f"sil-{id_}", style=style)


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


def brosse_ronde(id_, style=""):
    poils = "".join(f'<circle cx="{40 + 16 * (k % 15)}" cy="{24 + 18 * (k // 15)}" r="4" fill="#3A332C"/>' for k in range(45))
    return objet(id_, 560, 100, f'''<rect class="c" x="20" y="10" width="270" height="80" rx="30" fill="#7A6450"/>{poils}
      <rect class="c" x="286" y="34" width="260" height="32" rx="16" fill="#2B2621"/>
      <circle cx="528" cy="50" r="7" fill="#7A6450"/>''', decor=True, style=style)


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


def bol_mousse(id_, style=""):
    # bol à raser en bois vu de dessus, la mousse dedans et le blaireau posé dans la mousse (contre-audit : sans lui, il
    # se lisait comme une tasse)
    return objet(id_, 260, 260, '''<circle class="c" cx="130" cy="130" r="124" fill="#8A5A3B"/>
      <circle cx="130" cy="130" r="104" fill="#6E4630"/>
      <path class="c" d="M58 132c0-40 34-70 74-66c38 4 68 30 64 68c-4 36-34 60-72 58c-38-2-66-26-66-60z" fill="#FBFAF7"/>
      <path d="M92 120c16-18 46-20 62-4M96 150c20 10 44 8 58-6" stroke="#E2DED6" stroke-width="7" fill="none" stroke-linecap="round"/>
      <rect class="c" x="148" y="112" width="40" height="22" rx="4" fill="#C9C2B6" transform="rotate(-28 168 123)"/>
      <rect class="c" x="178" y="86" width="120" height="46" rx="22" fill="#5A3E2B" transform="rotate(-28 238 109)"/>''',
                 decor=True, style=style)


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


def boulon(id_, style=""):
    filets = "".join(f'<path d="M{96 + 14 * k} 34v32" stroke="#8E9398" stroke-width="4"/>' for k in range(12))
    return objet(id_, 280, 100, f'''<path class="c" d="M8 26h70l12 24-12 24H8L0 50z" fill="#A9AEB3"/>
      <rect class="c" x="86" y="34" width="180" height="32" rx="6" fill="#BFC3C7"/>{filets}''', decor=True, style=style)


def cle_allen(id_, style=""):
    return objet(id_, 300, 120, '<path class="c" d="M14 20h240a32 32 0 0 1 32 32v54h-26V56a10 10 0 0 0-10-10H14z" fill="#3A3F44"/>', decor=True, style=style)


# ── les postes (plan 4) : objets, gestes A et B, sons, décor ─────────────────────────────────────────────────────────
# Les positions sont en coordonnées d'écran du poste (le poste est à y + 1600 sur la table). JS : chaîne qui reçoit
# A, B (instants) et utilise tl, apas, pose(), PAS. Sons : (décalage, nom, genre) relatifs à A ou B.
POSTES = {
    # 13/12 (audit) : les gestes A et B tombent quand la légende est posée (jamais de papier à pas à côté d'un texte
    # qui s'anime) ; grands déplacements à 30 i/s, petits gestes à pas (≤ 60 px par image tenue)
    "onglerie": dict(
        html=nuancier(style="left:90px;top:2140px") + flacon(style="left:770px;top:2330px"),
        js='''  const ANG = %s, PIV = "320 470";
  ANG.forEach((a, k) => tl.set("#cap" + k, { rotation: a, svgOrigin: PIV }, 0));
  tl.set("#cap4-in", { y: 0 }, 0);
  tl.fromTo("#cap4-in", { y: 0 }, { y: -46, duration: 0.4, ease: apas("back.out(1.4)", 0.4), immediateRender: false }, A);
  pose("#flacon", A + 0.47, 420, 160, 10, 12);
  // au B l'éventail se resserre à moitié (refermé tout à fait, il faisait « sucette »), à 30 i/s
  tl.fromTo("#cap4-in", { y: -46 }, { y: 0, duration: 0.27, ease: apas("power2.in", 0.27), immediateRender: false }, B);
  ANG.forEach((a, k) => tl.fromTo("#cap" + k, { rotation: a }, { rotation: a * 0.45, svgOrigin: PIV, duration: 0.6, ease: "power2.inOut", immediateRender: false }, B + 0.2));''' % ANGLES,
        sons=[("A", 0.0, "objet", "capsule"), ("A", 0.52, "objet", "papier"), ("A", 1.01, "tape", "verre"),
              ("B", 0.2, "papier", "part")],
        decor=lambda n: [lime(f"lime-{n}a", "left:150px;top:{Y0}px;transform:rotate(-9deg)"),
                         coton(f"coton-{n}a", "left:700px;top:{Y1}px"), coton(f"coton-{n}b", "left:820px;top:{Y2}px")],
        apercu=[nuancier("ap-nuancier"), flacon("ap-flacon"), lime("ap-lime"), coton("ap-coton")],
    ),
    "institut": dict(
        html=bougie(style="left:560px;top:2180px", echelle=1.3) + galets(style="left:110px;top:2520px", echelle=1.4),
        js='''  // la flamme vit (halo qui respire, 30 i/s) ; les pierres chaudes sont posées ; au B on souffle la bougie : la fumée
  // monte en deux filets et se dissipe (à pas : petit mouvement)
  for (let k = 0; P0 + k / 30 < B; k++) tl.set("#bougie-flamme", { scale: 1 + 0.05 * Math.sin(k * 0.95) + 0.03 * Math.sin(k * 2.2), svgOrigin: "140 140" }, P0 + k / 30);
  pose("#galets", A, -380, 120, -6, -10);
  tl.set("#bougie-flamme", { autoAlpha: 1 }, 0);
  tl.set("#bougie-flamme", { autoAlpha: 0 }, B + 0.13);
  tl.fromTo("#bougie-fumee", { opacity: 0, y: 0 }, { opacity: 1, y: -10, duration: 0.2, ease: apas("power1.out", 0.2), immediateRender: false }, B + 0.13);
  tl.fromTo("#bougie-fumee", { opacity: 1, y: -10 }, { opacity: 0, y: -46, duration: 0.8, ease: apas("power1.in", 0.8), immediateRender: false }, B + 0.4);''',
        sons=[("A", 0.05, "papier", "papier"), ("A", 0.54, "tape", "pose"), ("B", 0.0, "souffle", "souffle_geste")],
        decor=lambda n: [serviette(f"serv-{n}", style="left:110px;top:{Y0}px;transform:rotate(-6deg) scale(.85)"),
                         eucalyptus(f"euca-{n}", style="left:560px;top:{Y1}px;transform:rotate(14deg)")],
        apercu=[bougie("ap-bougie"), galets("ap-galets"), serviette("ap-serv"), eucalyptus("ap-euca")],
    ),
    "coiffure": dict(
        html=seche_cheveux(style="left:110px;top:2180px") + ciseaux(style="left:690px;top:2150px"),
        js='''  tl.set("#ciseaux", { rotation: 14 }, 0);
  tl.set("#ciseaux-a", { rotation: 12, svgOrigin: "110 330" }, 0);
  tl.set("#ciseaux-b", { rotation: -12, svgOrigin: "110 330" }, 0);
  // A : le sèche-cheveux se tait et il est posé ; B : les ciseaux se ferment (30 i/s, coupe)
  pose("#seche", A, -460, 200, -8, -14);
  tl.fromTo("#ciseaux-a", { rotation: 12 }, { rotation: 1, svgOrigin: "110 330", duration: 0.18, ease: "power2.in", immediateRender: false }, B);
  tl.fromTo("#ciseaux-b", { rotation: -12 }, { rotation: -1, svgOrigin: "110 330", duration: 0.18, ease: "power2.in", immediateRender: false }, B);''',
        sons=[("A", 0.0, "seche", "seche"), ("A", 0.54, "tape", "pose"), ("B", 0.13, "ciseaux", "ciseaux")],
        decor=lambda n: [peigne(f"peigne-{n}", style="left:40px;top:{Y0}px;transform:rotate(-7deg) scale(.85)"),
                         brosse_ronde(f"brosse-{n}", style="left:640px;top:{Y1}px;transform:rotate(78deg) scale(.7)")],
        apercu=[seche_cheveux("ap-seche"), ciseaux("ap-ciseaux"), peigne("ap-peigne"), brosse_ronde("ap-brosse")],
    ),
    "barbier": dict(
        html=tondeuse(style="left:170px;top:2130px") + rasoir(style="left:330px;top:2700px;transform:scale(.8)"),
        js='''  tl.set("#tondeuse", { rotation: -10 }, 0);
  tl.set("#rasoir", { rotation: -24, scale: 0.8 }, 0);
  // A : la tondeuse tourne (elle vibre, petits pas) puis s'arrête ; B : le rasoir se replie dans son manche (30 i/s)
  for (let k = 0; k * PAS < 0.9; k++) tl.set("#tondeuse", { x: (k % 2 ? 2.5 : -2.5), y: (k % 3 - 1) * 1.5 }, A + k * PAS);
  tl.set("#tondeuse", { x: 0, y: 0 }, A + 0.93);
  tl.set("#rasoir-lame", { rotation: 0, svgOrigin: "318 70" }, 0);
  tl.fromTo("#rasoir-lame", { rotation: 0 }, { rotation: 178, svgOrigin: "318 70", duration: 0.5, ease: "power2.inOut", immediateRender: false }, B);''',
        sons=[("A", 0.0, "tondeuse", "tondeuse"), ("B", 0.0, "papier", "part"), ("B", 0.47, "clic", "clic")],
        decor=lambda n: [bol_mousse(f"bol-{n}", style="left:140px;top:{Y0}px"),
                         serviette(f"serv-{n}", couleur="#B9AEA2", dessous="#A39788", liseré="#EDE6DC", style="left:470px;top:{Y1}px;transform:rotate(9deg) scale(.85)")],
        apercu=[tondeuse("ap-tondeuse"), rasoir("ap-rasoir"), bol_mousse("ap-bol"), serviette("ap-serv2", couleur="#B9AEA2", dessous="#A39788", liseré="#EDE6DC")],
    ),
    "garage": dict(
        html=planchette(style="left:130px;top:2120px") + cle_plate(style="left:400px;top:2560px"),
        js='''  tl.set("#planchette", { rotation: -4 }, 0);
  pose("#cle", A, 420, 160, -58, -14);
  // au B : la réparation est cochée sur le bon (le trait se dessine à pas : petit geste)
  tl.set("#planchette-coche", { strokeDashoffset: 190 }, 0);
  tl.fromTo("#planchette-coche", { strokeDashoffset: 190 }, { strokeDashoffset: 0, duration: 0.4, ease: apas("power1.inOut", 0.4), immediateRender: false }, B);''',
        sons=[("A", 0.05, "papier", "papier"), ("A", 0.54, "metal", "verre"), ("B", 0.0, "stylo", "stylo")],
        decor=lambda n: [ecrou(f"ecrou-{n}a", style="left:180px;top:{Y0}px;transform:rotate(12deg)"),
                         ecrou(f"ecrou-{n}b", style="left:330px;top:{Y1}px;transform:rotate(-20deg)"),
                         boulon(f"boulon-{n}", style="left:580px;top:{Y2}px;transform:rotate(-14deg)")],
        apercu=[planchette("ap-planchette"), cle_plate("ap-cle"), cles("ap-cles"), ecrou("ap-ecrou"), boulon("ap-boulon")],
    ),
}
