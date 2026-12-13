#!/usr/bin/env python3
"""Décors en ligne claire des cinq métiers (style « Le point solaire »).

Chaque décor est le coin de travail du salon, en coordonnées LOCALES du groupe décalé de 60 px (voir le gabarit) :
  - d1 : l'élément de la cliente / du client, à gauche (tabouret, table de soin, fauteuil, pile de pneus) ;
  - d2 : la surface où le point attend : plateau dont le dessus est à y 930 et le bord droit à x 780 (local), RIEN
         posé entre x 690 et 780 (le point s'y pose, centre x 715) ;
  - d3, d4 : les objets du métier, dessinés dans cet ordre.
`mur` : objets posés au mur entre le coin et la porte, en coordonnées du MONDE (le poteau du barbier).
`anims` : le signe de départ de la cliente, joué à T.salon.depart (types gérés dans le gabarit : recule, pivote,
eteint, fumee, monte) ; `continu` : animations permanentes (rayures du poteau).
Règle du brief : un objet qui n'est pas crédible est retiré. Chaque objet a été regardé seul, en grand.
"""

T = 'class="t {c}" pathLength="1"'


def t(c, extra=""):
    return f'class="t {c}{(" " + extra) if extra else ""}" pathLength="1"'


PLATEAU = (f'<path {t("d2")} d="M212 930H766Q780 930 780 943Q780 952 768 952H212Q200 952 200 941Q200 930 212 930Z"/>')

DECORS = {}

# ── onglerie : tabouret à roulettes, table de manucure, lampe de séchage, flacon de vernis ──
DECORS["onglerie"] = dict(
    svg=f'''
        <!-- tabouret à roulettes de la cliente : assise, vérin, piètement, deux roulettes -->
        <g id="siege">
          <rect {t("d1")} x="60" y="1006" width="116" height="22" rx="11"/>
          <path {t("d1")} d="M112 1028V1128M124 1028V1128M118 1128L78 1167M118 1128L158 1167"/>
          <circle {t("d1", "fond")} cx="78" cy="1178" r="10"/>
          <circle {t("d1", "fond")} cx="158" cy="1178" r="10"/>
        </g>
        <!-- table de manucure : plateau et pieds -->
        {PLATEAU}
        <path {t("d2")} d="M240 952V1190M260 952V1190M700 952V1190M720 952V1190"/>
        <!-- lampe de séchage UV/LED : coque en dôme, ouverture basse pour la main, repose-main, minuteur « 60 » -->
        <path {t("d3")} d="M300 930C300 838 342 798 430 798C518 798 560 838 560 930"/>
        <path {t("d3")} d="M336 930C336 893 370 874 430 874C490 874 524 893 524 930"/>
        <path {t("d3")} d="M350 930C366 913 494 913 510 930"/>
        <rect {t("d3")} x="398" y="812" width="64" height="36" rx="7"/>
        <path {t("d3")} d="M425 820H411V840H425V830H411M435 820H449V840H435Z"/>
        <!-- flacon de vernis : bouchon haut, col, flacon carré, niveau, reflet -->
        <rect {t("d4")} x="616" y="800" width="28" height="62" rx="5"/>
        <rect {t("d4")} x="621" y="862" width="18" height="9" rx="2"/>
        <rect {t("d4")} x="600" y="871" width="60" height="59" rx="12"/>
        <path {t("d4")} d="M608 890Q630 894 652 890M610 900V918"/>''',
    anims=[dict(sel="#siege", type="recule", dx=-70, d=0.45, cx=118, cy=1188)],
    sons=["roulettes"],
)

# ── institut : bout de la table de soin (têtière, serviette pliée), desserte, pile de serviettes, flacon pompe,
#    bougie qu'on souffle ──
DECORS["institut"] = dict(
    svg=f'''
        <!-- table de soin : matelas, têtière (repose-visage), pieds ; une serviette pliée posée dessus (décalée de 50 px :
             un vide de 50 px sépare la têtière de la desserte) -->
        <g id="siege" transform="translate(-50 0)">
          <path {t("d1")} d="M-160 1000H176Q196 1000 196 1016Q196 1032 176 1032H-160"/>
          <path {t("d1")} d="M196 1012H228"/>
          <rect {t("d1", "fond")} x="228" y="996" width="52" height="30" rx="14"/>
          <path {t("d1")} d="M242 1011H266"/>
          <path {t("d1")} d="M30 1032V1190M50 1032V1190M150 1032V1190M170 1032V1190M50 1150H150"/>
          <rect {t("d1", "fond")} x="10" y="982" width="130" height="18" rx="7"/>
        </g>
        <!-- desserte à roulettes (plus courte : un vide la sépare de la têtière) : plateau, étagère basse, montants -->
        <path {t("d2")} d="M292 930H766Q780 930 780 943Q780 952 768 952H292Q280 952 280 941Q280 930 292 930Z"/>
        <path {t("d2")} d="M296 1092H764M300 952V1168M760 952V1168"/>
        <circle {t("d2", "fond")} cx="300" cy="1180" r="9"/>
        <circle {t("d2", "fond")} cx="760" cy="1180" r="9"/>
        <!-- serviettes pliées, en pile -->
        <rect {t("d3")} x="316" y="912" width="160" height="18" rx="7"/>
        <rect {t("d3")} x="326" y="894" width="140" height="18" rx="7"/>
        <rect {t("d3")} x="336" y="876" width="120" height="18" rx="7"/>
        <!-- flacon pompe : corps, col, tige, tête et bec -->
        <rect {t("d4")} x="512" y="860" width="52" height="70" rx="10"/>
        <rect {t("d4")} x="529" y="846" width="18" height="14" rx="3"/>
        <path {t("d4")} d="M538 846V822M524 815H506"/>
        <rect {t("d4")} x="524" y="810" width="30" height="12" rx="3"/>
        <!-- bougie : pot, mèche, flamme (soufflée au départ de la cliente), fumée -->
        <rect {t("d4")} x="604" y="880" width="56" height="50" rx="5"/>
        <path {t("d4")} d="M632 880V868"/>
        <g id="flamme"><path {t("d4")} d="M632 832C643 846 645 858 632 866C619 858 621 846 632 832Z"/></g>
        <path id="fumee" class="t" pathLength="1" d="M632 864C622 848 642 836 632 820C624 808 638 798 630 784"/>''',
    anims=[dict(sel="#flamme", type="eteint", d=0.14, cx=632, cy=866), dict(sel="#fumee", type="fumee", d=1.1)],
    sons=["souffle"],
)

# ── coiffure : fauteuil de coiffure à pompe, console murale, grand miroir, cape pliée, miroir à main ──
DECORS["coiffure"] = dict(
    svg=f'''
        <!-- fauteuil de coiffure (tourné vers le miroir) : dossier, assise, accoudoir, vérin, pédale, socle -->
        <g id="siege">
          <rect {t("d1", "fond")} x="30" y="930" width="38" height="146" rx="16"/>
          <rect {t("d1", "fond")} x="30" y="1066" width="166" height="36" rx="14"/>
          <path {t("d1")} d="M60 1036H170Q186 1036 186 1050V1066"/>
          <path {t("d1")} d="M104 1102V1166M120 1102V1166M120 1150H150"/>
          <rect {t("d1", "fond")} x="30" y="1166" width="164" height="24" rx="12"/>
        </g>
        <!-- console murale : tablette et consoles d'appui -->
        {PLATEAU}
        <path {t("d2")} d="M300 952V1004L352 952M710 952V1004L658 952"/>
        <!-- grand miroir de poste : cadre, glace, deux reflets -->
        <rect {t("d3")} x="300" y="560" width="380" height="320" rx="18"/>
        <rect {t("d3")} x="314" y="574" width="352" height="292" rx="10"/>
        <path {t("d3")} d="M352 760L422 690M370 790L452 708"/>
        <!-- cape de coupe pliée ; miroir à main posé contre la glace -->
        <rect {t("d4", "fond")} x="330" y="908" width="140" height="22" rx="8"/>
        <rect {t("d4", "fond")} x="340" y="888" width="120" height="20" rx="8"/>
        <rect {t("d4", "fond")} x="553" y="896" width="14" height="34" rx="7"/>
        <ellipse {t("d4", "fond")} cx="560" cy="852" rx="36" ry="46"/>
        <ellipse {t("d4")} cx="560" cy="852" rx="27" ry="37"/>''',
    anims=[dict(sel="#siege", type="pivote", cx=112, d=0.6)],
    sons=["sechoir", "pivot"],
)

# ── barbier : fauteuil de barbier, console, serviette pliée, rasoir pliant fermé, poteau d'enseigne qui tourne ──
DECORS["barbier"] = dict(
    svg=f'''
        <!-- fauteuil de barbier (tourné vers la console) : appui-tête, dossier, assise, accoudoir, repose-pieds, pied -->
        <g id="siege">
          <rect {t("d1", "fond")} x="24" y="878" width="52" height="24" rx="10"/>
          <path {t("d1")} d="M50 902V918"/>
          <rect {t("d1", "fond")} x="28" y="918" width="46" height="148" rx="14"/>
          <rect {t("d1", "fond")} x="28" y="1060" width="178" height="44" rx="14"/>
          <rect {t("d1", "fond")} x="70" y="1024" width="130" height="18" rx="9"/>
          <path {t("d1")} d="M190 1042V1060M204 1100L238 1150"/>
          <rect {t("d1", "fond")} x="222" y="1150" width="56" height="12" rx="4"/>
          <path {t("d1")} d="M108 1104V1168M126 1104V1168"/>
          <rect {t("d1", "fond")} x="34" y="1168" width="166" height="22" rx="11"/>
        </g>
        <!-- console : tablette et consoles d'appui -->
        {PLATEAU}
        <path {t("d2")} d="M300 952V1004L352 952M710 952V1004L658 952"/>
        <!-- serviette pliée ; rasoir pliant fermé (manche, axe, talon de la lame) -->
        <rect {t("d3", "fond")} x="340" y="906" width="130" height="24" rx="8"/>
        <rect {t("d3", "fond")} x="350" y="884" width="110" height="22" rx="8"/>
        <path {t("d4", "fond")} d="M520 918C540 906 620 906 650 914C660 917 660 924 650 926C620 930 540 930 520 926Z"/>
        <circle {t("d4")} cx="530" cy="921" r="3"/>
        <path {t("d4")} d="M650 914C664 912 672 916 670 922"/>''',
    mur='''
        <!-- poteau d'enseigne de barbier, au mur avant la porte : chapeaux, tube, rayures qui montent -->
        <clipPath id="tube"><rect x="1022" y="588" width="36" height="256"/></clipPath>
        <g clip-path="url(#tube)"><g id="rayures">__RAYURES__</g></g>
        <circle class="t d5 fond" pathLength="1" cx="1040" cy="554" r="9"/>
        <rect class="t d5 fond" pathLength="1" x="1012" y="566" width="56" height="20" rx="8"/>
        <rect class="t d5" pathLength="1" x="1020" y="586" width="40" height="260"/>
        <rect class="t d5 fond" pathLength="1" x="1012" y="846" width="56" height="20" rx="8"/>''',
    rayures=True,
    anims=[dict(sel="#siege", type="pivote", cx=117, d=0.6)],
    sons=["tondeuse", "pivot"],
)

# ── garage : pile de pneus, comptoir d'accueil, planchette, clés à étiquette cartonnée (on les prend) ──
DECORS["garage"] = dict(
    svg=f'''
        <!-- pile de deux pneus, contre le mur -->
        <g id="siege">
          <rect {t("d1", "fond")} x="30" y="1110" width="170" height="40" rx="18"/>
          <rect {t("d1")} x="46" y="1122" width="138" height="16" rx="8"/>
          <rect {t("d1", "fond")} x="30" y="1150" width="170" height="40" rx="18"/>
          <rect {t("d1")} x="46" y="1162" width="138" height="16" rx="8"/>
        </g>
        <!-- comptoir d'accueil : plateau, façade, bandeau -->
        {PLATEAU}
        <path {t("d2")} d="M214 952V1190M766 952V1190M214 1040H766"/>
        <!-- planchette à pince (bon de réparation), appuyée contre le mur -->
        <g transform="rotate(-5 385 930)">
          <rect {t("d3", "fond")} x="330" y="786" width="110" height="144" rx="6"/>
          <rect {t("d3", "fond")} x="365" y="776" width="40" height="20" rx="4"/>
          <path {t("d3")} d="M346 822H424M346 848H424M346 874H408M346 900H420"/>
        </g>
        <!-- trousseau : anneau, clé, étiquette cartonnée et sa ficelle -->
        <g id="cles">
          <circle {t("d4")} cx="562" cy="916" r="12"/>
          <circle {t("d4", "fond")} cx="592" cy="918" r="9"/>
          <path {t("d4")} d="M601 918H642M614 918V926M622 918V924M630 918V926"/>
          <rect {t("d4", "fond")} x="512" y="872" width="32" height="38" rx="3"/>
          <circle {t("d4")} cx="528" cy="880" r="3"/>
          <path {t("d4")} d="M544 890L554 906"/>
        </g>''',
    anims=[dict(sel="#cles", type="monte", dy=-220, d=0.4)],
    sons=["cles", "moteur"],
)


def rayures():
    """Rayures en biais du poteau, sur deux hauteurs de tube (pour défiler sans fin)."""
    d = "".join(f"M1000 {y}L1080 {y - 46}" for y in range(560, 1180, 40))
    return f'<path class="t d5" pathLength="1" d="{d}"/>'


def porte(cloche=True):
    s = '''
        <!-- huisserie de la porte (deux traits) -->
        <path class="t pt" pathLength="1" d="M1300 1190V560H1620V1190"/>
        <path class="t pt" pathLength="1" d="M1284 1190V544H1636V1190"/>
        <!-- battant vitré (pivote sur ses gonds, à gauche) -->
        <g id="battant">
          <rect class="t pt fond" pathLength="1" x="1318" y="578" width="284" height="608" rx="2"/>
          <rect class="t pt" pathLength="1" x="1354" y="632" width="212" height="390" rx="4"/>
          <rect class="t pt" pathLength="1" x="1578" y="838" width="11" height="150" rx="5.5"/>
        </g>'''
    if cloche:
        s += '''
        <!-- clochette de porte, pendue à l'imposte, devant le battant -->
        <g id="cloche">
          <path class="t pt" pathLength="1" d="M1578 560V582"/>
          <path class="t pt fond" pathLength="1" d="M1564 613C1564 592 1570 583 1578 583C1586 583 1592 592 1592 613Z"/>
          <path class="t pt" pathLength="1" d="M1559 614H1597"/>
          <circle class="t pt fond" pathLength="1" cx="1578" cy="620" r="4"/>
        </g>'''
    return s


def decor(code, cloche):
    d = DECORS[code]
    mur = d.get("mur", "").replace("__RAYURES__", rayures())
    return d["svg"], mur + porte(cloche), d["anims"], d.get("sons", []), bool(d.get("rayures"))
