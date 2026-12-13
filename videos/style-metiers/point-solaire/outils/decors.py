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

# ── institut : table de soin vue de son bout (entière dans le cadre : matelas, têtière en fer à cheval, pieds),
#    desserte, serviettes pliées, flacon pompe, bougie qu'on souffle ──
DECORS["institut"] = dict(
    svg=f'''
        <!-- table de soin vue par la tête : matelas, têtière en fer à cheval (repose-visage) devant, pieds et entretoise -->
        <g id="siege">
          <rect {t("d1", "fond")} x="40" y="1000" width="250" height="34" rx="14"/>
          <path {t("d1")} d="M70 1034V1190M90 1034V1190M240 1034V1190M260 1034V1190M90 1150H240"/>
          <path {t("d1")} d="M165 1012V1000"/>
          <path {t("d1", "fond")} d="M113 966C113 996 136 1012 165 1012C194 1012 217 996 217 966H195C195 982 182 992 165 992C148 992 135 982 135 966Z"/>
        </g>
        <!-- desserte à roulettes : plateau, étagère basse, montants -->
        <path {t("d2")} d="M492 930H766Q780 930 780 943Q780 952 768 952H492Q480 952 480 941Q480 930 492 930Z"/>
        <path {t("d2")} d="M496 1092H764M500 952V1168M760 952V1168"/>
        <circle {t("d2", "fond")} cx="500" cy="1180" r="9"/>
        <circle {t("d2", "fond")} cx="760" cy="1180" r="9"/>
        <!-- serviettes pliées, en pile -->
        <rect {t("d3")} x="494" y="912" width="96" height="18" rx="7"/>
        <rect {t("d3")} x="500" y="894" width="84" height="18" rx="7"/>
        <!-- flacon pompe : corps, col, tige, tête et bec -->
        <rect {t("d4")} x="600" y="866" width="40" height="64" rx="9"/>
        <rect {t("d4")} x="612" y="854" width="16" height="12" rx="3"/>
        <path {t("d4")} d="M620 854V834M610 828H596"/>
        <rect {t("d4")} x="608" y="824" width="26" height="10" rx="3"/>
        <!-- bougie : pot, mèche, flamme (soufflée au départ de la cliente), fumée -->
        <rect {t("d4")} x="648" y="890" width="40" height="40" rx="5"/>
        <path {t("d4")} d="M668 890V880"/>
        <g id="flamme"><path {t("d4")} d="M668 846C678 859 680 870 668 878C656 870 658 859 668 846Z"/></g>
        <path id="fumee" class="t" pathLength="1" d="M668 876C658 860 678 848 668 832C660 820 674 810 666 796"/>''',
    anims=[dict(sel="#flamme", type="eteint", d=0.14, cx=668, cy=878), dict(sel="#fumee", type="fumee", d=1.1)],
    sons=["souffle"],
)

# ── coiffure : fauteuil de coiffure (socle rond, vérin à pompe, repose-pieds, appui-tête), console, grand miroir,
#    sèche-cheveux posé (on l'entend, il vibre, puis se tait), cape pliée, miroir à main accroché au mur ──
DECORS["coiffure"] = dict(
    svg=f'''
        <!-- fauteuil de coiffure (tourné vers le miroir) : appui-tête, dossier, assise, accoudoir arrêté au dossier,
             repose-pieds, vérin à pompe et pédale, grand socle rond -->
        <g id="siege">
          <rect {t("d1", "fond")} x="28" y="900" width="44" height="22" rx="10"/>
          <path {t("d1")} d="M50 922V932"/>
          <rect {t("d1", "fond")} x="30" y="932" width="40" height="134" rx="15"/>
          <rect {t("d1", "fond")} x="30" y="1060" width="170" height="40" rx="14"/>
          <path {t("d1")} d="M70 1034H174Q188 1034 188 1046V1060"/>
          <path {t("d1")} d="M196 1100L226 1140H262"/>
          <rect {t("d1", "fond")} x="100" y="1100" width="28" height="52" rx="5"/>
          <path {t("d1")} d="M128 1140H160"/>
          <rect {t("d1", "fond")} x="22" y="1152" width="184" height="38" rx="19"/>
        </g>
        <!-- console murale : tablette et consoles d'appui -->
        {PLATEAU}
        <path {t("d2")} d="M300 952V1004L352 952M710 952V1004L658 952"/>
        <!-- grand miroir de poste : cadre, glace, deux reflets ; miroir à main accroché au mur à sa gauche -->
        <rect {t("d3")} x="300" y="560" width="380" height="320" rx="18"/>
        <rect {t("d3")} x="314" y="574" width="352" height="292" rx="10"/>
        <path {t("d3")} d="M352 760L422 690M370 790L452 708"/>
        <circle {t("d3")} cx="258" cy="672" r="4"/>
        <rect {t("d3", "fond")} x="252" y="676" width="12" height="44" rx="6"/>
        <ellipse {t("d3", "fond")} cx="258" cy="760" rx="30" ry="42"/>
        <ellipse {t("d3")} cx="258" cy="760" rx="22" ry="33"/>
        <!-- sèche-cheveux posé debout sur sa poignée : corps, grille arrière, embout, poignée, fil -->
        <g id="sechoir">
          <rect {t("d4", "fond")} x="330" y="846" width="118" height="40" rx="18"/>
          <path {t("d4")} d="M344 852V880M354 852V880"/>
          <path {t("d4", "fond")} d="M448 852L488 858V874L448 880Z"/>
          <path {t("d4", "fond")} d="M384 886L376 930H408L412 886Z"/>
          <path {t("d4")} d="M392 930C392 940 360 944 300 944"/>
        </g>
        <!-- cape de coupe pliée -->
        <rect {t("d4", "fond")} x="520" y="910" width="130" height="20" rx="8"/>
        <rect {t("d4", "fond")} x="530" y="892" width="110" height="18" rx="8"/>''',
    anims=[dict(sel="#sechoir", type="vibre", d=0.1), dict(sel="#siege", type="pivote", cx=114, d=0.6)],
    sons=["sechoir", "pivot"],
)

# ── barbier : fauteuil de barbier, console, serviette pliée, tondeuse posée (on l'entend, elle vibre, puis
#    s'arrête), poteau d'enseigne qui tourne ──
DECORS["barbier"] = dict(
    svg=f'''
        <!-- fauteuil de barbier (tourné vers la console) : appui-tête, dossier, assise, accoudoir, repose-pieds, pied -->
        <g id="siege">
          <rect {t("d1", "fond")} x="24" y="878" width="52" height="24" rx="10"/>
          <path {t("d1")} d="M50 902V918"/>
          <rect {t("d1", "fond")} x="28" y="918" width="46" height="148" rx="14"/>
          <rect {t("d1", "fond")} x="28" y="1060" width="178" height="44" rx="14"/>
          <rect {t("d1", "fond")} x="74" y="1024" width="126" height="18" rx="9"/>
          <path {t("d1")} d="M190 1042V1060M204 1100L238 1150"/>
          <rect {t("d1", "fond")} x="222" y="1150" width="56" height="12" rx="4"/>
          <path {t("d1")} d="M108 1104V1168M126 1104V1168"/>
          <rect {t("d1", "fond")} x="34" y="1168" width="166" height="22" rx="11"/>
        </g>
        <!-- console : tablette et consoles d'appui -->
        {PLATEAU}
        <path {t("d2")} d="M300 952V1004L352 952M710 952V1004L658 952"/>
        <!-- serviette pliée -->
        <rect {t("d3", "fond")} x="340" y="906" width="130" height="24" rx="8"/>
        <rect {t("d3", "fond")} x="350" y="884" width="110" height="22" rx="8"/>
        <!-- tondeuse posée : corps arrondi, bouton, tête à peigne (dents), fil -->
        <g id="tondeuse">
          <rect {t("d4", "fond")} x="530" y="898" width="120" height="32" rx="15"/>
          <circle {t("d4")} cx="590" cy="914" r="5"/>
          <rect {t("d4", "fond")} x="510" y="900" width="22" height="28" rx="3"/>
          <path {t("d4")} d="M510 906H500M510 913H500M510 920H500M510 927H502"/>
          <path {t("d4")} d="M650 914C666 914 672 926 680 930"/>
        </g>''',
    mur='''
        <!-- poteau d'enseigne de barbier, au mur avant la porte : chapeaux, tube, rayures qui montent -->
        <clipPath id="tube"><rect x="1022" y="588" width="36" height="256"/></clipPath>
        <g clip-path="url(#tube)"><g id="rayures">__RAYURES__</g></g>
        <circle class="t d5 fond" pathLength="1" cx="1040" cy="554" r="9"/>
        <rect class="t d5 fond" pathLength="1" x="1012" y="566" width="56" height="20" rx="8"/>
        <rect class="t d5" pathLength="1" x="1020" y="586" width="40" height="260"/>
        <rect class="t d5 fond" pathLength="1" x="1012" y="846" width="56" height="20" rx="8"/>''',
    rayures=True,
    anims=[dict(sel="#tondeuse", type="vibre", d=0.1), dict(sel="#siege", type="pivote", cx=117, d=0.6)],
    sons=["tondeuse", "pivot"],
)

# ── garage : l'ATELIER (audit série) : planche à clés au mur (le trousseau en est retiré, tiré hors champ), servante à
#    outils, établi avec étau, planchette accrochée, clé plate au mur ; pont élévateur vide, pneus empilés (bande de
#    roulement), porte sectionnelle relevée au lieu d'une porte de boutique ──
DECORS["garage"] = dict(
    svg=f'''
        <!-- planche à clés au mur : panneau, trois crochets, un trousseau (anneau, clé, étiquette cartonnée) -->
        <rect {t("d3")} x="40" y="640" width="170" height="110" rx="6"/>
        <path {t("d3")} d="M80 668V682M125 668V682M170 668V682"/>
        <g id="cles">
          <circle {t("d4")} cx="125" cy="694" r="11"/>
          <path {t("d4")} d="M125 705V744M125 722H133M125 732H131"/>
          <rect {t("d4", "fond")} x="136" y="700" width="26" height="34" rx="3"/>
          <circle {t("d4")} cx="149" cy="707" r="3"/>
        </g>
        <!-- servante à outils : caisson à trois tiroirs, poignées, poignée de poussée, roulettes -->
        <g id="siege">
          <rect {t("d1", "fond")} x="40" y="1010" width="170" height="160" rx="6"/>
          <path {t("d1")} d="M40 1062H210M40 1114H210M110 1034H140M110 1086H140M110 1140H140M210 1022H232V1100H210"/>
          <circle {t("d1", "fond")} cx="62" cy="1180" r="9"/>
          <circle {t("d1", "fond")} cx="188" cy="1180" r="9"/>
        </g>
        <!-- établi : plateau épais, pieds, étagère basse, étau -->
        <path {t("d2")} d="M272 930H766Q780 930 780 943Q780 958 768 958H272Q260 958 260 944Q260 930 272 930Z"/>
        <path {t("d2")} d="M280 958V1190M300 958V1190M720 958V1190M740 958V1190M300 1110H720"/>
        <path {t("d3")} d="M300 930V900H350V930M290 900H360M325 900V884M310 884H340"/>
        <!-- au mur, au-dessus de l'établi : planchette à pince accrochée à un clou, clé plate suspendue -->
        <circle {t("d3")} cx="450" cy="742" r="4"/>
        <rect {t("d3", "fond")} x="400" y="752" width="100" height="132" rx="5"/>
        <rect {t("d3", "fond")} x="432" y="744" width="36" height="16" rx="4"/>
        <path {t("d3")} d="M414 790H486M414 814H486M414 838H472M414 862H482"/>
        <circle {t("d3")} cx="580" cy="742" r="4"/>
        <path {t("d3", "fond")} d="M572 760C566 750 570 738 580 738C590 738 594 750 588 760L584 772V860L590 870C594 880 588 890 580 890C572 890 566 880 570 870L576 860V772Z"/>''',
    mur='''
        <!-- pneus empilés (bande de roulement rainurée) -->
        <rect class="t d5 fond" pathLength="1" x="880" y="1074" width="130" height="58" rx="22"/>
        <rect class="t d5 fond" pathLength="1" x="880" y="1132" width="130" height="58" rx="22"/>
        <path class="t d5" pathLength="1" d="M898 1080V1126M918 1080V1126M938 1080V1126M958 1080V1126M978 1080V1126M898 1138V1184M918 1138V1184M938 1138V1184M958 1138V1184M978 1138V1184"/>
        <!-- pont élévateur deux colonnes, vide : colonnes sur platines, poutre haute, boîtier de commande, bras baissés
             avec leurs tampons -->
        <rect class="t d5 fond" pathLength="1" x="1030" y="610" width="206" height="22" rx="4"/>
        <rect class="t d5 fond" pathLength="1" x="1040" y="632" width="30" height="548" rx="3"/>
        <rect class="t d5 fond" pathLength="1" x="1196" y="632" width="30" height="548" rx="3"/>
        <path class="t d5" pathLength="1" d="M1030 1190H1080M1186 1190H1236"/>
        <rect class="t d5 fond" pathLength="1" x="1006" y="880" width="34" height="56" rx="4"/>
        <path class="t d5" pathLength="1" d="M1070 1138L1124 1150M1196 1138L1142 1150"/>
        <rect class="t d5 fond" pathLength="1" x="1114" y="1146" width="22" height="12" rx="3"/>
        <rect class="t d5 fond" pathLength="1" x="1130" y="1146" width="22" height="12" rx="3"/>''',
    porte="rideau",
    anims=[dict(sel="#cles", type="tire", dx=-260, d=0.45, cx=125, cy=694)],
    sons=["cles", "moteur"],
)


def rayures():
    """Rayures en biais du poteau, sur deux hauteurs de tube (pour défiler sans fin)."""
    d = "".join(f"M1000 {y}L1080 {y - 46}" for y in range(560, 1180, 40))
    return f'<path class="t d5" pathLength="1" d="{d}"/>'


def porte(cloche=True, genre="porte"):
    if genre == "rideau":
        return '''
        <!-- porte sectionnelle d'atelier, relevée : montants, linteau, caisson et trois panneaux visibles en haut ;
             dehors, la ligne du trottoir -->
        <path class="t pt" pathLength="1" d="M1270 1190V540H1650V1190"/>
        <rect class="t pt" pathLength="1" x="1270" y="540" width="380" height="36" rx="3"/>
        <path class="t pt" pathLength="1" d="M1286 590H1634M1286 610H1634M1286 630H1634"/>
        <path class="t pt" pathLength="1" d="M1650 1150H2040"/>'''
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
    return d["svg"], mur + porte(cloche, d.get("porte", "porte")), d["anims"], d.get("sons", []), bool(d.get("rayures"))
