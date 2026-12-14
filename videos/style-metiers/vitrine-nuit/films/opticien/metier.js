/* Opticien pour « Vitrine de nuit » (BRIEF-METIERS-2 § C, 14/12/2026) : Optique Lumen, et Optique Clairvue en face.
   Copié par outils/fabriquer.py dans films/opticien/metier.js. Repères du monde et outils : voir metiers/_modele.js.

   Trois éléments forts :
   1. le mur de montures, au fond : trois pans (laque blanc cassé, montants en chêne clair, étagères en verre), chacun
      éclairé par ses deux réglettes LED verticales ; « la vie » (interieur.vie) : les trois pans s'éteignent l'un
      après l'autre, de gauche à droite (0,35 s d'écart), il ne reste que les suspensions ;
   2. le tourniquet de solaires (colonne à quatre faces), au premier plan à droite : il tourne encore quand on entre
      et s'arrête (frottement), pur du temps ;
   3. le miroir sur pied, au premier plan à gauche : il renvoie la vitrine et la rue de nuit.
   Dans la vitrine (à gauche, contre le meneau, hors du passage de la caméra ; l'affiche des tarifs est à sa gauche) : la colonne lumineuse des solaires (caisson opale),
   qui s'éteint à retour.evt, vue de la rue. Le comptoir commun est redessiné après le parquet (chêne clair).
   Rien ne représente une personne ; chaque lumière a sa source dessinée ; aucun état, aucun hasard (V.h seulement).
*/
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });   // window.VN n'existe qu'une fois la composition lancée
  window.VN_METIERS = window.VN_METIERS || {};

  const LED = [255, 246, 230];      // réglettes LED 4000 K du mur de montures
  const OPALE = [255, 242, 220];    // caisson opale de la colonne de vitrine
  const FROID = [212, 226, 255];    // Clairvue : lumière froide (barres LED suspendues)
  const BAIES = [[150, 380], [425, 655], [700, 930]];          // les trois pans du mur de montures (plan Z 1860)
  const MONTANTS = [[128, 150], [380, 425], [655, 700], [930, 952]];
  const TOUR = { X: 694, Z: 1560, R: 46 };                       // tourniquet de solaires
  const MIR = { X: 432, Z: 1480 };                               // miroir sur pied
  const COL = { x0: 196, x1: 272, Z: 1060 };   // bord droit vu de la rue (≈ x 285) avant le meneau (295)                     // colonne lumineuse de la vitrine (hors de l'axe x 540)

  // les montures : formes variées, matières réelles, couleurs sobres
  const MONTURES = [
    { f: "pantos", a: 14, b: 11.5, mat: "acetate", coul: "#141416" },
    { f: "rect", a: 15, b: 9.5, mat: "ecaille", coul: "#6E4220" },
    { f: "rond", a: 12.5, b: 12, mat: "metal", coul: "#C9A45C" },
    { f: "papillon", a: 15, b: 10, mat: "acetate", coul: "#4E1C24" },
    { f: "carre", a: 14.5, b: 11, mat: "acetate", coul: "#1E2A44" },
    { f: "aviateur", a: 15, b: 12, mat: "metal", coul: "#B8BCC2" },
    { f: "pantos", a: 14, b: 11, mat: "cristal", coul: "#D8D2C6" },
    { f: "rect", a: 15.5, b: 9, mat: "metal", coul: "#2A2A2E" },
    { f: "pantos", a: 14, b: 11.5, mat: "ecaille", coul: "#8A5A2A" },
    { f: "rond", a: 12.5, b: 12, mat: "acetate", coul: "#34402F" },
  ];
  const VIVES = ["#C8322E", "#2A5CC8", "#E2B22A", "#2E8A5A", "#D86A9A", "#E07A2A", "#141416", "#6A3AA8"];   // Clairvue
  // les solaires : verres teintés en dégradé (haut plus sombre)
  const SOLAIRES = [
    { f: "aviateur", a: 15, b: 12.5, mat: "metal", coul: "#C9A45C", sol: "#2F3A2C" },
    { f: "carre", a: 15, b: 12, mat: "acetate", coul: "#141416", sol: "#26282C" },
    { f: "papillon", a: 15.5, b: 11, mat: "ecaille", coul: "#6E4220", sol: "#4A3020" },
    { f: "rond", a: 13, b: 12.5, mat: "metal", coul: "#B8BCC2", sol: "#2A3A4E" },
    { f: "pantos", a: 14.5, b: 12, mat: "acetate", coul: "#5A3A2A", sol: "#3E2C20" },
  ];

  // contour d'un verre : super-ellipse déformée selon la forme ; sens −1 = verre gauche, +1 = verre droit
  function verre(c, cx, a, b, f, sens) {
    const n = { rond: 2, pantos: 2.5, rect: 4, carre: 5.5, papillon: 3, aviateur: 2.3 }[f] || 2.5;
    c.beginPath();
    for (let i = 0; i <= 44; i++) {
      const th = i / 44 * Math.PI * 2, cs = Math.cos(th), sn = Math.sin(th);
      let x = a * Math.sign(cs) * Math.pow(Math.abs(cs), 2 / n), y = b * Math.sign(sn) * Math.pow(Math.abs(sn), 2 / n);
      const ext = x * sens / a;                                    // 1 côté branche, −1 côté nez
      if (f === "pantos" && y < 0) y *= 0.82;
      if (f === "papillon") { if (y < 0) y -= 0.5 * b * Math.pow(Math.max(0, ext), 2); else y *= 0.86; }
      if (f === "aviateur" && y > 0) { y *= 1.22; x -= sens * 0.25 * a * (y / (1.22 * b)); }
      i ? c.lineTo(cx + x, y) : c.moveTo(cx + x, y);
    }
    c.closePath();
  }

  // une paire de lunettes vue de face, branches repliées derrière les verres ; (X, Y) = milieu du pont, au niveau du
  // centre des verres ; k = lumière reçue ; dos = lumière qui traverse les verres par derrière (caisson opale)
  function lunettes(c, X, Y, m, k, dos = 0) {
    const css = V.css, ecl = V.eclaire;
    const met = m.mat === "metal", a = m.a, b = m.b, g = (met ? 0.52 : 0.42) * a, d = a + g / 2;
    const ep = met ? 1.7 : 3.6;
    const coul = m.mat === "cristal" ? `rgba(226,222,212,${0.35 + 0.4 * Math.min(1, k)})` : css(ecl(m.coul, Math.max(0.04, k)));
    c.save(); c.translate(X, Y); c.lineJoin = "round"; c.lineCap = "round";
    // branches repliées, vues à travers les verres
    c.save(); c.globalAlpha = 0.5; c.strokeStyle = m.mat === "cristal" ? coul : css(ecl(m.coul, Math.max(0.03, k * 0.7))); c.lineWidth = met ? 1.1 : 1.6;
    c.beginPath(); c.moveTo(-d - a, -0.55 * b); c.quadraticCurveTo(-0.2 * d, -0.42 * b, 0.55 * d, -0.36 * b); c.stroke();
    c.beginPath(); c.moveTo(d + a, -0.5 * b); c.quadraticCurveTo(0.2 * d, -0.3 * b, -0.55 * d, -0.24 * b); c.stroke(); c.restore();
    // verres
    [-1, 1].forEach(s => {
      verre(c, s * d, a, b, m.f, s);
      if (m.sol) {
        const gv = c.createLinearGradient(0, -b, 0, b * 1.2), t0 = ecl(m.sol, 0.25 + 0.5 * k + 1.6 * dos), t1 = ecl(m.sol, 0.6 + 0.8 * k + 3.0 * dos);
        gv.addColorStop(0, css(t0, 0.97)); gv.addColorStop(1, css(t1, 0.9)); c.fillStyle = gv;
      } else c.fillStyle = `rgba(236,240,240,${0.05 + 0.08 * Math.min(1, k)})`;
      c.fill();
    });
    // cerclage (acétate épais, métal fin, écaille mouchetée, cristal translucide)
    [-1, 1].forEach(s => {
      verre(c, s * d, a, b, m.f, s); c.lineWidth = ep; c.strokeStyle = coul; c.stroke();
      if (m.mat === "ecaille") {
        c.lineWidth = ep * 0.8; c.setLineDash([5, 3, 2, 4]); c.lineDashOffset = s * 3; c.strokeStyle = css(ecl("#2E1A0C", Math.max(0.05, k)), 0.75); c.stroke();
        c.lineWidth = ep * 0.45; c.setLineDash([2, 9, 3, 7]); c.lineDashOffset = 4 + s * 2; c.strokeStyle = css(ecl("#A8743A", Math.max(0.05, k)), 0.55); c.stroke(); c.setLineDash([]);
      }
      if (m.mat === "cristal") { c.lineWidth = 1; c.strokeStyle = `rgba(255,255,255,${0.12 + 0.3 * Math.min(1, k)})`; c.stroke(); }
    });
    // pont et tenons
    c.strokeStyle = coul;
    if (met) {
      c.lineWidth = ep; c.beginPath(); c.moveTo(-g / 2 - 1, -0.38 * b); c.quadraticCurveTo(0, -0.72 * b, g / 2 + 1, -0.38 * b); c.stroke();
      if (m.f === "aviateur") { c.beginPath(); c.moveTo(-d + 0.2 * a, -b * 0.98); c.lineTo(d - 0.2 * a, -b * 0.98); c.stroke(); }
      c.fillStyle = `rgba(230,232,228,${0.25 + 0.4 * Math.min(1, k)})`;                // plaquettes
      [-1, 1].forEach(s => { c.beginPath(); c.ellipse(s * (g / 2 + 2.2), 0.3 * b, 1.6, 2.8, 0, 0, Math.PI * 2); c.fill(); });
    } else { c.lineWidth = ep * 1.1; c.beginPath(); c.moveTo(-g / 2 - 1.5, -0.3 * b); c.quadraticCurveTo(0, -0.62 * b, g / 2 + 1.5, -0.3 * b); c.stroke(); }
    c.fillStyle = coul;
    const yt = m.f === "papillon" ? -0.95 * b : -0.62 * b;
    c.fillRect(-d - a - 3, yt, 5, met ? 2.2 : 3.8); c.fillRect(d + a - 2, yt, 5, met ? 2.2 : 3.8);
    // reflet sur le verre (lumière de face)
    c.strokeStyle = `rgba(255,255,255,${0.10 + 0.32 * Math.min(1, k)})`; c.lineWidth = 1.2;
    [-1, 1].forEach(s => { c.beginPath(); c.arc(s * d - a * 0.18, -b * 0.05, Math.min(a, b) * 0.62, Math.PI * 1.08, Math.PI * 1.42); c.stroke(); });
    c.restore();
  }

  // le tourniquet tourne encore quand on entre (on vient de le lancer), puis s'arrête par frottement (pur du temps)
  function angleTour(t) {
    const t0 = V.MZ.interieur.legende - 0.5, w0 = 1.3, kf = 0.55, fin = 0.35;
    return t >= t0 ? fin - (w0 / kf) * Math.exp(-kf * (t - t0)) : fin - w0 / kf + w0 * (t - t0);
  }

  window.VN_METIERS["opticien"] = {
    murCouleur: "#2E2A26",
    enseigne: { fond: "#14181F", capitales: true },
    store: "#26303E",
    affiche: ["TARIFS", 6],                 // le titre long débordait de la feuille (84 px) : « TIERS PAYANT » passe sur la porte (facade)
    horaires: ["MAR – SAM", "9 h 30 – 19 h"],
    voisinFond: "#2C3136",
    // vitrine transparente (15/12) : brise-vue sablé bas seulement (1400-1540), les murs de montures se voient de la rue
    G: { x0: 0, x1: 1080, vit: [70, 760], porte: [790, 1010], haut: 840, depoli: 1400, bas: 1540 },

    lumieres(t, c) {
      const vie = c.m.interieur.vie, a = c.a;
      // pan par pan : coupure franche (0,08 s) ; ils se rallument un autre soir (résultat), dans le même ordre
      const pan = (d) => V.cl(1 - V.marche(t, vie + d, 0.08) + V.marche(t, a + 0.25 * d, 0.3)) * c.ouvert * c.fin;
      return { b: [pan(0), pan(0.35), pan(0.7)], pv: V.cl(1 - V.marche(t, c.evt, 0.08) + V.marche(t, a, 0.4)) * c.fin };
    },

    // taches sur le verre sablé : un pan de montures = une source ; la colonne opale de la vitrine
    sources(Lm) {
      return [[265, 1150, 1860, LED, 230, 0.32 * Lm.b[0]], [540, 1150, 1860, LED, 230, 0.32 * Lm.b[1]], [815, 1150, 1860, LED, 230, 0.32 * Lm.b[2]],
              [234, 1260, 1060, OPALE, 150, 0.55 * Lm.pv]];
    },

    // le mur de montures (plan Z 1860 déjà ouvert)
    mur(t, Lm) {
      const c = V.ctx, css = V.css, ecl = V.eclaire, halo = V.halo, p1 = Lm.p1, B = Lm.b;
      const moy = (B[0] + B[1] + B[2]) / 3;
      // corniche haute en chêne au-dessus des trois pans
      c.fillStyle = css(ecl("#9C7A52", 0.06 + 0.2 * p1 + 0.25 * moy)); c.fillRect(120, 902, 840, 22);
      c.fillStyle = "rgba(0,0,0,0.35)"; c.fillRect(120, 924, 840, 3);
      BAIES.forEach(([x0, x1], i) => {
        const e = B[i], kb = 0.02 + 0.03 * p1 + 0.86 * e, w = x1 - x0;
        // fond laqué blanc cassé, plus clair près des réglettes
        c.fillStyle = css(ecl("#E2DDD3", kb * 0.72)); c.fillRect(x0, 927, w, 413);
        const gl = c.createLinearGradient(x0, 0, x1, 0);
        gl.addColorStop(0, `rgba(255,248,236,${0.10 * e})`); gl.addColorStop(0.5, "rgba(0,0,0,0.10)"); gl.addColorStop(1, `rgba(255,248,236,${0.10 * e})`);
        c.fillStyle = gl; c.fillRect(x0, 927, w, 413);
        // six étagères en verre ; trois montures par étagère
        for (let r = 0; r < 6; r++) {
          const ys = 1000 + 62 * r;
          for (let j = 0; j < 3; j++) {
            const n = i * 18 + r * 3 + j, mo = MONTURES[Math.floor(V.h(n, 31) * MONTURES.length)];
            lunettes(c, x0 + w * (j + 0.5) / 3 + (V.h(n, 32) - 0.5) * 6, ys - mo.b - 4, mo, 0.04 + 0.05 * p1 + 0.9 * e);
          }
          // la tablette de verre : chant verdâtre éclairé, ombre portée légère
          c.fillStyle = `rgba(150,190,175,${0.25 + 0.45 * e})`; c.fillRect(x0 + 4, ys, w - 8, 2.5);
          c.fillStyle = `rgba(255,255,255,${0.06 + 0.3 * e})`; c.fillRect(x0 + 4, ys, w - 8, 1);
          c.fillStyle = "rgba(0,0,0,0.10)"; c.fillRect(x0 + 4, ys + 2.5, w - 8, 5);
        }
        // pan éteint : il tombe dans l'ombre (les suspensions n'éclairent plus guère que le bas du mur)
        if (e < 0.99) {
          const go = c.createLinearGradient(0, 927, 0, 1340);
          go.addColorStop(0, `rgba(6,5,4,${0.86 * (1 - e)})`); go.addColorStop(1, `rgba(6,5,4,${0.66 * (1 - e)})`);
          c.fillStyle = go; c.fillRect(x0, 927, w, 413);
        }
        // les deux réglettes LED verticales du pan (vraies sources), sur les chants des montants
        [x0 + 1, x1 - 6].forEach(x => {
          c.fillStyle = css(ecl("#FFF6E8", 0.1 + 0.9 * e)); c.fillRect(x, 930, 5, 408);
          halo(x + 2.5, 1134, 46, LED, 0.55 * e, 0.5, 4.6);
        });
        halo((x0 + x1) / 2, 1134, 150, LED, 0.16 * e, 0.8, 1.6);
      });
      // montants en chêne clair (fil du bois vertical)
      MONTANTS.forEach(([x0, x1], i) => {
        const eg = i > 0 ? B[i - 1] : 0, ed = i < 3 ? B[i] : 0, k = 0.06 + 0.22 * p1 + 0.3 * Math.max(eg, ed);
        c.fillStyle = css(ecl("#B58E60", k)); c.fillRect(x0, 902, x1 - x0, 638);
        c.fillStyle = css(ecl("#8E6A44", k)); for (let q = 0; q < 3; q++) c.fillRect(x0 + 4 + q * (x1 - x0 - 8) / 3, 930, 1, 400);
      });
      // meubles à tiroirs sous les pans (chêne, poignées laiton)
      const kc = 0.05 + 0.25 * p1 + 0.25 * moy;
      c.fillStyle = css(ecl("#A8845A", kc)); c.fillRect(150, 1340, 780, 200);
      c.fillStyle = css(ecl("#C9A878", kc * 1.2)); c.fillRect(146, 1340, 788, 8);
      c.fillStyle = "rgba(0,0,0,0.32)";
      BAIES.forEach(([x0, x1]) => { for (let q = 0; q < 2; q++) c.fillRect(x0, 1410 + q * 60, x1 - x0, 2); c.fillRect((x0 + x1) / 2, 1348, 2, 192); });
      c.fillStyle = css(ecl("#B89050", 0.15 + 0.45 * p1 + 0.3 * moy));
      BAIES.forEach(([x0, x1]) => { for (let q = 0; q < 3; q++) { c.fillRect((x0 * 3 + x1) / 4 - 10, 1374 + q * 60, 20, 3); c.fillRect((x0 + x1 * 3) / 4 - 10, 1374 + q * 60, 20, 3); } });
      c.fillStyle = "rgba(0,0,0,0.5)"; c.fillRect(150, 1528, 780, 12);   // plinthe en retrait
    },

    objets(t, Lm) {
      const c = V.ctx, css = V.css, ecl = V.eclaire, halo = V.halo, poly = V.poly, plan = V.plan, P = V.P, SOLB = V.SOLB;
      const p1 = Lm.p1, p2 = Lm.p2, B = Lm.b, moy = (B[0] + B[1] + B[2]) / 3;
      // parquet en chêne clair (lames dans le sens de la profondeur), vitrifié : reflet doux des pans allumés
      const amb = 0.05 + 0.02 * (p1 + p2), kp = amb + 0.10 * p1 + 0.08 * moy;
      poly([[40, SOLB, 1000], [1040, SOLB, 1000], [1040, SOLB, 1860], [40, SOLB, 1860]], css(ecl("#7A5C3E", kp)));
      for (let x = 40, q = 0; x < 1040; x += 58, q++) {
        poly([[x, SOLB, 1000], [x + 1.6, SOLB, 1000], [x + 1.6, SOLB, 1860], [x, SOLB, 1860]], "rgba(20,12,6,0.45)");
        const zj = 1100 + 180 * V.h(q, 41);                         // joints de bout, décalés
        poly([[x, SOLB, zj], [x + 58, SOLB, zj], [x + 58, SOLB, zj + 3], [x, SOLB, zj + 3]], "rgba(20,12,6,0.35)");
        poly([[x, SOLB, zj + 330], [x + 58, SOLB, zj + 330], [x + 58, SOLB, zj + 333], [x, SOLB, zj + 333]], "rgba(20,12,6,0.35)");
      }
      BAIES.forEach(([x0, x1], i) => { const [x, y, s] = P((x0 + x1) / 2, SOLB, 1790); halo(x, y, 150 * s, LED, 0.10 * B[i], 0.6, 0.35); });
      // le comptoir commun, redessiné par-dessus le parquet (même place, même bois)
      const kB = 0.14 + 0.45 * p1;
      poly([[830, 1240, 1500], [1030, 1240, 1500], [1030, 1240, 1580], [830, 1240, 1580]], css(ecl("#6B4A33", kB * 1.1)));
      plan(1500, () => {
        c.fillStyle = css(ecl("#4A3324", kB)); c.fillRect(830, 1240, 200, 300);
        c.fillStyle = css(ecl("#7A563C", kB * 1.2)); c.fillRect(830, 1240, 200, 6);
        for (let k = 1; k < 6; k++) { c.fillStyle = css(ecl("#3A281C", kB)); c.fillRect(830 + k * 33.3, 1252, 2, 288); }
      });

      // ── le tourniquet de solaires : colonne carrée, quatre faces en laque claire, cinq paires par face ──
      plan(TOUR.Z, () => {
        const { X, R } = TOUR, k = 0.07 + 0.5 * p1 + 0.15 * B[2], phi = angleTour(t);
        // pied : disque lesté et tube chromé
        c.fillStyle = css(ecl("#1A1A1E", 0.6)); c.beginPath(); c.ellipse(X, 1530, 62, 10, 0, 0, Math.PI * 2); c.fill();
        c.fillStyle = css(ecl("#3A3A40", k)); c.beginPath(); c.ellipse(X, 1527, 58, 7, 0, Math.PI, 2 * Math.PI); c.fill();
        const gt = c.createLinearGradient(X - 8, 0, X + 8, 0);
        gt.addColorStop(0, css(ecl("#7A7E86", k))); gt.addColorStop(0.4, css(ecl("#E4E6EA", k * 1.3))); gt.addColorStop(1, css(ecl("#5A5E66", k)));
        c.fillStyle = gt; c.fillRect(X - 7, 1450, 14, 78);
        // faces visibles (normale tournée vers nous), de la plus fuyante à la plus frontale
        const faces = [0, 1, 2, 3].map(j => phi + j * Math.PI / 2).filter(be => Math.cos(be) > 0.02).sort((u, v) => Math.cos(u) - Math.cos(v));
        faces.forEach(be => {
          const cb = Math.cos(be), xc = X + R * Math.sin(be), kf = k * (0.45 + 0.55 * cb);
          c.save(); c.translate(xc, 0); c.scale(cb, 1);
          c.fillStyle = css(ecl("#E6E2DA", kf)); c.fillRect(-R, 1090, 2 * R, 360);
          c.fillStyle = "rgba(0,0,0,0.12)"; c.fillRect(-R, 1090, 3, 360); c.fillRect(R - 3, 1090, 3, 360);
          for (let r = 0; r < 4; r++) {
            const so = SOLAIRES[(r + Math.round(be / (Math.PI / 2)) * 2 + 20) % SOLAIRES.length];
            c.fillStyle = css(ecl("#B8BCC2", kf)); c.fillRect(-4, 1150 + r * 82, 8, 4);      // crochet
            lunettes(c, 0, 1136 + r * 82, so, kf * 1.1);
          }
          c.restore();
        });
        // chapeau
        c.fillStyle = css(ecl("#1E1E22", 0.5 + 0.3 * k)); c.fillRect(X - R - 4, 1078, 2 * R + 8, 14);
        c.fillStyle = `rgba(255,240,220,${0.06 + 0.12 * p1})`; c.fillRect(X - R - 4, 1078, 2 * R + 8, 2);
      });

      // ── le miroir sur pied : glace ovale cerclée de laiton, tournée vers nous ; elle renvoie ce qui est devant elle :
      //    la vitrine et la rue de nuit (sombre, bleutée), le meneau, le lampadaire (point chaud), et sur son bord gauche
      //    la lueur des réglettes du pan voisin (qui s'éteint avec lui) ──
      plan(MIR.Z, () => {
        const X = MIR.X, k = 0.07 + 0.5 * p1 + 0.15 * B[0], yc = 1206, ry = 62, rx = 46;
        c.fillStyle = css(ecl("#1A1A1E", 0.6)); c.beginPath(); c.ellipse(X, 1532, 48, 8, 0, 0, Math.PI * 2); c.fill();
        const gt = c.createLinearGradient(X - 6, 0, X + 6, 0);
        gt.addColorStop(0, css(ecl("#7A7E86", k))); gt.addColorStop(0.4, css(ecl("#E4E6EA", k * 1.3))); gt.addColorStop(1, css(ecl("#5A5E66", k)));
        c.fillStyle = gt; c.fillRect(X - 4.5, yc + ry + 14, 9, 1528 - yc - ry - 14);
        // fourche en laiton qui tient la glace par ses côtés (pivots)
        c.strokeStyle = css(ecl("#A8843E", k * 1.1)); c.lineWidth = 5; c.lineCap = "round";
        c.beginPath(); c.ellipse(X, yc, rx + 7, ry + 9, 0, 0, Math.PI); c.stroke();
        c.fillStyle = css(ecl("#2A2A2E", k)); c.fillRect(X - 7, yc + ry + 6, 14, 10);
        // épaisseur (tranche) puis cerclage laiton
        c.fillStyle = css(ecl("#5A4420", k * 0.8)); c.beginPath(); c.ellipse(X + 5, yc, rx, ry, 0, 0, Math.PI * 2); c.fill();
        c.fillStyle = css(ecl("#C29C52", k * 1.25)); c.beginPath(); c.ellipse(X, yc, rx, ry, 0, 0, Math.PI * 2); c.fill();
        c.save(); c.beginPath(); c.ellipse(X, yc, rx - 5, ry - 5, 0, 0, Math.PI * 2); c.clip();
        // la nuit de la rue, vue à travers la vitrine : bleu nuit, plus clair en haut (ciel et façades d'en face)
        const gn = c.createLinearGradient(0, yc - ry, 0, yc + ry);
        gn.addColorStop(0, "rgb(34,40,58)"); gn.addColorStop(0.55, "rgb(16,19,30)"); gn.addColorStop(1, "rgb(10,11,18)");
        c.fillStyle = gn; c.fillRect(X - rx, yc - ry, 2 * rx, 2 * ry);
        // le cadre de la vitrine et le meneau, en reflet (noirs) ; le trottoir, un peu plus clair, en bas
        c.fillStyle = "rgba(4,4,8,0.9)"; c.fillRect(X - 8, yc - ry, 7, 2 * ry); c.fillRect(X - rx, yc - 34, 2 * rx, 6);
        c.fillStyle = "rgba(60,58,66,0.35)"; c.fillRect(X - rx, yc + 30, 2 * rx, 3);
        // le lampadaire de la rue : petit point chaud et son halo
        c.fillStyle = "rgba(255,232,196,0.9)"; c.beginPath(); c.arc(X + 20, yc - 40, 2, 0, Math.PI * 2); c.fill();
        halo(X + 20, yc - 40, 14, [255, 226, 180], 0.5, 0.4);
        // lueur des réglettes du pan de gauche, rasante sur le bord de la glace
        const gl = c.createLinearGradient(X - rx, 0, X - rx + 34, 0);
        gl.addColorStop(0, `rgba(255,244,226,${0.42 * B[0]})`); gl.addColorStop(1, "rgba(255,244,226,0)");
        c.fillStyle = gl; c.fillRect(X - rx, yc - ry, 34, 2 * ry);
        // voile du verre : un trait de lumière en biais
        c.fillStyle = `rgba(255,255,255,${0.04 + 0.05 * p1})`; c.beginPath(); c.moveTo(X - 14, yc - ry); c.lineTo(X + 6, yc - ry); c.lineTo(X - rx, yc + 30); c.lineTo(X - rx, yc - 6); c.closePath(); c.fill();
        c.restore();
      });

      // ── sur le comptoir (vu de la rue par la porte) : un plateau de présentation en cuir avec deux montures ──
      plan(1502, () => {
        const kt = 0.1 + 0.55 * p1;
        c.fillStyle = css(ecl("#2A2420", kt)); V.rr(862, 1222, 132, 18, 3); c.fill();
        c.fillStyle = css(ecl("#5A3A26", kt)); V.rr(866, 1225, 124, 12, 2); c.fill();
        lunettes(c, 896, 1222, MONTURES[1], kt); lunettes(c, 960, 1222, MONTURES[2], kt);
      });
    },

    // façade : vitrophanie « TIERS PAYANT · MUTUELLES » sur la porte, au-dessus des horaires (le bas de la porte est sablé) (plan Z 1000 déjà ouvert)
    facade(t, Lm) {
      const c = V.ctx, e = Lm.ens;
      c.save(); c.textAlign = "center"; c.fillStyle = `rgba(240,236,228,${0.40 + 0.25 * e})`;
      c.font = '11px "Geist"'; c.letterSpacing = "2px"; c.fillText("TIERS PAYANT", 901, 944);
      c.letterSpacing = "1px"; c.font = '10px "Geist"'; c.fillText("MUTUELLES", 901, 960);
      c.fillRect(872, 970, 56, 1);
      c.restore();
    },

    // le plafond : les deux suspensions communes (l'ampoule de la fin), puis la colonne lumineuse de la vitrine, qui
    // est DEVANT elles (Z 1060) et doit donc être dessinée après
    plafond(t, Lm) {
      const c = V.ctx, css = V.css, ecl = V.eclaire, halo = V.halo, p1 = Lm.p1;
      V.suspension(V.SUSP1, Lm.p1); V.suspension(V.SUSP2, Lm.p2);
      // ── la colonne lumineuse des solaires, dans la vitrine (à gauche du meneau, loin du passage de la caméra) ──
      V.plan(COL.Z, () => {
        const { x0, x1 } = COL, pv = Lm.pv, w = x1 - x0, xm = (x0 + x1) / 2;
        c.fillStyle = "#0E0E11"; c.fillRect(x0 - 6, 872, w + 12, 668);                 // profil alu noir
        // le caisson opale : c'est lui, la source
        const go = c.createLinearGradient(x0, 0, x1, 0), ko = 0.06 + 0.94 * pv;
        go.addColorStop(0, css(ecl("#F6EAD6", ko * 0.85))); go.addColorStop(0.5, css(ecl("#FFF6E6", ko))); go.addColorStop(1, css(ecl("#F6EAD6", ko * 0.85)));
        c.fillStyle = go; c.fillRect(x0, 916, w, 590);
        // bandeau du haut : « SOLAIRES » en lettres découpées
        c.fillStyle = "#16161A"; c.fillRect(x0, 880, w, 36);
        c.save(); c.textAlign = "center"; c.font = '10px "Geist"'; c.letterSpacing = "2px";
        c.fillStyle = css(ecl("#F4EAD8", 0.14 + 0.86 * pv)); c.fillText("SOLAIRES", xm + 1, 903); c.restore();
        // tablettes en verre et une paire par tablette, en contre-jour
        for (let r = 0; r < 5; r++) {
          const ys = 1000 + r * 112;
          c.fillStyle = `rgba(160,200,190,${0.35 + 0.4 * pv})`; c.fillRect(x0 + 6, ys, w - 12, 3);
          c.save(); c.translate(xm, ys - 15); c.scale(0.82, 0.82); lunettes(c, 0, 0, SOLAIRES[(r * 3 + 1) % SOLAIRES.length], 0.05 + 0.2 * p1, 0.35 * pv); c.restore();
        }
        c.fillStyle = "#16161A"; c.fillRect(x0, 1506, w, 34);                           // socle
        halo(xm, 1200, 90, OPALE, 0.30 * pv, 0.6, 3.6);
        halo(xm, 900, 90, OPALE, 0.18 * pv, 0.5, 0.6);
      });
    },

    // le voisin d'en face, Optique Clairvue : mur du fond (plan Z 1700 déjà ouvert) : longues tablettes blanches à
    // chant lumineux froid, montures de couleurs vives, meubles bas laqués blancs
    voisin(t) {
      const c = V.ctx, css = V.css, ecl = V.eclaire, halo = V.halo;
      c.fillStyle = css(ecl("#D9DDE2", 0.42)); c.fillRect(1260, 950, 940, 330);
      for (let r = 0; r < 5; r++) {
        const ys = 1010 + r * 62;
        for (let j = 0; j < 12; j++) {
          const n = r * 12 + j, mo = MONTURES[Math.floor(V.h(n, 51) * MONTURES.length)];
          lunettes(c, 1310 + j * 76, ys - mo.b - 4, Object.assign({}, mo, { coul: VIVES[Math.floor(V.h(n, 52) * VIVES.length)], mat: mo.mat === "ecaille" ? "acetate" : mo.mat }), 0.75);
        }
        c.fillStyle = "rgba(235,245,255,0.9)"; c.fillRect(1270, ys, 920, 3);              // chant lumineux de la tablette
        halo(1730, ys + 2, 480, FROID, 0.09, 0.6, 0.05);
      }
      c.fillStyle = css(ecl("#E4E7EA", 0.4)); c.fillRect(1260, 1300, 940, 240);           // meubles bas laqués
      c.fillStyle = "rgba(0,0,0,0.16)"; for (let x = 1260; x < 2200; x += 118) c.fillRect(x, 1300, 2, 240);
      c.fillRect(1260, 1300, 940, 3); c.fillRect(1260, 1528, 940, 12);
      c.fillStyle = css(ecl("#9AA2AA", 0.5)); for (let x = 1260; x < 2200; x += 118) c.fillRect(x + 44, 1330, 30, 3);
      halo(1720, 1100, 700, FROID, 0.12, 0.8, 0.5);
    },

    // devant son mur : carrelage clair froid, deux îlots blancs à gradins chargés de montures, barres LED suspendues
    voisinAvant(t) {
      const c = V.ctx, css = V.css, ecl = V.eclaire, halo = V.halo, plan = V.plan, poly = V.poly, P = V.P, L2 = V.L2, SOLB = V.SOLB;
      c.save(); c.beginPath();
      [L2.vit, L2.porte].forEach(([x0, x1]) => { const [a0, b0] = P(x0, L2.haut, 1000), [a1, b1] = P(x1, L2.bas, 1000); c.rect(a0, b0, a1 - a0, b1 - b0); });
      c.clip();
      // carrelage grand format gris clair, joints fins
      poly([[1220, SOLB, 1000], [2220, SOLB, 1000], [2220, SOLB, 1700], [1220, SOLB, 1700]], css(ecl("#B4B9BE", 0.36)));
      for (let x = 1220; x <= 2220; x += 100) poly([[x, SOLB, 1000], [x + 1.5, SOLB, 1000], [x + 1.5, SOLB, 1700], [x, SOLB, 1700]], "rgba(40,46,54,0.35)");
      for (let z = 1100; z < 1700; z += 100) poly([[1220, SOLB, z], [2220, SOLB, z], [2220, SOLB, z + 2], [1220, SOLB, z + 2]], "rgba(40,46,54,0.35)");
      { const [x, y, s] = P(1720, SOLB, 1600); halo(x, y, 600 * s, FROID, 0.10, 0.6, 0.3); }
      // îlots : socle en retrait, plateau blanc (dessus en perspective), deux gradins d'acrylique, montures
      [[1450, 1380], [1930, 1350]].forEach(([X, Z], q) => {
        poly([[X - 110, 1360, Z], [X + 110, 1360, Z], [X + 110, 1360, Z + 110], [X - 110, 1360, Z + 110]], css(ecl("#F0F2F4", 0.62)));
        plan(Z, () => {
          c.fillStyle = css(ecl("#D8DCE0", 0.42)); c.fillRect(X - 92, 1376, 184, 164);           // socle
          c.fillStyle = "rgba(0,0,0,0.18)"; c.fillRect(X - 92, 1376, 184, 6);
          c.fillStyle = css(ecl("#EEF0F2", 0.55)); c.fillRect(X - 110, 1360, 220, 16);           // chant du plateau
          // gradins d'acrylique transparent (chants clairs)
          c.fillStyle = "rgba(220,235,245,0.16)"; c.fillRect(X - 80, 1318, 160, 42); c.fillRect(X - 52, 1280, 104, 38);
          c.fillStyle = "rgba(235,245,255,0.6)"; c.fillRect(X - 80, 1318, 160, 2); c.fillRect(X - 52, 1280, 104, 2);
          const pos = [[-52, 1347], [0, 1347], [52, 1347], [-26, 1307], [26, 1307], [0, 1268]];
          pos.forEach(([dx, y], u) => {
            const n = 100 + q * 10 + u, mo = MONTURES[Math.floor(V.h(n, 53) * MONTURES.length)];
            lunettes(c, X + dx, y - mo.b + 6, Object.assign({}, mo, { coul: VIVES[Math.floor(V.h(n, 54) * VIVES.length)], mat: "acetate" }), 0.7);
          });
        });
      });
      // barres LED suspendues (froides) : vraies sources
      [[1520, 1460], [1840, 1420]].forEach(([X, Z]) => plan(Z, () => {
        c.fillStyle = "#0C0C0E"; c.fillRect(X - 120, V.PLAF, 1.5, 880 - V.PLAF); c.fillRect(X + 118, V.PLAF, 1.5, 880 - V.PLAF);
        c.fillStyle = "#1A1C20"; c.fillRect(X - 130, 878, 260, 8);
        c.fillStyle = css(ecl("#F2F6FF", 1)); c.fillRect(X - 126, 886, 252, 4);
        halo(X, 890, 220, FROID, 0.40, 0.6, 0.35);
      }));
      c.restore();
    },
  };
})();
