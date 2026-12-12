/* minutage.js · « Le point solaire » (onglerie) · tout le temps du film, et la trajectoire du point, fonction pure du temps.
 *
 * Chargé par index.html APRÈS ancres.js (positions mesurées par outils/mesurer.py) ; relu par outils/son.py via
 * `node outils/journal.js` (mêmes instants pour l'image et le son : rien n'est recopié à la main).
 *
 * Physique du point (petit objet, gravité G constante dans tout le film) :
 *  - saut(cible, H) : vol balistique exact (x à vitesse constante, y en parabole) ; H = hauteur de l'apogée au-dessus
 *    du plus haut des deux appuis ; durée DÉDUITE de G (jamais choisie à la main) ;
 *  - anticipation : écrasement 80 ms avant chaque envol actif ; impact : écrasement amorti (0,3 s), contact collé ;
 *  - rebond(H) : saut passif sur place ; chute du salon : balistique avec restitution 0,42, puis roulement freiné.
 */
(function (W) {
  const A = W.ANCRES;
  const G = 5600, R = 22;                     // px/s², rayon du point (diamètre 44 = point du ı d'un wordmark de 400 px)
  const K = 1.9;                              // échelle de l'iPhone (px par point iOS)

  // ── instants fixes (s) : textes, objets ──
  const T = {
    duree: 22.0,
    acc: { sortie: 2.1 },
    vois: { p1: 2.2, fiche: 2.45, lignes: 2.45, p1_sortie: 3.95, p2: 4.05, echange: 4.68, sortie: 5.12 },
    salon: { p1: 5.3, dessin: 5.25, cam0: 6.3, cam1: 7.15, cam: -700, ouvre: 6.42, ferme0: 6.9, ferme1: 7.18, p2: 7.2, sortie: 8.2 },
    geste: { p: 8.52, carte: 8.52, numero: 8.85, pas: 0.05, prenom: 9.65, pas_prenom: 0.08, pleine: 9.98, presse: 10.16, note: 10.3, sortie: 10.62 },
    deux: { p: 11.0, horloge: 10.98, tour0: 11.66, tour1: 12.56, defait: 12.57, sortie: 16.85 },
    tel: { monte: 12.66, bulle: null, toucher: 15.45, etoiles: 16.03, sortie: 16.95 },
    cpt: { fiche: 17.0, roule0: null, roule1: null, mois: 18.0, sortie: 19.2 },
    fin: { mot: 19.45, sous: 20.35, cta: 20.7, site: 21.0 },
  };

  // ── ancres : centre du point POSÉ (x, y) à l'instant t ──
  const posee = (a, base) => [a.x + a.w / 2, base - a.asc - R];
  const ressort = (s, zeta, w) => {          // réponse indicielle d'un ressort amorti, 0 → 1
    if (s <= 0) return 0;
    const wd = w * Math.sqrt(1 - zeta * zeta);
    return 1 - Math.exp(-zeta * w * s) * (Math.cos(wd * s) + (zeta * w / wd) * Math.sin(wd * s));
  };
  const RANG = 170;
  const echange = t => ressort(t - T.vois.echange, 0.62, 15);           // lignes de la fiche
  const decalG = t => RANG * echange(t), decalL = t => -RANG * echange(t);
  const lisse = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
  const p2io = u => u <= 0 ? 0 : u >= 1 ? 1 : (u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2);
  const cam = t => T.salon.cam * p2io((t - T.salon.cam0) / (T.salon.cam1 - T.salon.cam0));
  const SOL = 1190 - R, TABLE = 930 - R;                                  // centres du point posé (monde)
  // horloge : grande aiguille de 10:42 à 12:42 (deux tours), petite de 10 h 42 à 12 h 42
  const H0 = { cx: 540, cy: 880, rp: 164 };
  const sine = u => u <= 0 ? 0 : u >= 1 ? 1 : -(Math.cos(Math.PI * u) - 1) / 2;
  const angleMin = t => 252 + 720 * sine((t - T.deux.tour0) / (T.deux.tour1 - T.deux.tour0));
  const angleHeure = t => 321 + 60 * sine((t - T.deux.tour0) / (T.deux.tour1 - T.deux.tour0));
  const bout = t => { const a = angleMin(t) * Math.PI / 180; return [H0.cx + H0.rp * Math.sin(a), H0.cy - H0.rp * Math.cos(a)]; };

  const ANC = {
    accPt: () => [A.acc_pt.x + 10 + R, A.acc_pt.y - R],
    acc13: () => posee(A.acc_13, A.acc_b2.y),
    accSol: () => [A.acc_pt.x + 10 + R + 14, A.acc_b2.y - R],
    g13: t => { const p = posee(A.g_nb, A.g_b.y); return [p[0], p[1] + decalG(t)]; },
    l212: t => { const p = posee(A.l_nb, A.l_b.y); return [p[0], p[1] + decalL(t)]; },
    table: t => [650 + cam(t), TABLE],
    numPt: () => [A.d_pt.x + 8 + R, A.d_pt.y - R],
    bout: t => bout(t),
    bulle: () => [A.bulle.x + 34, A.bulle.y + A.bulle.h - 30],
    etoile5: () => [A.etoile5.x, A.etoile5.y],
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

  // A · accroche : point final de « étoiles », saute sur le « 13 »
  tenir(0.8);
  // il se laisse tomber du bout de « étoiles » sur la ligne de « avis. » (il en devient le second point), rebondit,
  // puis bondit par-dessus « avis » (entre les deux lignes, sans toucher une lettre) et se pose sur le « 13 »
  ev("acc_saut", t); saut(ANC.accSol, 6, { nom: "pose" }); ev("acc_sol", t);
  rebond(26); rebond(7);
  tenir(t + 0.12);
  ev("acc_saut2", t); saut(ANC.acc13, 16, { nom: "pose" }); ev("acc_pose", t);
  rebond(16); rebond(5);
  tenir(T.acc.sortie + 0.32);          // son appui s'efface : il part quand le texte a disparu
  // B · la fiche : il tombe sur le 13 de Garance, pèse sur le 212, revient, descend avec sa ligne
  ev("vois_saut", t); saut(ANC.g13, 160, { nom: "pose" }); ev("vois_pose", t);
  rebond(14);
  tenir(3.32);
  ev("pese_saut", t); saut(ANC.l212, 90, { nom: "lourd" }); ev("pese", t);
  rebond(26, "rebond");
  tenir(t + 0.12);
  ev("retour_saut", t); saut(ANC.g13, 60, { nom: "pose" }); ev("retour", t);
  rebond(10);
  tenir(T.vois.sortie + 0.08);
  // C · le salon : tombe sur la table, attend, roule vers la porte, tombe, rebondit, cogne la porte
  // petit saut vers le bas : il ne traverse pas la ligne du dessus
  ev("salon_saut", t); saut(ANC.table, 10, { nom: "pose" }); ev("salon_pose", t);
  rebond(30); rebond(9);
  tenir(6.48);
  {
    // roulement (monde) de x 650 au bord de la table (x 720), accéléré ; puis balistique, sol, porte, recul
    const x0 = 650, bord = 720, d = bord - x0, tr = 0.2, v0 = 2 * d / tr;   // vitesse au bord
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
    // roule jusqu'au seuil, freinée, et s'arrête devant la porte refermée (elle roule dans la pièce, la porte est
    // dans le mur : pas de choc) ; arrêt à x 1300 (devant le battant)
    const xr = 1300, dist = xr - x, a = vx * vx / (2 * dist), tarr = vx / a;
    { const X = x, VX = vx; pts.push({ t0: tc, t1: tc + tarr, f: s => [X + VX * s - a * s * s / 2, sol] }); }
    ev("seuil", tc + tarr);
    ev("salon_quitte_table", t0 + tr);
    const fin = T.salon.sortie + 0.12;
    pts.push({ t0: tc + tarr, t1: fin, f: () => [xr, sol] });
    fn(fin, tt => {
      for (const p of pts) if (tt <= p.t1 + 1e-9) { const q = p.f(Math.max(0, tt - p.t0)); return [q[0] + cam(tt), q[1]]; }
      return [xr + cam(tt), sol];
    }, "salon");
    cur = tt => [xr + cam(tt), sol];
  }
  // D · le geste : il bondit jusqu'à la fin de « son numéro » et devient son point final
  ev("geste_saut", t); saut(ANC.numPt, 60, { nom: "pose" }); ev("geste_pose", t);
  rebond(10);
  tenir(T.geste.sortie + 0.33);
  // E · l'horloge : il se laisse tomber (petit saut) au bout de la grande aiguille, deux tours, puis dans l'iPhone
  ev("horloge_saut", t); saut(ANC.bout, 20, { nom: "pose" }); ev("horloge_pose", t);
  tenir(T.deux.tour0);
  fn(T.deux.tour1, tt => bout(tt), "tours");
  tenir(T.deux.tour1 + 0.12);
  ev("tel_saut", t); const sTel = saut(ANC.bulle, 170, { nom: "entre", sansImpact: true }); ev("bulle", t);
  T.tel.bulle = t;
  tenir(t + 0.1);
  S.push({ k: "cache", t0: t, t1: T.tel.etoiles + 0.17 * 4 + 0.14, a: ANC.etoile5 });
  t = T.tel.etoiles + 0.17 * 4 + 0.14; cur = ANC.etoile5; ev("eclot", t);
  tenir(t + 0.18);
  // F · le compteur : il retombe sur le 13 (13 → 14), rebondit pendant que le compteur monte
  ev("cpt_saut", t); saut(ANC.cpt, 110, { nom: "pose", f: 0.26 }); ev("cpt_pose", t);
  T.cpt.roule0 = t;
  rebond(46); rebond(17); rebond(6);
  T.cpt.roule1 = T.cpt.roule0 + 0.9;
  tenir(T.cpt.sortie - 0.05);
  // G · la fin : arc jusqu'au ı, contact (le ré de la signature), petit bond, repos
  ev("fin_saut", t); saut(ANC.motPt, 120, { nom: "i", f: 0.2 }); ev("fin_contact", t);
  rebond(34, "bond"); rebond(8, "bond");
  ev("fin_repos", t);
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
    if (tt >= EV.bulle && tt < EV.bulle + 0.1) echelle = 1 - (tt - EV.bulle) / 0.1;            // il entre dans la bulle
    if (tt >= EV.eclot && tt < EV.eclot + 0.2) {                                           // il éclot de la 5e étoile
      const u = (tt - EV.eclot) / 0.2; echelle = Math.min(1, u * 1.5) * (1 + 0.14 * Math.sin(Math.PI * Math.min(1, u * 1.2)));
    }
    return { x: x + ox, y: y + oy, sx: sx * echelle, sy: sy * echelle, rot, opacite, v };
  }

  W.M = { T, G, R, K, RANG, S, IMP, ANT, EV, etat, cam, decalG, decalL, angleMin, angleHeure, H0, ressort, lisse, p2io };
})(typeof window !== "undefined" ? window : globalThis);
