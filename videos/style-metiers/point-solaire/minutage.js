/* minutage.js · « Le point solaire » · série par métier · tout le temps du film et la trajectoire du point, fonction
 * pure du temps. COMMUN aux cinq métiers : le texte et le décor viennent de window.METIER (fiche metiers/<code>.json,
 * injectée par outils/construire.py) ; les positions de window.ANCRES (outils/mesurer.py).
 * Relu par outils/son.py via `node outils/journal.js <film>` : mêmes instants pour l'image et le son.
 *
 * Rythme (BRIEF-METIERS.md, grille du 12/12 soir : « le spectateur ne doit jamais attendre, ni courir ») :
 *  - une phrase seule, immobile : 0,25 s par mot + 0,6 s, entre 1,2 et 2,4 s ; accroche ≥ 1,6 s ;
 *  - SMS : le point (qui fait le doigt : aucune main) prend son élan 0,7 s après l'arrivée de la bulle et touche le
 *    lien 1,7 s après (règle de série du 12/12, nuit) ; une étoile, cascade 0,2 s, tenue 0,6 s ; scène iPhone entière 5 à 6 s ;
 *  - « C’est noté » 1,2 s ; caméra 0,7 s ; compteur 1,7 s puis chiffre final + « en 2 mois. » tenus 1,6 s ; fin 2,5 s ;
 *  - aucune image immobile plus de 1,5 s : le point vit (petits bonds sur le compteur et sur le ı de la fin).
 *
 * Physique du point (petit objet, gravité G constante dans tout le film) : sauts balistiques exacts, durée DÉDUITE de
 * la hauteur ; anticipation 80 ms ; écrasement amorti à l'impact, contact collé ; rebonds passifs ; roulement freiné.
 */
(function (W) {
  const A = W.ANCRES, ME = W.METIER, DE = ME.decor_anim || {};
  const G = 5600, R = 22;                     // px/s², rayon du point (diamètre 44 = point du ı d'un wordmark de 400 px)
  const K = 1.9;                              // échelle de l'iPhone (px par point iOS)
  const mots = s => s.replace(/[\u202f\u00a0]/g, " ").split(/\s+/).filter(m => m && m !== ":").length;
  const lecture = n => Math.min(2.4, Math.max(1.2, 0.25 * n + 0.6));
  const T = {
    duree: null, entree: { pas: 0, d: 0.3 },   // une phrase entre d'un bloc, en fondu (0,3 s), jamais de mot seul
    acc: {}, vois: {}, salon: { cam: -920 }, geste: { pas: 0.04, pas_prenom: 0.06 }, deux: {}, tel: {}, cpt: {}, fin: {},
  };
  const LU = {};                               // durées lisibles prévues (journal, contrôles)
  const VIS = T.entree.d;
  // ── ancres : centre du point POSÉ (x, y) à l'instant t ──
  const posee = (a, base) => [a.x + a.w / 2, base - a.asc - R];
  const ressort = (s, zeta, w) => {          // réponse indicielle d'un ressort amorti, 0 → 1
    if (s <= 0) return 0;
    const wd = w * Math.sqrt(1 - zeta * zeta);
    return 1 - Math.exp(-zeta * w * s) * (Math.cos(wd * s) + (zeta * w / wd) * Math.sin(wd * s));
  };
  const RANG = 170;
  const echange = t => (T.vois.echange == null ? 0 : ressort(t - T.vois.echange, 0.86, 13));           // lignes de la fiche (dépassement ≈ 1 %)
  const decalG = t => RANG * echange(t), decalL = t => -RANG * echange(t);
  const lisse = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
  const p2io = u => u <= 0 ? 0 : u >= 1 ? 1 : (u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2);
  const cam = t => (T.salon.cam0 == null ? 0 : T.salon.cam * p2io((t - T.salon.cam0) / (T.salon.cam1 - T.salon.cam0)));
  const SOL = 1190 - R, TABLE = 930 - R;                                  // centres du point posé (monde)
  // horloge : grande aiguille de 10:42 à 12:42 (deux tours), petite de 10 h 42 à 12 h 42
  const H0 = { cx: 540, cy: 880, rp: 164 };
  const sine = u => u <= 0 ? 0 : u >= 1 ? 1 : -(Math.cos(Math.PI * u) - 1) / 2;
  const tours = t => (T.deux.tour0 == null ? 0 : sine((t - T.deux.tour0) / (T.deux.tour1 - T.deux.tour0)));
  const angleMin = t => 252 + 720 * tours(t);
  const angleHeure = t => 321 + 60 * tours(t);
  const bout = t => { const a = angleMin(t) * Math.PI / 180; return [H0.cx + H0.rp * Math.sin(a), H0.cy - H0.rp * Math.cos(a)]; };

  // léger rapprochement de la caméra sur l'iPhone entre l'arrivée de la bulle et le toucher du lien (1 → 1,04, autour
  // du centre de la bulle) ; gardé ensuite. Les positions du point dans l'écran suivent le même rapprochement.
  const ZOOM = 0.04;
  const zoomTel = t => (T.tel.bulle == null || T.tel.toucher == null) ? 1 :
    1 + ZOOM * lisse((t - T.tel.bulle) / (T.tel.toucher - T.tel.bulle));
  const zoomO = () => [A.bulle.x + A.bulle.w / 2, A.bulle.y + A.bulle.h / 2];
  const zoomP = (p, t) => { const z = zoomTel(t), o = zoomO(); return [o[0] + (p[0] - o[0]) * z, o[1] + (p[1] - o[1]) * z]; };
  const ANC = {
    accPt: () => [A.acc_pt.x + 10 + R, A.acc_pt.y - R],
    acc13: () => posee(A.acc_13, A.acc_b2.y),
    accSol: () => [A.acc_pt.x + 10 + R + 14, A.acc_b2.y - R],
    g13: t => { const p = posee(A.g_nb, A.g_b.y); return [p[0], p[1] + decalG(t)]; },
    l212: t => { const p = posee(A.l_nb, A.l_b.y); return [p[0], p[1] + decalL(t)]; },
    table: t => [775 + cam(t), TABLE],
    numPt: () => [A.d_pt.x + 8 + R, A.d_pt.y - R],
    bout: t => bout(t),
    bulle: () => [A.bulle.x - 4, A.bulle.y + A.bulle.h + 6],     // sous la queue de la bulle : il ne cache aucune lettre
    note: () => [870, 760 - R],                                   // bord haut, à droite, de la ligne « C’est noté » (hors texte)
    lien: t => zoomP([A.lien.x + A.lien.w * 0.55, A.lien.y + A.lien.h * 0.5], t),
    etoile5: t => zoomP([A.etoile5.x, A.etoile5.y], t),
    attente: t => zoomP([A.etoile5.x - 40, A.etoile5.y - 74], t),   // au-dessus des étoiles, hors de tout texte
    cpt: () => posee(A.c_nb, A.c_b.y),
    motPt: () => [A.mot_pt.x + A.mot_pt.w / 2, A.mot_pt.y + A.mot_pt.h / 2],
  };

  // ── constructeur de la trajectoire ──
  const S = [], IMP = [], ANT = [], EV = {};
  let t = 0, cur = ANC.accPt;
  const ev = (nom, v) => (EV[nom] = Math.round(v * 1000) / 1000);
  const tenir = t1 => { S.push({ k: "tenir", t0: t, t1, a: cur }); t = t1; };
  const force = v => Math.min(0.3, 0.05 + v / 11000);
  function saut(cible, H, opt = {}) {
    let p0 = cur(t), p1 = cible(t + 0.4), yA, tu, td;
    for (let i = 0; i < 3; i++) {
      yA = Math.min(p0[1], p1[1]) - H;
      tu = Math.sqrt(2 * (p0[1] - yA) / G); td = Math.sqrt(2 * (p1[1] - yA) / G);
      p1 = cible(t + tu + td);
    }
    const s = { k: "saut", t0: t, t1: t + tu + td, ta: t + tu, p0, p1, yA, a1: cible, fin: opt.fin };
    S.push(s);
    if (!opt.passif) ANT.push({ t, f: Math.min(0.24, 0.08 + (p0[1] - yA) / 3500) });
    if (!opt.sansImpact) IMP.push({ t: s.t1, f: opt.f || force(G * td), n: "y", nom: opt.nom || "pose", v: G * td });
    t = s.t1; cur = cible;
    return s;
  }
  const rebond = (H, nom) => saut(cur, H, { passif: true, nom: nom || "rebond" });
  function fn(t1, f, nom) { S.push({ k: "fn", t0: t, t1, f, nom }); t = t1; }

  // durée d'un saut (sans le jouer), pour qu'il ARRIVE à l'instant voulu
  function dureeSaut(a0, a1, H, t0) {
    const p0 = a0(t0), p1 = a1(t0 + 0.4), yA = Math.min(p0[1], p1[1]) - H;
    return Math.sqrt(2 * (p0[1] - yA) / G) + Math.sqrt(2 * (p1[1] - yA) / G);
  }

  // ── A · accroche : il se laisse tomber du bout de « étoiles » sur la ligne de « avis. », rebondit, puis bondit
  //    entre les deux lignes (sans toucher une lettre) et se pose sur le nombre d'avis ──
  tenir(0.3);
  ev("acc_saut", t); saut(ANC.accSol, 6, { nom: "pose" }); ev("acc_sol", t);
  rebond(26); rebond(7);
  tenir(t + 0.08);
  ev("acc_saut2", t); saut(ANC.acc13, 16, { nom: "pose" }); ev("acc_pose", t);
  rebond(16); rebond(5);
  T.acc.sortie = Math.max(1.6, t + 0.1);
  LU.accroche = T.acc.sortie;

  // ── B · la voisine : fiche ; il pèse sur le chiffre du concurrent, revient ; « Devinez… » en 3e ligne ; échange ──
  // la phrase précédente est sortie (0,3 s) avant que la suivante n'entre : jamais deux titres superposés
  T.vois.p1 = T.acc.sortie + 0.32; T.vois.fiche = T.vois.p1; T.vois.lignes = T.vois.p1 + 0.3;
  tenir(T.acc.sortie + 0.2);
  ev("vois_saut", t); saut(ANC.g13, 150, { nom: "pose" }); ev("vois_pose", t);
  rebond(12);
  tenir(t + 0.06);
  ev("pese_saut", t); saut(ANC.l212, 70, { nom: "lourd" }); ev("pese", t);
  rebond(24, "rebond");
  tenir(t + 0.05);
  ev("retour_saut", t); saut(ANC.g13, 50, { nom: "pose" }); ev("retour", t);
  rebond(8);
  T.vois.p2 = T.vois.p1 + VIS + 1.6;    // audit série : « La voisine… » seule et lisible 1,6 s avant « Devinez »
  T.vois.echange = Math.max(T.vois.p2 + VIS + 0.3, t + 0.08);
  T.vois.sortie = Math.max(T.vois.p1 + VIS + lecture(mots(ME.v1)), T.vois.p2 + VIS + lecture(mots(ME.v2)), T.vois.echange + 0.6);
  LU.v1 = T.vois.sortie - T.vois.p1 - VIS; LU.v2 = T.vois.sortie - T.vois.p2 - VIS;
  tenir(T.vois.sortie + 0.22);          // la fiche est effacée : il ne traverse aucun chiffre

  // ── C · le salon : il saute sur le plateau ; la cliente s'en va (signe du métier), il la suit : roule au bord,
  //    tombe, rebondit, roule vers la porte qui s'ouvre puis se referme avant qu'il n'arrive ; il s'arrête devant ──
  T.salon.dessin = T.vois.sortie + 0.32; T.salon.p1 = T.salon.dessin; T.salon.porte_dessin = T.salon.dessin + 0.6;
  ev("salon_saut", t); saut(ANC.table, 140, { nom: "pose" }); ev("salon_pose", t);
  rebond(26); rebond(8);
  T.salon.depart = Math.max(T.salon.dessin + 0.8, t + 0.2);
  T.salon.cam0 = T.salon.depart + 0.75; T.salon.cam1 = T.salon.cam0 + 0.7;   // le signe du départ vu 0,75 s avant la caméra
  T.salon.ouvre = T.salon.cam0 + 0.45; T.salon.ferme0 = T.salon.ouvre + 0.4; T.salon.ferme1 = T.salon.ferme0 + 0.26;
  T.salon.p2 = T.salon.depart + 0.1;    // « Elles oublient de le dire. » arrive avec le départ de la cliente
  tenir(T.salon.cam0 + 0.08);
  {
    const x0 = 775, bord = 840, d = bord - x0, tr = 0.14, v0 = 2 * d / tr;   // vitesse au bord
    const t0 = t;
    const pts = [];                  // morceaux : {t0, t1, f(τ) → [xm, ym]}
    pts.push({ t0, t1: t0 + tr, f: s => [x0 + d * (s / tr) ** 2, TABLE] });
    let tc = t0 + tr, x = bord, y = TABLE, vx = v0, vy = 0;
    const e = 0.42, sol = SOL;
    for (let k = 0; k < 4; k++) {
      const tau = (-vy + Math.sqrt(vy * vy + 2 * G * (sol - y))) / G;
      const X = x, Y = y, VX = vx, VY = vy;
      pts.push({ t0: tc, t1: tc + tau, f: s => [X + VX * s, Y + VY * s + G * s * s / 2] });
      const vl = VY + G * tau;
      tc += tau; x = X + VX * tau; y = sol;
      IMP.push({ t: tc, f: force(vl), n: "y", nom: k ? "rebond" : "pose", v: vl });
      vy = -e * vl; vx *= 0.9;
      if (-vy < 260) break;
    }
    const xr = 1440, dist = xr - x, a = vx * vx / (2 * dist), tarr = vx / a;
    { const X = x, VX = vx; pts.push({ t0: tc, t1: tc + tarr, f: s => [X + VX * s - a * s * s / 2, sol] }); }
    ev("roule_sol", tc); ev("seuil", tc + tarr);
    ev("salon_quitte_table", t0 + tr);
    T.salon.sortie = Math.max(T.salon.p1 + VIS + lecture(mots(ME.p3[0])), T.salon.p2 + VIS + lecture(mots(ME.p3[1])),
                              T.salon.ferme1 + 0.45, tc + tarr + 0.25);
    LU.c1 = T.salon.sortie - T.salon.p1 - VIS; LU.c2 = T.salon.sortie - T.salon.p2 - VIS;
    const fin = T.salon.sortie + 0.05;
    pts.push({ t0: tc + tarr, t1: fin, f: () => [xr, sol] });
    fn(fin, tt => {
      for (const p of pts) if (tt <= p.t1 + 1e-9) { const q = p.f(Math.max(0, tt - p.t0)); return [q[0] + cam(tt), q[1]]; }
      return [xr + cam(tt), sol];
    }, "salon");
    cur = tt => [xr + cam(tt), sol];
  }

  // ── D · le geste : il bondit jusqu'à la fin de « son numéro » et devient son point final ; saisie ; « C’est noté » ──
  const g = T.geste, L = [...ME.prenom].length;
  g.p = T.salon.sortie + 0.32; g.carte = g.p + 0.05; g.numero = g.p + 0.3;
  g.prenom = g.numero + g.pas * 13 + 0.08; g.pleine = g.prenom + g.pas_prenom * (L - 1) + 0.1;
  g.presse = g.pleine + 0.12; g.note = g.presse + 0.12; g.n_prenom = L;
  // contre-audit : le passage « C’est noté » raccourci de ≈ 0,45 s (la ligne arrive dès que la carte part, tenue 1,0 s :
  // ≈ 1,1 s lue immobile, 1,55 s de présence au lieu de 2,0)
  g.note_entre = g.note + 0.12; g.note_vis = g.note_entre + 0.25;
  g.sortie = Math.max(g.note_vis + 1.0, g.p + VIS + lecture(mots(ME.p4[0] + " " + ME.p4[1])));
  LU.d1 = g.sortie - g.p - VIS; LU.note = g.sortie - g.note_vis;
  ev("geste_saut", t); saut(ANC.numPt, 60, { nom: "pose" }); ev("geste_pose", t);
  rebond(10);
  // il quitte la phrase quand la ligne « C’est noté » est déjà partie : il ne passe sur aucun texte
  tenir(g.sortie + 0.22);

  // ── E · l'horloge (deux heures), puis le vrai iPhone : le point tombe dans la bulle, se met en route vers le lien,
  //    le touche, puis touche la 5e étoile ──
  const dx = T.deux;
  dx.horloge = g.sortie + 0.28;
  ev("horloge_saut", t); saut(ANC.bout, 20, { nom: "pose" }); ev("horloge_pose", t);
  dx.p = dx.horloge + 0.25;
  dx.tour0 = Math.max(t + 0.05, dx.horloge + 0.4); dx.tour1 = dx.tour0 + 0.6; dx.defait = dx.tour1 + 0.05;
  T.tel.monte = dx.tour1 + 0.1;
  tenir(dx.tour0);
  fn(dx.tour1, tt => bout(tt), "tours");
  tenir(dx.tour1 + 0.1);
  ev("tel_saut", t); saut(ANC.bulle, 170, { nom: "entre", f: 0.12 }); ev("bulle", t);
  const B = t; T.tel.bulle = B;
  // règle de série (12/12, nuit) : le point touche le lien 1,7 s après l'arrivée de la bulle ; il ne reste jamais
  // immobile : un petit bond d'élan à 0,7 s, puis le saut
  // contre-audit : il ne passe sur AUCUNE ligne du SMS : il roule le long du bord bas de la bulle (hors du texte)
  // jusque sous le lien, puis fait un petit bond vertical sur le lien
  tenir(B + 0.6);
  ev("prepare", t); rebond(14, "prepare");
  T.tel.toucher = B + 1.7;               // visé ; recalé à l'atterrissage réel ci-dessous
  {
    const p0 = cur(t), cx = ANC.lien(B + 1.7)[0], yb = tt => zoomP([cx, A.bulle.y + A.bulle.h + 6], tt)[1], dl = dureeSaut(tt => [cx, yb(tt)], ANC.lien, 10, B + 1.4);
    const t0 = t + 0.05, t1 = B + 1.7 - dl;
    tenir(t0);
    fn(t1, tt => { const u = (tt - t0) / (t1 - t0), e = u * u * (3 - 2 * u); return [p0[0] + (cx - p0[0]) * e, yb(tt)]; }, "roule-bulle");
    ev("roule_bulle", t0);
    cur = tt => [cx, yb(tt)];
  }
  ev("lien_saut", t); saut(ANC.lien, 10, { nom: "touche", f: 0.18 }); ev("lien", t);
  T.tel.toucher = t;
  LU.sms_toucher = t - B;
  T.tel.safari = t + 0.1;                // la page d'avis s'ouvre 0,1 s après le toucher (feuille encore vide) :
  tenir(T.tel.safari);                   // le point saute au-dessus d'elle, ni sur le SMS ni sur le champ de texte
  ev("attente_saut", t); saut(ANC.attente, 40, { nom: "prepare" }); ev("attente", t);
  tenir(T.tel.safari + 0.98);          // la page d'avis s'ouvre : on lit le nom et les étoiles vides (scène iPhone ≥ 5 s)
  ev("etoile_saut", t); saut(ANC.etoile5, 60, { nom: "touche", f: 0.18 }); ev("etoile", t);
  T.tel.etoile = t;
  T.tel.sortie = t + 0.2 + 0.6;
  dx.sortie = T.tel.sortie;
  LU.scene_iphone = T.tel.sortie + 0.45 - T.tel.monte;
  LU.e1 = dx.sortie - dx.p - VIS;

  // ── F · le compteur : il retombe sur le nombre d'avis (+1 à l'impact), le compteur monte (1,7 s), puis
  //    le chiffre final et « en 2 mois. » restent 1,6 s ──
  T.cpt.fiche = T.tel.sortie + 0.3;
  tenir(T.tel.sortie + 0.25);
  ev("cpt_saut", t); saut(ANC.cpt, 110, { nom: "pose", f: 0.26 }); ev("cpt_pose", t);
  T.cpt.roule0 = t; T.cpt.roule1 = t + 1.7;
  rebond(46); rebond(17); rebond(6);
  tenir(T.cpt.roule1 + 0.75);          // aucune image immobile plus de 1,5 s : un petit bond sur le chiffre final
  ev("cpt_vie", t); rebond(14, "vie");
  T.cpt.mois = T.cpt.roule1 - VIS;
  T.cpt.sortie = T.cpt.roule1 + 1.6;
  LU.mois = T.cpt.sortie - T.cpt.roule1;
  tenir(T.cpt.sortie + 0.12);

  // ── G · la fin : arc jusqu'au ı, contact (le ré de la signature), petit bond, repos ; prix et adresse 2,5 s ──
  T.fin.mot = T.cpt.sortie + 0.32;
  ev("fin_saut", t); saut(ANC.motPt, 120, { nom: "i", f: 0.2 }); ev("fin_contact", t);
  rebond(34, "bond"); rebond(8, "bond");
  ev("fin_repos", t);
  T.fin.sous = EV.fin_contact + 0.1; T.fin.cta = T.fin.sous + 0.12; T.fin.site = T.fin.cta + 0.1;
  T.duree = Math.ceil((T.fin.site + VIS + 2.5) * 30) / 30;
  LU.fin = T.duree - T.fin.site - VIS;
  tenir(T.fin.site + VIS + 1.1);       // la fin vit : le point fait un dernier petit bond sur son ı
  ev("fin_vie", t); rebond(22, "vie");
  tenir(T.duree);

  // ── état du point à l'instant t ──
  function position(tt) {
    for (const s of S) {
      if (tt < s.t0 - 1e-9 || tt > s.t1 + 1e-9) continue;
      if (s.k === "tenir" || s.k === "cache") return { p: s.a(tt), vol: false, cache: s.k === "cache" };
      if (s.k === "fn") return { p: s.f(tt), vol: false };
      const u = (tt - s.t0) / (s.t1 - s.t0);
      const tgt = s.a1(tt);
      const x = s.p0[0] + (s.p1[0] - s.p0[0]) * u + (tgt[0] - s.p1[0]) * u;
      const y = (tt < s.ta ? s.yA + G / 2 * (tt - s.ta) ** 2 : s.yA + G / 2 * (tt - s.ta) ** 2) + (tgt[1] - s.p1[1]) * u;
      return { p: [x, y], vol: true, s };
    }
    const last = S[S.length - 1];
    return { p: (last.a || cur)(tt), vol: false };
  }
  function etat(tt) {
    const P = position(tt);
    let [x, y] = P.p;
    const a = position(tt - 1 / 120).p, b = position(tt + 1 / 120).p;
    const vx = (b[0] - a[0]) * 60, vy = (b[1] - a[1]) * 60, v = Math.hypot(vx, vy);
    let sx = 1, sy = 1, rot = 0, ox = 0, oy = 0;
    if (P.vol) {                                         // étirement dans le sens de la vitesse
      const e = Math.min(0.12, v / 18000);
      sx = 1 + e; sy = 1 / (1 + e); rot = Math.atan2(vy, vx) * 180 / Math.PI;
    }
    for (const i of IMP) {                               // écrasement amorti, contact collé à la surface
      const d = tt - i.t;
      if (d < 0 || d > 0.32) continue;
      const s = i.f * Math.exp(-d * 13) * Math.cos(2 * Math.PI * 5.2 * d);
      if (i.n === "y") { sy *= 1 - s; sx *= 1 + s * 0.85; oy += R * s; rot = 0; }
      else { sx *= 1 - s; sy *= 1 + s * 0.85; ox += R * s; rot = 0; }
    }
    for (const n of ANT) {                               // anticipation : il se tasse avant l'envol
      const d = n.t - tt;
      if (d < 0 || d > 0.08) continue;
      const s = n.f * Math.sin(Math.PI / 2 * (1 - d / 0.08));
      sy *= 1 - s; sx *= 1 + s * 0.7; oy += R * s; rot = 0;
    }
    let echelle = 1, opacite = 1;
    if (P.cache) opacite = 0;
    return { x: x + ox, y: y + oy, sx: sx * echelle, sy: sy * echelle, rot, opacite, v };
  }

  W.M = { T, LU, G, R, K, zoomTel, zoomO, RANG, S, IMP, ANT, EV, etat, metier: ME, decor: { anims: ME.anims || [] }, lecture, mots, cam, decalG, decalL, angleMin, angleHeure, H0, ressort, lisse, p2io };
})(typeof window !== "undefined" ? window : globalThis);
