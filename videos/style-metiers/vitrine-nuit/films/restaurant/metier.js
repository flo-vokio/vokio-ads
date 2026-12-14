/* Restaurant « Le Tilleul » pour « Vitrine de nuit » (BRIEF-METIERS-2 § B et C, 14/12/2026).
   Bistrot français, fin de service (l'addition est réglée à 21:40) : salle vue par la vitrine, tables nappées, petites
   lampes de table sans fil en laiton (vraies sources), ardoise du jour éclairée par sa liseuse, l'addition dans sa
   coupelle au premier plan, chaises retournées sur une table débarrassée, porte de cuisine à hublot.
   - retour.evt (vu de la rue) : le panneau lumineux « OUVERT » accroché dans la vitrine grésille et s'éteint ;
   - interieur.vie : les sources s'éteignent une à une, franchement : lampe de la table du fond, liseuse de l'ardoise,
     puis la lampe de la table de l'addition (il ne reste que la suspension) ;
   - resultat.allume : un autre soir, tout se rallume (panneau, lampes, liseuse).
   Voisin (La Table des Cyprès) : trattoria plus chaude, mur terre cuite, étagères de bouteilles, guirlande d'ampoules.
   Règles : aucune personne ni main ; chaque lumière a sa source dessinée ; fonctions pures du temps (V.h pour le hasard).
*/
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });   // window.VN n'existe qu'une fois la composition lancée
  window.VN_METIERS = window.VN_METIERS || {};

  const CH = [255, 190, 120];          // ampoule chaude des lampes de table
  const NEON_R = [255, 84, 64];        // néon rouge du panneau « OUVERT »
  // repères de la salle (unités du monde ; caméra dedans en x 540, y 1290, z 1080)
  const T1 = { x0: 430, x1: 620, z0: 1420, z1: 1600 };            // table de l'addition, au premier plan
  const T2 = { x0: 660, x1: 830, z0: 1640, z1: 1800 };            // table dressée, au fond à droite
  const T3 = { x0: 225, x1: 405, z0: 1700, z1: 1840 };            // table débarrassée, chaises retournées
  const LA1 = [468, 1500], LA2 = [692, 1700];                     // lampes de table (x, z)
  const DESSUS = 1315, NAPPE = 1397;                              // dessus des tables, bas de la nappe
  const ARD = { x0: 590, x1: 850, y0: 945, y1: 1185 };            // ardoise (mur du fond, Z 1860)

  const lum = (c, k) => V.css(V.eclaire(c, k));
  // part de jour (le matin du lendemain), même formule que lumieres() de la composition : sert au voisin, qui ne reçoit pas Lm
  const jourDe = (t) => { const m = V.MZ; return V.FI.matin ? V.marche(t, m.sortie.recul_fin - 0.15, 0.6) * (1 - V.marche(t, m.tel.sortie - 0.5, 0.4)) : 0; };

  // nappe blanche vue de face : tombée droite, coins plus bas, plis verticaux, ourlet ; éclairée par sa lampe
  function nappe(T, k, lampeX, on) {
    const c = V.ctx, a = T.x0 - 5, b = T.x1 + 5;
    V.poly([[T.x0, DESSUS, T.z0], [T.x1, DESSUS, T.z0], [T.x1, DESSUS, T.z1], [T.x0, DESSUS, T.z1]], lum("#EEE9E0", k * 1.1));
    V.plan(T.z0, () => {
      c.beginPath(); c.moveTo(a, DESSUS - 1); c.lineTo(b, DESSUS - 1); c.lineTo(b + 3, NAPPE + 7);
      c.quadraticCurveTo((a + b) / 2, NAPPE - 4, a - 3, NAPPE + 7); c.closePath();
      const g = c.createLinearGradient(0, DESSUS, 0, NAPPE + 6);
      g.addColorStop(0, lum("#F2EEE6", k)); g.addColorStop(0.18, lum("#E6E1D7", k * 0.86)); g.addColorStop(1, lum("#D4CEC3", k * 0.55));
      c.fillStyle = g; c.fill();
      c.save(); c.clip();
      // plis de la toile (graine fixe) et pli de repassage au milieu
      for (let i = 1; i < 7; i++) { const x = a + (b - a) * i / 7 + (V.h(i, T.x0) - 0.5) * 12;
        c.fillStyle = `rgba(0,0,0,${0.05 + 0.05 * V.h(i, T.x0 + 1)})`; c.fillRect(x, DESSUS + 4, 3, NAPPE - DESSUS);
        c.fillStyle = `rgba(255,248,236,${0.05 * k})`; c.fillRect(x + 3, DESSUS + 4, 1.5, NAPPE - DESSUS); }
      c.fillStyle = "rgba(0,0,0,0.10)"; c.fillRect((a + b) / 2 - 1, DESSUS + 2, 2, NAPPE - DESSUS);
      // la lampe éclaire le haut de la tombée, près d'elle
      if (on > 0.01) V.halo(lampeX, DESSUS + 4, 150, CH, 0.32 * on, 0.6, 0.45);
      c.fillStyle = "rgba(0,0,0,0.16)"; c.fillRect(a - 4, DESSUS, b - a + 8, 3);   // arête du plateau sous la toile
      c.restore();
    });
  }

  // pied central en fonte (bistrot) : fût, embase à quatre griffes
  function pied(xc, Z, k, yHaut) {
    V.plan(Z, () => {
      const c = V.ctx;
      c.fillStyle = lum("#1A1A1C", 0.8); c.fillRect(xc - 7, yHaut, 14, 1530 - yHaut);
      c.fillStyle = `rgba(255,236,210,${0.04 + 0.10 * k})`; c.fillRect(xc - 5, yHaut, 2, 1530 - yHaut);
      c.fillStyle = lum("#141416", 0.9);
      c.beginPath(); c.moveTo(xc - 70, 1538); c.quadraticCurveTo(xc - 20, 1530, xc - 9, 1500); c.lineTo(xc + 9, 1500);
      c.quadraticCurveTo(xc + 20, 1530, xc + 70, 1538); c.lineTo(xc + 70, 1541); c.lineTo(xc - 70, 1541); c.closePath(); c.fill();
      c.fillStyle = "rgba(0,0,0,0.35)"; c.beginPath(); c.ellipse(xc, 1541, 80, 4, 0, 0, Math.PI * 2); c.fill();   // ombre portée
    });
  }

  // petite lampe de table sans fil, laiton : socle, tige, chapeau en dôme ; l'ampoule éclaire vers le bas
  function lampe(X, Z, on, kAmb) {
    V.plan(Z, () => {
      const c = V.ctx, kb = kAmb + 0.55 * on;
      // flaque de lumière sur la nappe, sous le chapeau
      if (on > 0.01) V.halo(X, DESSUS - 2, 130, CH, 0.55 * on, 0.6, 0.22);
      // socle
      c.fillStyle = lum("#8A6A3A", kb * 0.9); c.beginPath(); c.ellipse(X, DESSUS - 2, 21, 4, 0, 0, Math.PI * 2); c.fill();
      c.fillStyle = `rgba(255,226,170,${0.10 + 0.45 * on})`; c.beginPath(); c.ellipse(X, DESSUS - 4, 15, 1.6, 0, 0, Math.PI * 2); c.fill();
      // tige (dégradé : laiton éclairé d'un côté)
      const g = c.createLinearGradient(X - 3, 0, X + 3, 0);
      g.addColorStop(0, lum("#6A5030", kb)); g.addColorStop(0.45, lum("#D8B270", kb)); g.addColorStop(1, lum("#5A4428", kb * 0.8));
      c.fillStyle = g; c.fillRect(X - 2.6, 1254, 5.2, DESSUS - 1256);
      // chapeau : laiton brossé, éclairé par-dessous seulement (son ampoule) et par la salle
      const gs = c.createLinearGradient(X - 30, 0, X + 30, 0);
      gs.addColorStop(0, lum("#5A4428", kAmb + 0.12)); gs.addColorStop(0.4, lum("#B89058", kAmb + 0.30)); gs.addColorStop(1, lum("#4A3820", kAmb + 0.08));
      c.fillStyle = gs; c.beginPath(); c.moveTo(X - 30, 1255); c.bezierCurveTo(X - 29, 1236, X - 15, 1228, X, 1228);
      c.bezierCurveTo(X + 15, 1228, X + 29, 1236, X + 30, 1255); c.quadraticCurveTo(X, 1251, X - 30, 1255); c.fill();
      c.fillStyle = `rgba(255,240,210,${0.10 + 0.10 * kAmb})`; c.fillRect(X - 9, 1231, 10, 1.5);   // reflet du haut du dôme
      // bord du chapeau : liseré éclairé par l'ampoule ; dessous lumineux
      c.fillStyle = on > 0.01 ? `rgba(255,${200 + 40 * on},${150 + 60 * on},${0.35 + 0.65 * on})` : lum("#3A2C1A", 0.5);
      c.beginPath(); c.ellipse(X, 1255, 30, 2.6, 0, 0, Math.PI); c.fill();
      if (on > 0.01) { V.halo(X, 1258, 34, CH, 0.95 * on, 0.4, 0.45); V.halo(X, 1270, 90, CH, 0.30 * on, 0.6, 0.6); }
    });
  }

  // verre à vin (profil) : pied, jambe, calice ; reflets de la lampe voisine
  function verre(X, Z, k, on, dx) {
    V.plan(Z, () => {
      const c = V.ctx, a = 0.18 + 0.30 * k;
      c.fillStyle = `rgba(230,236,240,${a * 0.9})`; c.beginPath(); c.ellipse(X, DESSUS - 1.5, 9, 1.8, 0, 0, Math.PI * 2); c.fill();
      c.fillRect(X - 1, DESSUS - 26, 2, 25);
      c.beginPath(); c.moveTo(X - 1, DESSUS - 26); c.bezierCurveTo(X - 14, DESSUS - 30, X - 13, DESSUS - 50, X - 11, DESSUS - 60);
      c.lineTo(X + 11, DESSUS - 60); c.bezierCurveTo(X + 13, DESSUS - 50, X + 14, DESSUS - 30, X + 1, DESSUS - 26); c.closePath();
      c.fillStyle = `rgba(200,214,224,${0.06 + 0.06 * k})`; c.fill();
      c.strokeStyle = `rgba(236,240,244,${a})`; c.lineWidth = 1.4; c.stroke();
      c.fillStyle = `rgba(255,236,200,${0.15 + 0.6 * on})`; c.fillRect(X + dx * 7, DESSUS - 54, 1.6, 18);   // reflet de la lampe
      c.fillStyle = `rgba(255,255,255,${0.10 + 0.12 * k})`; c.fillRect(X - dx * 8, DESSUS - 52, 1.2, 12);
    });
  }

  // chaise bistrot en bois courbé, retournée sur la table : assise posée, pieds en l'air, cercle d'entretoise,
  // dossier qui pend devant le plateau (si dos = true)
  function chaiseRetournee(xc, Z, k, dos) {
    V.plan(Z, () => {
      const c = V.ctx, bois = lum("#4A2C1C", k), boisC = lum("#6A4028", k * 1.1);
      c.lineCap = "round";
      // pieds arrière (plus sombres), puis pieds avant, légèrement évasés
      c.strokeStyle = lum("#2E1C12", k * 0.9); c.lineWidth = 6;
      [[-26, -30], [26, 30]].forEach(([d, e]) => { c.beginPath(); c.moveTo(xc + d, DESSUS - 14); c.lineTo(xc + e, DESSUS - 140); c.stroke(); });
      c.strokeStyle = bois; c.lineWidth = 7;
      [[-46, -54], [46, 54]].forEach(([d, e]) => { c.beginPath(); c.moveTo(xc + d, DESSUS - 14); c.lineTo(xc + e, DESSUS - 142); c.stroke(); });
      c.strokeStyle = `rgba(255,222,180,${0.06 + 0.16 * k})`; c.lineWidth = 1.5;
      [[46, 54], [26, 30]].forEach(([d, e]) => { c.beginPath(); c.moveTo(xc + d + 3, DESSUS - 16); c.lineTo(xc + e + 3, DESSUS - 140); c.stroke(); });
      // cercle d'entretoise
      c.strokeStyle = boisC; c.lineWidth = 3.5; c.beginPath(); c.ellipse(xc, DESSUS - 82, 50, 6, 0, 0, Math.PI * 2); c.stroke();
      // assise (galette) posée à l'envers sur le plateau
      c.fillStyle = lum("#3A2216", k); V.rr(xc - 56, DESSUS - 15, 112, 14, 6); c.fill();
      c.fillStyle = `rgba(255,226,190,${0.04 + 0.10 * k})`; c.fillRect(xc - 50, DESSUS - 15, 100, 2);
      if (dos) {   // dossier en boucle qui pend devant le plateau
        c.strokeStyle = bois; c.lineWidth = 7; c.beginPath(); c.moveTo(xc - 40, DESSUS - 4);
        c.bezierCurveTo(xc - 44, DESSUS + 60, xc - 42, DESSUS + 118, xc, DESSUS + 120);
        c.bezierCurveTo(xc + 42, DESSUS + 118, xc + 44, DESSUS + 60, xc + 40, DESSUS - 4); c.stroke();
        c.strokeStyle = boisC; c.lineWidth = 4; c.beginPath(); c.moveTo(xc - 24, DESSUS + 6);
        c.bezierCurveTo(xc - 26, DESSUS + 50, xc - 22, DESSUS + 84, xc, DESSUS + 86);
        c.bezierCurveTo(xc + 22, DESSUS + 84, xc + 26, DESSUS + 50, xc + 24, DESSUS + 6); c.stroke();
        c.strokeStyle = `rgba(255,222,180,${0.05 + 0.14 * k})`; c.lineWidth = 1.5; c.beginPath(); c.moveTo(xc + 43, DESSUS + 4); c.bezierCurveTo(xc + 46, DESSUS + 60, xc + 44, DESSUS + 100, xc + 28, DESSUS + 114); c.stroke();
      }
    });
  }

  window.VN_METIERS["restaurant"] = {
    murCouleur: "#3C2A22",                                   // enduit ocre rouge sombre de bistrot
    enseigne: { fond: "#14201A", capitales: false },          // bandeau vert bouteille, « Le Tilleul » en italique
    store: "#5C1E26",                                        // toile bordeaux
    affiche: ["LA CARTE", 8],                                // affichage obligatoire du menu
    horaires: ["MAR – SAM", "12 h – 14 h", "19 h – 22 h 30"],
    voisinFond: "#5A3426",                                   // trattoria : mur terre cuite
    // vitrine claire : la salle se voit de la rue ; brise-vue sablé en bas seulement (1400-1540), gravé dans rue()
    G: { x0: 0, x1: 1080, vit: [70, 760], porte: [790, 1010], haut: 840, depoli: 1400, bas: 1540 },

    lumieres(t, c) {
      const m = c.m, v = m.interieur.vie, e = m.retour.evt, a = c.a, f = c.fin;
      const ext = (d) => V.cl(1 - V.marche(t, v + d, 0.06) + V.marche(t, a + 0.05 + d * 0.3, 0.3)) * f;
      // panneau « OUVERT » : grésille (deux battements) puis s'éteint à retour.evt ; rallumé au résultat
      let pan = 1 - V.marche(t, e + 0.12, 0.03);
      if (t >= e && t < e + 0.05) pan = 0.25; else if (t >= e + 0.09 && t < e + 0.12) pan = 0.4;
      pan = V.cl(pan + V.marche(t, a, 0.25)) * f;
      const nuit = 1 - jourDe(t);   // le matin (10 h, avant le service) : néon et lampes éteints
      return { tl2: ext(0) * nuit, tard: ext(0.45) * nuit, tl1: ext(0.9) * nuit, panneau: pan * nuit };
    },

    sources(Lm) {
      return [[LA1[0], 1262, LA1[1], CH, 190, 0.95 * Lm.tl1, "lampe"], [LA2[0], 1262, LA2[1], CH, 160, 0.8 * Lm.tl2, "lampe"]];
    },

    mur(t, Lm) {
      const c = V.ctx, J = Lm.jour || 0, p1 = Lm.p1 + 0.75 * J, kL = 0.10 + 0.40 * p1;
      // le matin : la lumière du jour entre par la vitrine claire et éclaire doucement le mur du fond (pas de source chaude)
      if (J > 0) { c.fillStyle = lum("#3C2A22", 0.06 + 0.30 * J); c.fillRect(-300, 560, 1700, 1000); }
      // lambris de bois sombre (soubassement) et cimaise
      c.fillStyle = lum("#3E2618", 0.10 + 0.30 * p1); c.fillRect(-300, 1262, 1700, 278);
      c.fillStyle = lum("#6A4430", kL); c.fillRect(-300, 1254, 1700, 9);
      c.fillStyle = `rgba(255,230,190,${0.05 + 0.10 * p1})`; c.fillRect(-300, 1254, 1700, 2);
      for (let x = -280; x < 1400; x += 128) {
        c.strokeStyle = "rgba(0,0,0,0.30)"; c.lineWidth = 3; c.strokeRect(x + 12, 1284, 104, 228);
        c.strokeStyle = `rgba(255,226,190,${0.03 + 0.05 * p1})`; c.lineWidth = 1; c.strokeRect(x + 14, 1286, 104, 228);
      }
      // porte de cuisine battante, hublot éclairé par la cuisine (vraie source derrière)
      c.fillStyle = lum("#2E2018", 0.12 + 0.25 * p1); c.fillRect(130, 1000, 170, 540);
      c.strokeStyle = "rgba(0,0,0,0.45)"; c.lineWidth = 4; c.strokeRect(130, 1000, 170, 540);
      c.fillStyle = lum("#7A766E", 0.10 + 0.16 * p1); c.fillRect(138, 1470, 154, 56);              // plaque de propreté (inox)
      c.fillStyle = lum("#A8A49C", 0.2 + 0.35 * p1); c.beginPath(); c.arc(215, 1110, 31, 0, Math.PI * 2); c.fill();   // bague inox
      c.fillStyle = "#0C0B0A"; c.beginPath(); c.arc(215, 1110, 27, 0, Math.PI * 2); c.fill();
      const gh = c.createRadialGradient(222, 1116, 2, 215, 1110, 25);
      gh.addColorStop(0, lum("#E8D8BC", 0.30 * Lm.ouvert + 0.05)); gh.addColorStop(1, lum("#9A8E78", 0.22 * Lm.ouvert + 0.04));
      c.fillStyle = gh; c.beginPath(); c.arc(215, 1110, 25, 0, Math.PI * 2); c.fill();   // la cuisine, derrière, encore éclairée
      c.strokeStyle = "rgba(255,255,255,0.16)"; c.lineWidth = 2; c.beginPath(); c.arc(215, 1110, 19, Math.PI * 1.05, Math.PI * 1.45); c.stroke();
      V.halo(215, 1110, 60, [240, 226, 200], 0.10 * Lm.ouvert, 0.5);
      // l'ardoise du jour : cadre de chêne, ardoise, écriture à la craie ; liseuse en laiton au-dessus
      const kA = Lm.tard, A = ARD;
      c.fillStyle = lum("#6A4A30", 0.14 + 0.35 * p1 + 0.45 * kA); c.fillRect(A.x0, A.y0, A.x1 - A.x0, A.y1 - A.y0);
      c.fillStyle = "rgba(0,0,0,0.35)"; c.fillRect(A.x0, A.y1, A.x1 - A.x0, 4);
      const ga = c.createLinearGradient(0, A.y0, 0, A.y1);
      ga.addColorStop(0, lum("#2A302E", 0.25 + 0.25 * p1 + 0.55 * kA)); ga.addColorStop(1, lum("#1C2120", 0.25 + 0.2 * p1 + 0.25 * kA));
      c.fillStyle = ga; c.fillRect(A.x0 + 11, A.y0 + 11, A.x1 - A.x0 - 22, A.y1 - A.y0 - 22);
      // traces d'anciens plats effacés (craie diluée)
      for (let i = 0; i < 6; i++) { c.fillStyle = `rgba(220,220,214,${0.025 + 0.02 * V.h(i, 41)})`;
        c.fillRect(A.x0 + 20 + 120 * V.h(i, 42), A.y0 + 40 + 150 * V.h(i, 43), 60 + 70 * V.h(i, 44), 9); }
      const craie = (txt, x, y, taille, al, align = "left") => {
        c.save(); c.font = `italic ${taille}px "Instrument Serif"`; c.textAlign = align;
        c.fillStyle = `rgba(236,234,226,${al * 0.35})`; c.fillText(txt, x + 0.8, y + 0.6);
        c.fillStyle = `rgba(240,238,230,${al})`; c.fillText(txt, x, y); c.restore();
      };
      const al = 0.62 + 0.30 * kA + 0.05 * p1;
      craie("À l’ardoise", (A.x0 + A.x1) / 2, A.y0 + 48, 36, al, "center");
      c.strokeStyle = `rgba(236,234,226,${al * 0.7})`; c.lineWidth = 1.6; c.beginPath();
      c.moveTo(A.x0 + 78, A.y0 + 60); c.quadraticCurveTo((A.x0 + A.x1) / 2, A.y0 + 55, A.x1 - 78, A.y0 + 61); c.stroke();
      [["Œufs mayo", "7"], ["Blanquette", "19"], ["Bavette frites", "21"], ["Tarte Tatin", "8"]].forEach(([p, prix], i) => {
        const y = A.y0 + 100 + 34 * i; craie(p, A.x0 + 24, y, 27, al); craie(prix, A.x1 - 24, y, 27, al, "right"); });
      // liseuse : patère murale, bras, réflecteur en demi-cylindre ; elle lave l'ardoise de lumière
      const xm = (A.x0 + A.x1) / 2;
      c.fillStyle = lum("#7A5A30", 0.3 + 0.4 * p1); V.rr(xm - 7, A.y0 - 34, 14, 10, 2); c.fill();
      c.strokeStyle = lum("#9A7A44", 0.3 + 0.4 * p1); c.lineWidth = 3; c.beginPath(); c.moveTo(xm, A.y0 - 28); c.lineTo(xm, A.y0 - 18); c.stroke();
      const gl = c.createLinearGradient(0, A.y0 - 22, 0, A.y0 - 8);
      gl.addColorStop(0, lum("#C8A060", 0.3 + 0.4 * p1)); gl.addColorStop(1, lum("#5A4224", 0.3 + 0.3 * p1));
      c.fillStyle = gl; V.rr(xm - 66, A.y0 - 22, 132, 13, 6); c.fill();
      c.fillStyle = kA > 0.01 ? `rgba(255,236,200,${0.25 + 0.75 * kA})` : lum("#3A2C1A", 0.5); c.fillRect(xm - 62, A.y0 - 10, 124, 2.5);
      if (kA > 0.01) { V.halo(xm, A.y0 - 6, 90, CH, 0.55 * kA, 0.45, 0.35); V.halo(xm, A.y0 + 90, 200, CH, 0.22 * kA, 0.7, 0.9); }
    },

    objets(t, Lm) {
      const J = Lm.jour || 0, p1 = Lm.p1 + 0.75 * J, c0 = 0.035 + 0.025 * p1;
      if (J > 0) {   // le matin : plafond et murs latéraux pris par le jour (plus clair près de la vitrine)
        V.poly([[40, V.PLAF, 1000], [1040, V.PLAF, 1000], [1040, V.PLAF, 1860], [40, V.PLAF, 1860]], lum("#2A2420", 0.06 + 0.22 * J));
        V.poly([[40, V.PLAF, 1000], [40, V.PLAF, 1860], [40, V.SOLB, 1860], [40, V.SOLB, 1000]], lum("#3A302A", 0.06 + 0.34 * J));
        V.poly([[1040, V.PLAF, 1000], [1040, V.PLAF, 1860], [1040, V.SOLB, 1860], [1040, V.SOLB, 1000]], lum("#3A302A", 0.06 + 0.30 * J));
      }
      // sol : parquet de chêne sombre à l'anglaise (lames dans la profondeur, joints décalés), ciré ; seule la
      // suspension et la lampe de l'addition le touchent, le reste reste dans l'ombre (tiers bas calme)
      const pool = (x, z) => c0 + p1 * 0.10 * Math.exp(-((x - 500) ** 2 + (z - 1420) ** 2) / (2 * 230 * 230))
        + 0.06 * Lm.tl1 * Math.exp(-((x - 470) ** 2 + (z - 1420) ** 2) / (2 * 120 * 120))
        + J * (0.06 + 0.16 * Math.exp(-(z - 1000) / 380));   // le jour : plus clair près de la vitrine
      for (let i = 0; i < 34; i++) {
        const x = 40 + i * 29.5, dec = V.h(i, 71) * 190;
        for (let z = 1000 - dec, n = 0; z < 1860; z += 190, n++) {
          const z0 = Math.max(1000, z), z1 = Math.min(1860, z + 188.5);
          if (z1 < V.C.z + 40 || z1 <= z0) continue;
          const v = V.h(i * 13 + n, 72), teinte = v < 0.33 ? "#3E2A1C" : v < 0.66 ? "#4A3322" : "#553B27";
          const k = pool(x + 15, (z0 + z1) / 2) * (0.85 + 0.3 * V.h(i * 13 + n, 73));
          V.poly([[x, V.SOLB, z0], [x + 28.5, V.SOLB, z0], [x + 28.5, V.SOLB, z1], [x, V.SOLB, z1]], lum(teinte, k));
        }
      }
      // reflet de cire : la lampe de l'addition et la suspension se reflètent faiblement, étirés vers la caméra
      { const [x, y, sc] = V.P(470, V.SOLB, 1470); V.halo(x, y, 150 * sc, CH, 0.07 * Lm.tl1, 0.6, 0.35); }
      { const [x, y, sc] = V.P(500, V.SOLB, 1500); V.halo(x, y, 220 * sc, [255, 196, 120], 0.035 * p1, 0.7, 0.3); }
      // le comptoir commun (déjà dessiné par la composition) repasse DEVANT le parquet qui file derrière lui
      { const kB = 0.14 + 0.45 * p1;
        V.poly([[830, 1240, 1500], [1030, 1240, 1500], [1030, 1240, 1580], [830, 1240, 1580]], lum("#6B4A33", kB * 1.1));
        V.plan(1500, () => { const c = V.ctx;
          c.fillStyle = lum("#4A3324", kB); c.fillRect(830, 1240, 200, 300);
          c.fillStyle = lum("#7A563C", kB * 1.2); c.fillRect(830, 1240, 200, 6);
          for (let k = 1; k < 6; k++) { c.fillStyle = lum("#3A281C", kB); c.fillRect(830 + k * 33.3, 1252, 2, 288); } }); }
      // table débarrassée (plateau de marbre, pied fonte) et ses deux chaises retournées
      const k3 = 0.08 + 0.30 * p1;
      V.poly([[T3.x0, DESSUS, T3.z0], [T3.x1, DESSUS, T3.z0], [T3.x1, DESSUS, T3.z1], [T3.x0, DESSUS, T3.z1]], lum("#CFC8BC", k3));
      chaiseRetournee(T3.x0 + 115, T3.z0 + 90, k3, false);
      pied((T3.x0 + T3.x1) / 2, T3.z0 + 70, k3, DESSUS + 12);
      V.plan(T3.z0, () => { const c = V.ctx;
        c.fillStyle = lum("#BDB6AA", k3); c.fillRect(T3.x0, DESSUS, T3.x1 - T3.x0, 10);
        c.fillStyle = lum("#8A7040", k3 + 0.1); c.fillRect(T3.x0, DESSUS + 10, T3.x1 - T3.x0, 3);   // jonc de laiton
        c.fillStyle = "rgba(255,255,255,0.08)"; c.fillRect(T3.x0, DESSUS, T3.x1 - T3.x0, 1.5); });
      chaiseRetournee(T3.x0 + 70, T3.z0 + 8, k3, true);
      // table dressée du fond : nappe, lampe, carafe, deux verres
      const k2 = 0.08 + 0.20 * p1 + 0.62 * Lm.tl2 + 0.20 * J;
      pied((T2.x0 + T2.x1) / 2, T2.z0 + 80, 0.1 + 0.3 * p1, NAPPE);
      nappe(T2, k2, LA2[0], Lm.tl2);
      V.plan(1720, () => { const c = V.ctx, X = 752, a = 0.16 + 0.25 * k2;   // carafe d'eau (verre épais, niveau d'eau)
        c.beginPath(); c.moveTo(X - 6, DESSUS - 78); c.lineTo(X + 6, DESSUS - 78); c.lineTo(X + 7, DESSUS - 58);
        c.bezierCurveTo(X + 20, DESSUS - 46, X + 21, DESSUS - 12, X + 18, DESSUS - 1); c.lineTo(X - 18, DESSUS - 1);
        c.bezierCurveTo(X - 21, DESSUS - 12, X - 20, DESSUS - 46, X - 7, DESSUS - 58); c.closePath();
        c.fillStyle = `rgba(190,206,214,${0.08 + 0.08 * k2})`; c.fill(); c.strokeStyle = `rgba(236,240,244,${a})`; c.lineWidth = 1.5; c.stroke();
        c.fillStyle = `rgba(170,196,206,${0.10 + 0.10 * k2})`; c.fillRect(X - 17, DESSUS - 30, 34, 28);
        c.fillStyle = `rgba(255,236,200,${0.12 + 0.55 * Lm.tl2})`; c.fillRect(X - 13, DESSUS - 50, 2, 30); });
      verre(790, 1700, k2, Lm.tl2, -1); verre(812, 1760, k2, Lm.tl2, -1);
      lampe(LA2[0], LA2[1], Lm.tl2, 0.10 + 0.25 * p1 + 0.15 * J);
      // table de l'addition, au premier plan : nappe, lampe, coupelle avec le ticket plié
      const k1 = 0.09 + 0.22 * p1 + 0.66 * Lm.tl1 + 0.25 * J;
      pied((T1.x0 + T1.x1) / 2, T1.z0 + 90, 0.1 + 0.3 * p1, NAPPE);
      nappe(T1, k1, LA1[0], Lm.tl1);
      lampe(LA1[0], LA1[1], Lm.tl1, 0.10 + 0.25 * p1 + 0.15 * J);
      V.plan(1452, () => { const c = V.ctx, X = 578, kc = 0.14 + 0.30 * p1 + 0.40 * Lm.tl1 + 0.15 * J;
        // coupelle en inox : ombre, corps, bord éclairé
        c.fillStyle = "rgba(0,0,0,0.22)"; c.beginPath(); c.ellipse(X + 3, DESSUS - 0.5, 36, 3.5, 0, 0, Math.PI * 2); c.fill();
        c.fillStyle = lum("#8C8E92", kc); c.beginPath(); c.moveTo(X - 33, DESSUS - 6); c.lineTo(X + 33, DESSUS - 6); c.lineTo(X + 26, DESSUS - 1); c.lineTo(X - 26, DESSUS - 1); c.closePath(); c.fill();
        c.fillStyle = lum("#D8DADE", kc * 1.2); c.beginPath(); c.ellipse(X, DESSUS - 6.5, 33, 2.4, 0, 0, Math.PI * 2); c.fill();
        // le ticket de caisse, plié en deux, debout dans la coupelle : bord haut dentelé (papier arraché), en-tête
        // centré, lignes de plats, total en gras ; la tranche du pli à droite, fine
        c.fillStyle = lum("#BDB8AE", kc * 0.8); c.beginPath(); c.moveTo(X + 15, DESSUS - 7); c.lineTo(X + 11, DESSUS - 47); c.lineTo(X + 15, DESSUS - 46); c.lineTo(X + 19, DESSUS - 8); c.closePath(); c.fill();
        c.fillStyle = lum("#F4F1EA", kc * 1.15); c.beginPath(); c.moveTo(X - 19, DESSUS - 7); c.lineTo(X + 15, DESSUS - 7); c.lineTo(X + 11, DESSUS - 47);
        for (let i = 0; i <= 9; i++) c.lineTo(X + 11 - i * 2.9, DESSUS - 47 + (i % 2 ? 1.6 : 0)); c.closePath(); c.fill();
        c.fillStyle = "rgba(0,0,0,0.10)"; c.fillRect(X - 19, DESSUS - 12, 34, 5);   // ombre de la coupelle sur le pied du ticket
        c.fillStyle = lum("#3A3A3E", kc); c.fillRect(X - 8, DESSUS - 41, 15, 1.6);     // en-tête (nom du restaurant)
        c.fillStyle = lum("#6A6A6E", kc); for (let i = 0; i < 4; i++) { c.fillRect(X - 13, DESSUS - 35 + i * 4.6, 14 - 5 * (i % 2), 1.2); c.fillRect(X + 4, DESSUS - 35 + i * 4.6, 5, 1.2); }
        c.fillStyle = lum("#1E1E22", kc * 1.2); c.fillRect(X - 13, DESSUS - 15, 10, 2.4); c.fillRect(X + 2, DESSUS - 15, 8, 2.4);
        c.fillStyle = `rgba(255,236,200,${0.10 + 0.25 * Lm.tl1})`; c.fillRect(X - 17, DESSUS - 46, 26, 1);
      });
    },

    // brise-vue : le verre sablé du bas (1400-1540) porte un filet clair et « Le Tilleul » gravé (lettres en verre clair)
    rue(t, Lm) {
      if (V.C.z > 985) return;
      V.plan(999, () => { const c = V.ctx, G = this.G, J = Lm.jour || 0;
        const clair = `rgba(14,12,18,${0.30 - 0.12 * J})`;   // le verre clair laisse voir la salle, plus sombre que le sablé
        c.strokeStyle = clair; c.lineWidth = 2;
        [[G.vit[0], 295], [305, G.vit[1]]].forEach(([a, b]) => c.strokeRect(a + 12, G.depoli + 12, b - a - 24, G.bas - G.depoli - 24));
        c.save(); c.font = 'italic 52px "Instrument Serif"'; c.textAlign = "center"; c.fillStyle = clair;
        c.fillText("Le Tilleul", (305 + G.vit[1]) / 2, G.depoli + 86); c.restore();
        c.save(); c.font = '13px "Geist"'; c.letterSpacing = "5px"; c.textAlign = "center"; c.fillStyle = clair;
        c.fillText("BISTROT", (G.vit[0] + 295) / 2 + 2, G.depoli + 76); c.restore();
      });
    },

    // façade : le panneau lumineux « OUVERT » suspendu dans le haut clair de la vitrine (vitre de gauche)
    facade(t, Lm) {
      const c = V.ctx, on = Lm.panneau, x0 = 112, x1 = 272, y0 = 878, y1 = 936, xm = (x0 + x1) / 2;
      c.strokeStyle = lum("#9A9AA0", 0.3 + 0.3 * Lm.ens); c.lineWidth = 1.2;
      [x0 + 18, x1 - 18].forEach(x => { c.beginPath(); c.moveTo(x, 856); c.lineTo(x, y0); c.stroke(); });   // chaînettes
      c.fillStyle = "#0D0C10"; V.rr(x0, y0, x1 - x0, y1 - y0, 6); c.fill();                                 // plaque noire
      c.strokeStyle = `rgba(255,255,255,${0.06 + 0.10 * on})`; c.lineWidth = 1; V.rr(x0 + 0.5, y0 + 0.5, x1 - x0 - 1, y1 - y0 - 1, 6); c.stroke();
      c.save(); c.font = '600 31px "Geist"'; c.letterSpacing = "5px"; c.textAlign = "center"; c.lineJoin = "round";
      if (on > 0.01) { V.halo(xm, (y0 + y1) / 2, 150, NEON_R, 0.45 * on, 0.55, 0.55); }
      c.lineWidth = 5; c.strokeStyle = on > 0.01 ? `rgba(255,70,52,${0.25 + 0.7 * on})` : "rgba(90,46,44,0.9)";
      c.strokeText("OUVERT", xm + 2.5, y0 + 41);
      c.fillStyle = on > 0.01 ? `rgba(255,${180 + 50 * on},${170 + 40 * on},${0.3 + 0.7 * on})` : "rgba(110,62,58,0.9)";
      c.fillText("OUVERT", xm + 2.5, y0 + 41);
      c.restore();
      if (on > 0.01) V.halo(xm, y1 + 30, 200, NEON_R, 0.10 * on, 0.7, 0.8);
    },

    // la trattoria d'à côté, vue en entier par sa vitrine claire (sablé bas 1400-1540) : mur terre cuite (voisinFond),
    // étagères de bouteilles, sol de tomettes, tables à nappe vichy rouge avec fiasque-bougeoir (vraie source), chaises
    // paillées, guirlande d'ampoules. Dessiné par voisinAvant (appelé avec t, avant la façade) : on découpe soi-même
    // aux ouvertures du voisin et on réserve la place de ses trois suspensions (plan 1330).
    voisinAvant(t) {
      const c = V.ctx, L2 = V.L2, P = V.P, nuit = 1 - jourDe(t);   // 10 h : la trattoria est fermée, bougies et guirlande éteintes
      const ouv = () => [L2.vit, L2.porte].forEach(([x0, x1]) => { const [a0, b0] = P(x0, L2.haut, 1000), [a1, b1] = P(x1, L2.bas, 1000); c.rect(a0, b0, a1 - a0, b1 - b0); });
      c.save(); c.beginPath(); ouv(); c.clip();
      const K = 0.5 + 0.08 * nuit;   // la salle est éclairée par ses suspensions chaudes
      // 1. étagères de bouteilles au mur du fond (plan 1700), sauf là où passent les suspensions
      c.save(); c.beginPath(); c.rect(-10000, -10000, 30000, 30000);
      [1380, 1655, 1990].forEach(X => { const [a0, b0] = P(X - 36, 700, 1330), [a1, b1] = P(X + 36, 1012, 1330); c.rect(a0, b0, a1 - a0, b1 - b0); });
      c.clip("evenodd");
      V.plan(1700, () => {
        // soubassement en carreaux de faïence crème (fond de salle de trattoria)
        c.fillStyle = lum("#C8B89A", K * 0.75); c.fillRect(1180, 1300, 1100, 240);
        c.fillStyle = "rgba(0,0,0,0.16)"; for (let y = 1300; y < 1540; y += 30) c.fillRect(1180, y, 1100, 1.5);
        for (let y = 1300, r = 0; y < 1540; y += 30, r++) for (let x = 1180 + (r % 2) * 15; x < 2280; x += 30) c.fillRect(x, y, 1.5, 30);
        c.fillStyle = lum("#7A4A2A", K); c.fillRect(1180, 1294, 1100, 7);
        for (let s = 0; s < 3; s++) {
          const y = 1000 + s * 62;
          c.fillStyle = lum("#5A3A24", K); c.fillRect(1290, y, 700, 9);
          c.fillStyle = "rgba(255,220,170,0.10)"; c.fillRect(1290, y, 700, 1.5);
          for (let k = 0; k < 26; k++) {
            const x = 1302 + k * 26.5 + (V.h(k, s + 60) - 0.5) * 6, haut = 40 + 10 * V.h(k, s + 61);
            const verte = V.h(k, s + 62) > 0.4, teinte = verte ? "#24402C" : V.h(k, s + 63) > 0.5 ? "#4A1A1E" : "#5A3A1C";
            c.fillStyle = lum(teinte, K * 1.1); V.rr(x - 7, y - haut * 0.62, 14, haut * 0.62, 3); c.fill();
            c.fillRect(x - 2.5, y - haut, 5, haut * 0.4);
            c.fillStyle = "rgba(255,226,180,0.30)"; c.fillRect(x - 4.5, y - haut * 0.58, 1.6, haut * 0.4);
            if (V.h(k, s + 64) > 0.55) { c.fillStyle = lum("#E6DCC4", K * 0.9); c.fillRect(x - 6, y - haut * 0.42, 12, 9); }
          }
        }
      });
      c.restore();
      // 2. sol de tomettes (terre cuite), plus clair sous les suspensions
      for (let i = 0; i < 26; i++) for (let j = 0; j < 18; j++) {
        const x = 1190 + i * 40, z = 1000 + j * 39;
        const k = 0.22 + 0.22 * Math.exp(-(((x - 1650) / 420) ** 2) - (((z - 1330) / 220) ** 2)) * (0.9 + 0.2 * V.h(i * 31 + j, 75));
        V.poly([[x, V.SOLB, z], [x + 38.5, V.SOLB, z], [x + 38.5, V.SOLB, z + 37.5], [x, V.SOLB, z + 37.5]], lum(V.h(i * 31 + j, 74) > 0.5 ? "#8A4A2E" : "#7A3E26", k));
      }
      // 3. tables : chaises paillées derrière, nappe à carreaux vichy rouges, fiasque de chianti-bougeoir, verres
      const chaise = (xc, Z, dos) => V.plan(Z, () => {   // chaise paillée de bistrot italien, dossier à deux barreaux
        const k = K * 0.55; c.fillStyle = lum("#4A2E1A", k);
        c.fillRect(xc - 24, 1236, 6, dos ? 304 : 80); c.fillRect(xc + 18, 1236, 6, dos ? 304 : 80);
        [1244, 1270].forEach(y => c.fillRect(xc - 24, y, 48, 7));
        c.fillStyle = "rgba(255,220,170,0.10)"; c.fillRect(xc - 24, 1244, 48, 1.5);
        if (dos) { c.fillStyle = lum("#A8874A", k); c.fillRect(xc - 26, 1388, 52, 10); }   // assise paillée
      });
      const table = (xc, Z, w) => {
        chaise(xc - w * 0.22, Z + 70, false);
        V.poly([[xc - w / 2, DESSUS, Z], [xc + w / 2, DESSUS, Z], [xc + w / 2, DESSUS, Z + 140], [xc - w / 2, DESSUS, Z + 140]], lum("#D8C8B8", K));
        V.plan(Z, () => {
          // pied (bois) sous la nappe
          c.fillStyle = lum("#3A2618", K * 0.8); c.fillRect(xc - w / 2 + 12, NAPPE, 9, 1540 - NAPPE); c.fillRect(xc + w / 2 - 21, NAPPE, 9, 1540 - NAPPE);
          // la nappe vichy : fond blanc, bandes rouges croisées (le croisement plus foncé)
          c.save(); c.beginPath(); c.rect(xc - w / 2 - 4, DESSUS - 1, w + 8, NAPPE - DESSUS + 6); c.clip();
          c.fillStyle = lum("#EEE6DA", K * 1.1); c.fillRect(xc - w / 2 - 4, DESSUS - 1, w + 8, 100);
          c.fillStyle = V.css(V.eclaire("#B8242A", K), 0.55);
          for (let x = xc - w / 2 - 4; x < xc + w / 2 + 4; x += 16) c.fillRect(x, DESSUS - 1, 8, 100);
          for (let y = DESSUS - 1; y < NAPPE + 6; y += 16) c.fillRect(xc - w / 2 - 4, y, w + 8, 8);
          c.fillStyle = "rgba(0,0,0,0.12)"; for (let x = xc - w / 2 + 20; x < xc + w / 2; x += 44) c.fillRect(x, DESSUS + 4, 3, 90);
          c.restore();
          // la fiasque de chianti (paille tressée, col vert), bougie coulée dessus : flamme et halo (la nuit)
          const fx = xc - 8;
          c.fillStyle = lum("#B8904A", K); c.beginPath(); c.ellipse(fx, DESSUS - 18, 17, 17, 0, 0, Math.PI * 2); c.fill();
          c.strokeStyle = "rgba(60,36,14,0.45)"; c.lineWidth = 1.2; for (let y = DESSUS - 32; y < DESSUS - 2; y += 5) { c.beginPath(); c.moveTo(fx - 16, y); c.lineTo(fx + 16, y); c.stroke(); }
          c.fillStyle = lum("#2A4A30", K * 1.1); c.fillRect(fx - 4, DESSUS - 58, 8, 26);
          c.fillStyle = lum("#EEE8DC", K * 1.2); c.fillRect(fx - 3.5, DESSUS - 72, 7, 15); c.fillRect(fx - 6, DESSUS - 60, 3, 8);
          if (nuit > 0.02) {
            const f = 0.92 + 0.08 * Math.sin(t * 21 + xc) * Math.sin(t * 6.7 + xc);
            c.fillStyle = `rgba(255,214,150,${nuit})`; c.beginPath(); c.ellipse(fx, DESSUS - 78 - 3 * f, 2.6, 6.5 * f, 0, 0, Math.PI * 2); c.fill();
            V.halo(fx, DESSUS - 78, 40, [255, 168, 88], 0.6 * nuit * f, 0.5); V.halo(fx, DESSUS - 40, 150, [255, 168, 88], 0.14 * nuit, 0.7);
          }
          // deux verres à vin
          [xc + 22, xc + 44].forEach(x => { c.strokeStyle = `rgba(236,232,224,${0.35 * K + 0.1})`; c.lineWidth = 1.3;
            c.beginPath(); c.moveTo(x - 8, DESSUS - 46); c.quadraticCurveTo(x - 9, DESSUS - 26, x, DESSUS - 24); c.quadraticCurveTo(x + 9, DESSUS - 26, x + 8, DESSUS - 46); c.stroke();
            c.beginPath(); c.moveTo(x, DESSUS - 24); c.lineTo(x, DESSUS - 2); c.moveTo(x - 7, DESSUS - 1); c.lineTo(x + 7, DESSUS - 1); c.stroke(); });
        });
        chaise(xc + w * 0.34, Z - 36, true);   // une chaise côté vitrine (dossier devant)
      };
      [[1860, 1520, 150], [1400, 1380, 160], [1690, 1300, 160]].forEach(([x, Z, w]) => table(x, Z, w));
      // 4. guirlande (plan 1300, devant les suspensions) : fil en chaînette, ampoules rondes
      V.plan(1290, () => {
        const xa = 1236, xb = 2014, ya = 860, fl = 34;
        const yf = (x) => { const u = (x - xa) / (xb - xa); return ya + fl * 4 * u * (1 - u); };
        c.strokeStyle = "#0C0B0A"; c.lineWidth = 1.6; c.beginPath();
        for (let x = xa; x <= xb; x += 10) (x === xa ? c.moveTo(x, yf(x)) : c.lineTo(x, yf(x))); c.stroke();
        for (let i = 0; i < 14; i++) { const x = xa + 30 + i * 55, y = yf(x) + 9;
          c.fillStyle = "#141210"; c.fillRect(x - 2, y - 9, 4, 5);
          c.fillStyle = nuit > 0.02 ? `rgba(255,232,190,${0.35 + 0.6 * nuit})` : lum("#C8C0B0", 0.5); c.beginPath(); c.arc(x, y, 4.2, 0, Math.PI * 2); c.fill();
          V.halo(x, y, 18, [255, 190, 120], 0.8 * nuit, 0.4); V.halo(x, y + 10, 60, [255, 190, 120], 0.08 * nuit, 0.7); }
      });
      c.restore();
    },
  };
})();
