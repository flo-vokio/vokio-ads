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

  // ── instants fixes (s) : textes, objets. Après l'audit indépendant du 12/12 : chaque phrase reste lisible
  //    0,35 s par mot + 0,5 s (de « entièrement visible » au début de sa sortie), SMS ≥ 4,5 s, « C’est noté » ≥ 1,5 s,
  //    prix et adresse ≥ 3 s ; un plan est entièrement effacé avant que le suivant ne se dessine. Les instants qui
  //    dépendent du point (bulle, étoile, compteur, fin) sont posés plus bas, une fois sa trajectoire calculée. ──
  const T = {
    duree: null,
    entree: { pas: 0, d: 0.3 },        // une phrase entre d'un bloc, en fondu (jamais de mot ou d'accent seul)     // entrée d'une phrase : mot par mot, en fondu (jamais de masque qui coupe)
    acc: { sortie: 2.0 },
    vois: { p1: 2.35, fiche: 2.35, lignes: 2.62, p2: 3.3, echange: 4.15, sortie: 5.62 },
    salon: { dessin: 5.95, p1: 5.95, porte_dessin: 6.6, tabouret: 7.0, cam0: 7.35, cam1: 8.15, cam: -920, ouvre: 7.85,
             ferme0: 8.3, ferme1: 8.56, p2: 7.45, sortie: 10.16 },
    geste: { p: 10.5, carte: 10.55, numero: 10.95, pas: 0.045, prenom: 11.65, pas_prenom: 0.07, pleine: 11.95, presse: 12.1,
             note: 12.25, sortie: 14.3 },
    deux: { p: 14.82, horloge: 14.65, tour0: 15.2, tour1: 15.8, defait: 15.85, sortie: null },
    tel: { monte: 15.9, bulle: null, toucher: null, safari: null, etoile: null, sortie: null },
    cpt: { fiche: null, roule0: null, roule1: null, mois: null, sortie: null },
    fin: { mot: null, sous: null, cta: null, site: null },
  };
  const visible = n => T.entree.pas * (n - 1) + T.entree.d;     // une phrase de n mots est entière après ce délai
  const lecture = n => 0.35 * n + 0.5;

  // ── ancres : centre du point POSÉ (x, y) à l'instant t ──
  const posee = (a, base) => [a.x + a.w / 2, base - a.asc - R];
  const ressort = (s, zeta, w) => {          // réponse indicielle d'un ressort amorti, 0 → 1
    if (s <= 0) return 0;
    const wd = w * Math.sqrt(1 - zeta * zeta);
    return 1 - Math.exp(-zeta * w * s) * (Math.cos(wd * s) + (zeta * w / wd) * Math.sin(wd * s));
  };
  const RANG = 170;
  const echange = t => ressort(t - T.vois.echange, 0.86, 13);           // lignes de la fiche (dépassement ≈ 1 %)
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
    table: t => [775 + cam(t), TABLE],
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

  // A · accroche : il se laisse tomber du bout de « étoiles » sur la ligne de « avis. », rebondit, puis bondit
  //     entre les deux lignes (sans toucher une lettre) et se pose sur le « 13 »
  tenir(0.55);
  ev("acc_saut", t); saut(ANC.accSol, 6, { nom: "pose" }); ev("acc_sol", t);
  rebond(26); rebond(7);
  tenir(t + 0.1);
  ev("acc_saut2", t); saut(ANC.acc13, 16, { nom: "pose" }); ev("acc_pose", t);
  rebond(16); rebond(5);
  tenir(T.acc.sortie + 0.3);          // son appui s'efface : il part quand le texte a disparu
  // B · la fiche : il tombe sur le 13 de Garance, pèse sur le 212, revient, descend avec sa ligne
  ev("vois_saut", t); saut(ANC.g13, 150, { nom: "pose" }); ev("vois_pose", t);
  rebond(12);
  tenir(t + 0.08);
  ev("pese_saut", t); saut(ANC.l212, 70, { nom: "lourd" }); ev("pese", t);
  rebond(24, "rebond");
  tenir(t + 0.06);
  ev("retour_saut", t); saut(ANC.g13, 50, { nom: "pose" }); ev("retour", t);
  rebond(8);
  tenir(T.vois.sortie + 0.22);          // la fiche est effacée : il ne traverse aucun chiffre
  // C · le salon : il saute sur la table (la fiche s'efface), attend ; la cliente se lève (le tabouret recule), il la
  //     suit : roule au bord, tombe, rebondit, roule vers la porte qui s'ouvre puis se referme avant qu'il n'arrive ;
  //     il s'arrête devant (il roule dans la pièce, la porte est dans le mur : pas de choc)
  ev("salon_saut", t); saut(ANC.table, 140, { nom: "pose" }); ev("salon_pose", t);
  rebond(26); rebond(8);
  tenir(T.salon.cam0 + 0.08);
  {
    const x0 = 775, bord = 840, d = bord - x0, tr = 0.18, v0 = 2 * d / tr;   // vitesse au bord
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
    const fin = T.salon.sortie + 0.05;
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
  tenir(T.geste.sortie + 0.25);         // l'horloge et ses aiguilles sont dessinées quand il arrive
  // E · l'horloge : il se laisse tomber au bout de la grande aiguille, deux tours, puis dans l'iPhone
  ev("horloge_saut", t); saut(ANC.bout, 20, { nom: "pose" }); ev("horloge_pose", t);
  tenir(T.deux.tour0);
  fn(T.deux.tour1, tt => bout(tt), "tours");
  tenir(T.deux.tour1 + 0.12);
  ev("tel_saut", t); saut(ANC.bulle, 170, { nom: "entre", sansImpact: true }); ev("bulle", t);
  T.tel.bulle = t;
  // SMS entier 0,38 s après la naissance de la bulle, lisible 4,5 s ; un toucher sur le lien, Safari ; UN appui
  // sur la 5e étoile (comme dans la réalité), les cinq se remplissent en cascade
  T.tel.toucher = t + 0.38 + 4.5;
  T.tel.safari = T.tel.toucher + 0.3;
  T.tel.etoile = T.tel.safari + 0.45;
  T.tel.sortie = T.tel.etoile + 0.6;
  T.deux.sortie = T.tel.sortie - 0.05;
  tenir(t + 0.1);
  S.push({ k: "cache", t0: t, t1: T.tel.etoile + 0.32, a: ANC.etoile5 });
  t = T.tel.etoile + 0.32; cur = ANC.etoile5; ev("eclot", t);
  tenir(t + 0.16);
  // F · le compteur : il retombe sur le 13 (13 → 14), rebondit pendant que le compteur monte
  T.cpt.fiche = T.tel.sortie + 0.3;              // l'iPhone est déjà sous la fiche
  tenir(T.cpt.fiche + 0.15);
  ev("cpt_saut", t); saut(ANC.cpt, 110, { nom: "pose", f: 0.26 }); ev("cpt_pose", t);
  T.cpt.roule0 = t;
  rebond(46); rebond(17); rebond(6);
  T.cpt.roule1 = T.cpt.roule0 + 0.9;
  T.cpt.mois = T.cpt.fiche + 0.45;
  T.cpt.sortie = T.cpt.mois + visible(3) + lecture(3);
  tenir(T.cpt.sortie + 0.12);
  // G · la fin : la fiche est effacée ; arc jusqu'au ı, contact (le ré de la signature), petit bond, repos
  T.fin.mot = T.cpt.sortie + 0.32;
  ev("fin_saut", t); saut(ANC.motPt, 120, { nom: "i", f: 0.2 }); ev("fin_contact", t);
  rebond(34, "bond"); rebond(8, "bond");
  ev("fin_repos", t);
  T.fin.sous = EV.fin_contact + 0.1; T.fin.cta = T.fin.sous + 0.12; T.fin.site = T.fin.cta + 0.1;
  T.duree = Math.ceil((T.fin.site + 0.3 + 3.0) * 30) / 30;     // prix et adresse lisibles 3 s et plus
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
