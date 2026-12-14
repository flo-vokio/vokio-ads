/* « Vitrine de nuit » · toiletteur : Toilettage Pompon (BRIEF-METIERS-2 § B et C, 14/12/2026).
   Copié par outils/fabriquer.py dans films/toiletteur/metier.js ; API décrite dans _modele.js.

   Un vrai salon de toilettage canin, le soir, le chien vient de repartir (aucun animal, aucun personnage n'est dessiné) :
   - au fond à gauche, la baignoire de toilettage surélevée en inox : cuve profonde sur pieds, rebord roulé, porte
     latérale, grille au fond, col de cygne et douchette sur flexible, flacons et serviettes sur la tablette ;
   - au centre, la table de toilettage (tapis caoutchouc, ciseaux élévateurs) et sa potence : bras en L, boucle de
     maintien vide ; au-dessus, la lampe émaillée de la table (vraie source) ;
   - à droite, le séchoir sur pied (souffleur) : gros corps bas sur roulettes, gaine annelée, buse plate sur bras articulé ;
   - mur carrelé de faïence blanche, patères et laisses au-dessus de la baignoire, gamelle inox au sol.
   Événements : retour.evt (vu de la rue) : la lampe de la table s'éteint (la séance est finie) ;
   interieur.vie : le séchoir s'arrête (voyant qui s'éteint, gaine qui s'affaisse) et la boucle de la potence, que le souffle écartait, revient en se balançant puis s'immobilise.
   Le voisin, Patte & Poil : boutique-salon aux murs vert sauge, étagères de chêne, accessoires, panier en osier. */
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });   // window.VN n'existe qu'une fois la composition lancée
  window.VN_METIERS = window.VN_METIERS || {};

  const LAMPE = [575, 884, 1645];            // ampoule de la lampe émaillée au-dessus de la table
  const BLANC = [250, 238, 214];             // sa lumière (ampoule chaude, plus blanche que les suspensions)
  const VERT = [110, 255, 150];              // voyant du séchoir
  const TAB = { x0: 420, x1: 720, y: 1330, z0: 1590, z1: 1700 };    // plateau de la table de toilettage
  const POT = { x: 444, z: 1692, haut: 1052, bout: 566 };           // potence : mât à l'angle arrière gauche, bras en L
  const SX = 788, SZ = 1720;                 // séchoir sur pied : axe du corps, profondeur
  const lum = (c, k) => V.css(V.eclaire(c, k));

  // ---------- inox brossé : dégradé + fines rayures à graine fixe ----------
  function inox(c, x, y, w, hh, k, g0) {
    const g = c.createLinearGradient(x, 0, x + w, 0);
    g.addColorStop(0, lum("#8C9196", k)); g.addColorStop(0.3, lum("#C9CDD1", k)); g.addColorStop(0.55, lum("#9A9FA4", k));
    g.addColorStop(0.8, lum("#BEC3C8", k)); g.addColorStop(1, lum("#7E8388", k));
    c.fillStyle = g; c.fillRect(x, y, w, hh);
    for (let i = 0; i < hh / 3; i++) {
      const a = 0.03 + 0.05 * V.h(i, g0); c.fillStyle = V.h(i, g0 + 1) > 0.5 ? `rgba(255,255,255,${(a * k).toFixed(3)})` : `rgba(0,0,0,${a.toFixed(3)})`;
      c.fillRect(x, y + i * 3 + V.h(i, g0 + 2) * 2, w, 1);
    }
  }

  // ---------- le sol : grès gris clair à joints (devant le comptoir commun seulement, jamais sur lui) ----------
  function sol(Lm) {
    const k = 0.05 + 0.10 * Lm.p1 + 0.05 * Lm.tab, Y = 1539.6, j = "rgba(0,0,0,0.22)";
    V.poly([[40, Y, 1000], [1040, Y, 1000], [1040, Y, 1500], [40, Y, 1500]], lum("#7A7A76", k));
    V.poly([[40, Y, 1500], [830, Y, 1500], [830, Y, 1860], [40, Y, 1860]], lum("#7A7A76", k));
    for (let z = 1020; z < 1860; z += 66) { const xm = z >= 1500 ? 830 : 1040; V.poly([[40, Y, z], [xm, Y, z], [xm, Y, z + 2.5], [40, Y, z + 2.5]], j); }
    for (let x = 106; x < 1040; x += 66) { const zm = x >= 830 ? 1500 : 1860; V.poly([[x, Y, 1000], [x + 2.5, Y, 1000], [x + 2.5, Y, zm], [x, Y, zm]], j); }
    // la lumière de la lampe de la table tombe au sol autour du pied (cachée en partie par le plateau)
    const [x, y, s] = V.P(LAMPE[0], 1540, LAMPE[2] + 20); V.halo(x, y, 300 * s, BLANC, 0.10 * Lm.tab, 0.7, 0.35);
  }

  // ---------- faïence du mur latéral gauche (x 40), contre lequel est la baignoire ----------
  function murGauche(Lm) {
    const k = 0.05 + 0.16 * Lm.p1 + 0.05 * Lm.tab, X = 40.5, j = "rgba(0,0,0,0.17)";
    V.poly([[X, 1040, 1000], [X, 1040, 1860], [X, 1540, 1860], [X, 1540, 1000]], lum("#E4E5E0", k));
    for (let y = 1073; y < 1540; y += 33) V.poly([[X, y, 1000], [X, y, 1860], [X, y + 1.6, 1860], [X, y + 1.6, 1000]], j);
    for (let z = 1002; z < 1860; z += 33) V.poly([[X, 1040, z], [X, 1040, z + 1.6], [X, 1540, z + 1.6], [X, 1540, z]], j);
    V.poly([[X, 1030, 1000], [X, 1030, 1860], [X, 1040, 1860], [X, 1040, 1000]], lum("#2E6670", k * 0.9 + 0.04));
  }

  // ---------- la baignoire de toilettage surélevée ----------
  // une vraie cuve inox, longue et profonde, sur quatre pieds (rebord à 93 cm) : dosseret et joue gauche
  // anti-éclaboussures, rebord roulé, porte latérale à charnières pour les grands chiens, grille au fond (vue de la
  // rue, par la vitrine claire), robinet col de cygne d'où pend la douchette sur son flexible
  const B = { x0: 52, x1: 402, z0: 1664, z1: 1846, haut: 1230, fond: 1384, bas: 1394 };
  function baignoire(t, Lm) {
    const k = 0.10 + 0.42 * Lm.p1 + 0.16 * Lm.tab, ch = (kk) => lum("#C8CCD2", kk);
    const ix0 = B.x0 + 12, ix1 = B.x1 - 12, iz0 = B.z0 + 12, iz1 = B.z1 - 10;
    // dosseret (contre la faïence) et sa tablette : serviettes pliées à gauche, flacons de shampoing à pompe à droite
    V.plan(B.z1 + 6, () => {
      const c = V.ctx;
      inox(c, B.x0, 1112, B.x1 - B.x0, B.haut - 1112, k * 0.95, 31);
      c.fillStyle = lum("#D6DADE", k * 1.1); V.rr(B.x0 - 3, 1106, B.x1 - B.x0 + 6, 9, 4); c.fill();
      c.fillStyle = `rgba(255,240,220,${0.10 + 0.10 * Lm.p1})`; c.fillRect(B.x0, 1107, B.x1 - B.x0, 2);
      c.fillStyle = ch(0.25 + 0.45 * Lm.p1); c.fillRect(B.x0 + 6, 1162, 100, 5); c.fillRect(B.x1 - 78, 1162, 74, 5);
      const kk = 0.10 + 0.5 * Lm.p1 + 0.15 * Lm.tab;
      [["#ECE8E0", 0], ["#9EC2CA", 1], ["#ECE8E0", 2]].forEach(([col, i]) => {
        const y = 1148 - i * 14, x = B.x0 + 12 + (i % 2) * 4;
        c.fillStyle = lum(col, kk); V.rr(x, y, 84, 14, 6); c.fill();
        c.fillStyle = lum(col, kk * 0.72); c.fillRect(x + 3, y + 8, 78, 2);
      });
      [[B.x1 - 64, "#E9E6DF", 50, 0.95], [B.x1 - 40, "#5C9A6A", 44, 0.8], [B.x1 - 16, "#A86A2A", 48, 0.75]].forEach(([x, col, hh, tr]) => {
        c.fillStyle = lum(col, kk * tr); V.rr(x - 9, 1162 - hh, 18, hh, 4); c.fill();
        c.fillStyle = lum("#F4F1EA", kk * 0.9); c.fillRect(x - 7, 1162 - hh * 0.62, 14, hh * 0.3);
        c.fillStyle = `rgba(255,255,255,${(0.18 * kk).toFixed(3)})`; c.fillRect(x - 6, 1162 - hh + 5, 2, hh - 10);
        c.fillStyle = lum("#161618", 1); c.fillRect(x - 3, 1162 - hh - 11, 6, 11); V.rr(x - 3, 1162 - hh - 14, 14, 4, 2); c.fill();
      });
    });
    // joue gauche (anti-éclaboussures)
    V.poly([[B.x0 + 2, 1112, B.z0 + 30], [B.x0 + 2, 1112, B.z1], [B.x0 + 2, B.haut, B.z1], [B.x0 + 2, B.haut, B.z0 + 30]], lum("#A9AEB3", k * 0.7));
    // l'intérieur de la cuve (vu d'en haut, de la rue) : paroi du fond, joues, fond, grille amovible
    V.plan(iz1, () => { const c = V.ctx, g = c.createLinearGradient(0, B.haut, 0, B.fond);
      g.addColorStop(0, lum("#C4C8CC", k * 0.9)); g.addColorStop(1, lum("#6A6F74", k * 0.6)); c.fillStyle = g; c.fillRect(ix0, B.haut, ix1 - ix0, B.fond - B.haut); });
    V.poly([[ix0, B.haut, iz0], [ix0, B.haut, iz1], [ix0, B.fond, iz1], [ix0, B.fond, iz0]], lum("#8E9398", k * 0.75));
    V.poly([[ix1, B.haut, iz0], [ix1, B.haut, iz1], [ix1, B.fond, iz1], [ix1, B.fond, iz0]], lum("#7E8388", k * 0.6));
    V.poly([[ix0, B.fond, iz0], [ix1, B.fond, iz0], [ix1, B.fond, iz1], [ix0, B.fond, iz1]], lum("#5E6368", k * 0.55));
    const gx0 = ix0 + 22, gx1 = ix1 - 22, gz0 = iz0 + 16, gz1 = iz1 - 14, gy = B.fond - 5;
    V.poly([[gx0, gy + 2, gz0], [gx1, gy + 2, gz0], [gx1, gy + 2, gz1], [gx0, gy + 2, gz1]], lum("#2A2C30", 0.5));
    for (let x = gx0; x <= gx1; x += 13) V.poly([[x, gy, gz0], [x + 5, gy, gz0], [x + 5, gy, gz1], [x, gy, gz1]], lum("#BFC4C9", k * 0.85));
    [gz0, gz1 - 5].forEach(z => V.poly([[gx0, gy - 0.5, z], [gx1 + 5, gy - 0.5, z], [gx1 + 5, gy - 0.5, z + 5], [gx0, gy - 0.5, z + 5]], lum("#BFC4C9", k * 0.85)));
    // rebord roulé tout autour
    const rb = lum("#DCE0E4", k * 1.15);
    V.poly([[B.x0, B.haut, B.z0], [B.x1, B.haut, B.z0], [B.x1, B.haut, iz0], [B.x0, B.haut, iz0]], rb);
    V.poly([[B.x0, B.haut, iz1], [B.x1, B.haut, iz1], [B.x1, B.haut, B.z1], [B.x0, B.haut, B.z1]], rb);
    V.poly([[B.x0, B.haut, iz0], [ix0, B.haut, iz0], [ix0, B.haut, iz1], [B.x0, B.haut, iz1]], rb);
    V.poly([[ix1, B.haut, iz0], [B.x1, B.haut, iz0], [B.x1, B.haut, iz1], [ix1, B.haut, iz1]], rb);
    // robinet col de cygne sur le rebord arrière, mitigeur à levier, flexible et douchette qui pendent dans la cuve
    V.plan(iz1 + 4, () => {
      const c = V.ctx, X = 214, kc = 0.3 + 0.6 * Lm.p1 + 0.15 * Lm.tab;
      c.fillStyle = ch(kc); c.beginPath(); c.ellipse(X, B.haut - 2, 14, 4, 0, 0, Math.PI * 2); c.fill();
      c.strokeStyle = ch(kc); c.lineWidth = 9; c.lineCap = "round";
      c.beginPath(); c.moveTo(X, B.haut - 4); c.lineTo(X, 1086); c.arc(X + 34, 1086, 34, Math.PI, 0); c.lineTo(X + 68, 1104); c.stroke();
      c.strokeStyle = "rgba(255,255,255,0.35)"; c.lineWidth = 2; c.beginPath(); c.moveTo(X - 2, B.haut - 8); c.lineTo(X - 2, 1088); c.arc(X + 34, 1086, 36, Math.PI, 1.5 * Math.PI); c.stroke();
      c.fillStyle = ch(kc); V.rr(X - 8, 1170, 16, 22, 4); c.fill(); V.rr(X + 6, 1166, 30, 6, 3); c.fill();      // mitigeur à levier
      // flexible métallique : du bec, il pend en boucle ; la douchette, tête en bas, pend au-dessus de la cuve
      c.strokeStyle = ch(0.22 + 0.45 * Lm.p1); c.lineWidth = 4.5;
      c.beginPath(); c.moveTo(X + 68, 1108); c.bezierCurveTo(X + 70, 1190, X + 112, 1196, X + 112, 1150); c.stroke();
      c.strokeStyle = "rgba(0,0,0,0.25)"; c.lineWidth = 1.2; c.setLineDash([2, 3]);
      c.beginPath(); c.moveTo(X + 68, 1108); c.bezierCurveTo(X + 70, 1190, X + 112, 1196, X + 112, 1150); c.stroke(); c.setLineDash([]);
      c.fillStyle = ch(kc); V.rr(X + 107, 1120, 10, 32, 4); c.fill();
      c.beginPath(); c.ellipse(X + 112, 1116, 16, 9, 0, 0, Math.PI * 2); c.fill();
      c.fillStyle = lum("#2A2C30", 0.6); c.beginPath(); c.ellipse(X + 112, 1113, 10, 4, 0, 0, Math.PI * 2); c.fill();
    });
    // pieds carrés réglables et traverses (arrière, puis avant)
    [B.z1 - 14, B.z0 + 10].forEach((z, n) => V.plan(z, () => { const c = V.ctx;
      c.fillStyle = lum("#7E8388", k * (n ? 0.85 : 0.6));
      [B.x0 + 6, B.x1 - 20].forEach(x => { c.fillRect(x, B.bas, 14, 1532 - B.bas); });
      c.fillRect(B.x0 + 18, 1494, B.x1 - B.x0 - 36, 7);
      c.fillStyle = lum("#202124", 0.6); [B.x0 + 3, B.x1 - 23].forEach(x => c.fillRect(x, 1530, 20, 10)); }));
    V.poly([[B.x0 - 10, 1540, B.z0], [B.x1 + 10, 1540, B.z0], [B.x1 + 10, 1540, B.z1], [B.x0 - 10, 1540, B.z1]], "rgba(0,0,0,0.35)");
    // flanc droit de la cuve
    V.poly([[B.x1, B.haut, B.z0], [B.x1, B.haut, B.z1], [B.x1, B.bas, B.z1], [B.x1, B.bas, B.z0]], lum("#8A8F94", k * 0.72));
    V.poly([[B.x1 + 0.5, B.haut, B.z0], [B.x1 + 0.5, B.haut, B.z1], [B.x1 + 0.5, B.haut + 8, B.z1], [B.x1 + 0.5, B.haut + 8, B.z0]], lum("#DCE0E4", k));
    // la façade : inox brossé, rebord roulé, porte latérale à charnières, vanne de vidange
    V.plan(B.z0, () => {
      const c = V.ctx, x0 = B.x0, x1 = B.x1, y0 = B.haut;
      inox(c, x0, y0, x1 - x0, B.bas - y0, k * 0.95, 47);
      c.fillStyle = "rgba(0,0,0,0.25)"; c.fillRect(x0, B.bas - 12, x1 - x0, 12);
      c.fillStyle = lum("#DCE0E4", k * 1.15); V.rr(x0 - 6, y0 - 6, x1 - x0 + 12, 15, 7); c.fill();
      c.fillStyle = `rgba(255,240,220,${0.14 + 0.14 * Lm.p1})`; c.fillRect(x0 - 2, y0 - 4, x1 - x0 + 4, 2.5);
      // porte : découpée dans la façade depuis le rebord, joint, deux charnières à gauche, loquet à levier à droite
      const dx0 = x0 + 150, dx1 = x0 + 300, dy1 = B.bas - 26;
      c.strokeStyle = "rgba(0,0,0,0.5)"; c.lineWidth = 3; c.beginPath(); c.moveTo(dx0, y0 + 10); c.lineTo(dx0, dy1); c.lineTo(dx1, dy1); c.lineTo(dx1, y0 + 10); c.stroke();
      c.strokeStyle = `rgba(255,255,255,${0.08 + 0.08 * Lm.p1})`; c.lineWidth = 1.5; c.beginPath(); c.moveTo(dx0 + 3, y0 + 12); c.lineTo(dx0 + 3, dy1 - 3); c.lineTo(dx1 - 3, dy1 - 3); c.stroke();
      c.fillStyle = ch(0.3 + 0.5 * Lm.p1); [y0 + 30, dy1 - 40].forEach(y => { V.rr(dx0 - 5, y, 10, 22, 2); c.fill(); });
      c.fillStyle = lum("#2A2C30", 0.5); V.rr(dx1 - 22, y0 + 56, 10, 30, 4); c.fill();
      c.fillStyle = ch(0.3 + 0.5 * Lm.p1); V.rr(dx1 - 36, y0 + 64, 26, 7, 3); c.fill();
      c.beginPath(); c.arc(x0 + 30, B.bas - 30, 7, 0, Math.PI * 2); c.fill(); c.fillRect(x0 + 29, B.bas - 38, 24, 5);   // vidange
    });
  }

  // ---------- le séchoir sur pied (souffleur) ----------
  // un gros corps moteur posé bas sur son pied à roulettes (à hauteur de table), une gaine souple annelée épaisse qui
  // monte en courbe jusqu'à une buse plate, tenue au-dessus de la table par un bras articulé fixé sur le corps ;
  // la buse souffle vers la gauche, sur la boucle de la potence
  const BUSE = { dos: [708, 1080], bouche: [652, 1104] };
  function sechoir(t, Lm) {
    const s = Lm.sech, k = 0.10 + 0.45 * Lm.p1 + 0.22 * Lm.tab;
    const vib = 0.6 * s * Math.sin(t * 97) * Math.sin(t * 13.1);   // le moteur fait trembler la buse (≈ 0,5 unité)
    V.plan(SZ, () => {
      const c = V.ctx, X = SX, chrome = (kk) => lum("#B4B9C0", kk), noir = lum("#1A1A1D", 0.75);
      // pied en étoile à roulettes, colonne courte et épaisse
      c.fillStyle = "rgba(0,0,0,0.5)"; c.beginPath(); c.ellipse(X, 1538, 110, 9, 0, 0, Math.PI * 2); c.fill();
      c.strokeStyle = lum("#1E1F22", 0.7); c.lineWidth = 12; c.lineCap = "round";
      const pieds = [[-92, 1527], [92, 1527], [-42, 1533], [46, 1534]];
      pieds.forEach(([dx, y]) => { c.beginPath(); c.moveTo(X, 1506); c.lineTo(X + dx, y - 8); c.stroke(); });
      c.fillStyle = lum("#0E0E10", 1); pieds.forEach(([dx, y]) => { c.beginPath(); c.arc(X + dx, y, 9, 0, Math.PI * 2); c.fill(); });
      const gm = c.createLinearGradient(X - 13, 0, X + 13, 0);
      gm.addColorStop(0, chrome(0.15 + 0.25 * Lm.p1)); gm.addColorStop(0.4, chrome(0.35 + 0.55 * Lm.p1)); gm.addColorStop(1, chrome(0.12 + 0.2 * Lm.p1));
      c.fillStyle = gm; c.fillRect(X - 12, 1436, 24, 72);
      c.fillStyle = lum("#2A2B2E", 0.6); V.rr(X - 20, 1496, 40, 16, 5); c.fill();
      // le corps : carter laqué bleu canard, gros et arrondi, poignée, bandeau de commande
      const y0 = 1262, y1 = 1442, x0 = X - 72, x1 = X + 72;
      c.strokeStyle = noir; c.lineWidth = 8; c.beginPath(); c.moveTo(X - 26, y0 + 2); c.quadraticCurveTo(X, y0 - 34, X + 26, y0 + 2); c.stroke();
      const gc = c.createLinearGradient(x0, 0, x1, 0);
      gc.addColorStop(0, lum("#1F4A56", k * 0.8)); gc.addColorStop(0.32, lum("#327585", k * 1.2)); gc.addColorStop(0.7, lum("#23535F", k)); gc.addColorStop(1, lum("#163640", k * 0.7));
      c.fillStyle = gc; V.rr(x0, y0, x1 - x0, y1 - y0, 30); c.fill();
      c.fillStyle = `rgba(255,240,220,${0.10 + 0.16 * Lm.p1})`; V.rr(x0 + 16, y0 + 4, x1 - x0 - 32, 4, 2); c.fill();   // lumière de bord
      c.fillStyle = "rgba(0,0,0,0.30)"; V.rr(x0, y1 - 22, x1 - x0, 22, 10); c.fill();                                  // embase plus sombre
      // grille d'aspiration ronde (turbine derrière) : couronnes et rayons
      const gx = X + 14, gy = 1356, R = 54;
      c.fillStyle = lum("#101012", 0.9); c.beginPath(); c.arc(gx, gy, R, 0, Math.PI * 2); c.fill();
      c.strokeStyle = lum("#4A4C50", 0.45 + 0.3 * Lm.p1); c.lineWidth = 2.5;
      for (let r = 12; r < R; r += 8) { c.beginPath(); c.arc(gx, gy, r, 0, Math.PI * 2); c.stroke(); }
      for (let a = 0; a < 8; a++) { c.beginPath(); c.moveTo(gx + 10 * Math.cos(a * Math.PI / 4), gy + 10 * Math.sin(a * Math.PI / 4)); c.lineTo(gx + (R - 3) * Math.cos(a * Math.PI / 4), gy + (R - 3) * Math.sin(a * Math.PI / 4)); c.stroke(); }
      c.fillStyle = lum("#2A2C30", 0.6); c.beginPath(); c.arc(gx, gy, 9, 0, Math.PI * 2); c.fill();
      c.strokeStyle = `rgba(255,240,220,${0.08 + 0.12 * Lm.p1})`; c.lineWidth = 2; c.beginPath(); c.arc(gx, gy, R, Math.PI * 1.05, Math.PI * 1.6); c.stroke();
      // bouton de vitesse et voyant, à gauche de la grille
      c.fillStyle = lum("#0E0E10", 1); c.beginPath(); c.arc(x0 + 26, y0 + 22, 10, 0, Math.PI * 2); c.fill();
      c.fillStyle = lum("#C8CCD2", 0.5); c.fillRect(x0 + 25, y0 + 13, 2.5, 8);
      const v = s * Lm.ouvert;   // voyant vert : allumé tant que le moteur tourne (vraie source, minuscule)
      c.fillStyle = v > 0.05 ? `rgba(140,255,170,${(0.55 + 0.45 * v).toFixed(3)})` : lum("#1C3A24", 0.7);
      c.beginPath(); c.arc(x0 + 26, y0 + 48, 5, 0, Math.PI * 2); c.fill();
      if (v > 0.05) { V.halo(x0 + 26, y0 + 48, 26, VERT, 0.7 * v, 0.4); V.halo(x0 + 26, y0 + 48, 70, VERT, 0.10 * v, 0.6); }
      // bras articulé : platine sur le corps, deux segments noirs, rotules chromées à molette, pince de la buse
      const J0 = [x1 - 22, y0 + 6], J1 = [X + 66, 1126], J2 = [BUSE.dos[0] + 6, BUSE.dos[1] - 10 + vib];
      c.fillStyle = noir; V.rr(J0[0] - 14, J0[1] - 6, 28, 18, 4); c.fill();
      c.strokeStyle = lum("#232427", 0.5 + 0.3 * Lm.p1); c.lineWidth = 13; c.lineCap = "round";
      c.beginPath(); c.moveTo(...J0); c.lineTo(...J1); c.lineTo(...J2); c.stroke();
      c.strokeStyle = `rgba(255,240,220,${0.08 + 0.12 * Lm.p1})`; c.lineWidth = 2;
      c.beginPath(); c.moveTo(J0[0] - 5, J0[1]); c.lineTo(J1[0] - 5, J1[1]); c.lineTo(J2[0], J2[1] - 6); c.stroke();
      [J1, J2].forEach(([x, y]) => { c.fillStyle = chrome(0.3 + 0.5 * Lm.p1); c.beginPath(); c.arc(x, y, 10, 0, Math.PI * 2); c.fill();
        c.fillStyle = noir; c.beginPath(); c.arc(x, y, 4.5, 0, Math.PI * 2); c.fill(); });
      // gaine souple annelée, épaisse : du manchon sur le dessus du corps, elle monte en courbe jusqu'au dos de la buse ;
      // moteur arrêté, elle s'affaisse un peu
      const ch = 1 - s, o = [x0 + 40, y0 - 4], b = [BUSE.dos[0] + 6, BUSE.dos[1] + 2 + vib];
      c.fillStyle = noir; V.rr(o[0] - 18, o[1] - 6, 36, 16, 5); c.fill();
      const c1 = [o[0] - 30 - 8 * ch, o[1] - 90 + 18 * ch], c2 = [b[0] + 70, b[1] + 40 + 16 * ch];
      const pt = (u) => { const a = 1 - u; return [a * a * a * o[0] + 3 * a * a * u * c1[0] + 3 * a * u * u * c2[0] + u * u * u * b[0],
                                                     a * a * a * o[1] + 3 * a * a * u * c1[1] + 3 * a * u * u * c2[1] + u * u * u * b[1]]; };
      c.lineCap = "butt"; c.lineJoin = "round";
      c.strokeStyle = lum("#46484C", k * 0.95); c.lineWidth = 26; c.beginPath(); c.moveTo(...o); c.bezierCurveTo(...c1, ...c2, ...b); c.stroke();
      c.strokeStyle = `rgba(255,240,220,${0.06 + 0.12 * Lm.p1})`; c.lineWidth = 3; c.beginPath(); c.moveTo(o[0] - 8, o[1]); c.bezierCurveTo(c1[0] - 9, c1[1] - 4, c2[0] - 4, c2[1] - 9, b[0], b[1] - 9); c.stroke();
      c.strokeStyle = "rgba(0,0,0,0.42)"; c.lineWidth = 2.5;
      for (let i = 1; i < 30; i++) { const u = i / 30, [x, y] = pt(u), [x2, y2] = pt(Math.min(1, u + 0.01)), dx = x2 - x, dy = y2 - y, n = Math.hypot(dx, dy) || 1;
        c.beginPath(); c.moveTo(x - 13 * dy / n, y + 13 * dx / n); c.lineTo(x + 13 * dy / n, y - 13 * dx / n); c.stroke(); }
      // la buse plate : manchon rond au dos, s'aplatit en bec large, fente de sortie
      const [bx, by0] = BUSE.dos, by = by0 + vib, [mx, my0] = BUSE.bouche, my = my0 + vib, dx = mx - bx, dy = my - by, n = Math.hypot(dx, dy), px = -dy / n, py = dx / n;
      c.fillStyle = lum("#18191C", 0.6 + 0.3 * Lm.p1); c.beginPath();
      c.moveTo(bx + px * 13, by + py * 13); c.lineTo(mx + px * 5, my + py * 5); c.lineTo(mx - px * 5, my - py * 5); c.lineTo(bx - px * 13, by - py * 13); c.closePath(); c.fill();
      c.fillStyle = lum("#2C2E32", 0.5 + 0.3 * Lm.p1); c.beginPath(); c.ellipse(bx, by, 7, 14, Math.atan2(dy, dx), 0, Math.PI * 2); c.fill();
      // vu de trois quarts, le bec plat s'élargit (flanc éclairé)
      c.fillStyle = lum("#2A2C30", 0.5 + 0.3 * Lm.p1); c.beginPath();
      c.moveTo(bx + px * 13, by + py * 13); c.lineTo(mx + px * 5, my + py * 5); c.lineTo(mx + px * 5 + 3, my + py * 5 - 12); c.lineTo(bx + px * 13 + 2, by + py * 13 - 6); c.closePath(); c.fill();
      c.strokeStyle = `rgba(255,240,220,${0.12 + 0.14 * Lm.p1})`; c.lineWidth = 1.5; c.beginPath(); c.moveTo(bx + px * 13 + 2, by + py * 13 - 6); c.lineTo(mx + px * 5 + 3, my + py * 5 - 12); c.stroke();
      c.fillStyle = lum("#08080A", 1); c.beginPath(); c.ellipse(mx, my - 4, 2.5, 11, Math.atan2(dy, dx), 0, Math.PI * 2); c.fill();
    });
  }
  // ---------- la table de toilettage et sa potence ----------
  function angleBoucle(t, Lm) {
    // le souffle du séchoir écarte la boucle vers la gauche (≈ 20°) et la fait vibrer ; moteur coupé, elle revient en
    // pendule amorti (≈ 0,8 Hz pour une sangle de 35 cm) et s'immobilise
    const vie = V.MZ.interieur.vie, d = Math.max(0, t - vie);
    const souffle = (tt) => 0.34 + 0.07 * Math.sin(tt * 3.1) + 0.04 * Math.sin(tt * 7.7 + 1) + 0.025 * Math.sin(tt * 13.3 + 2);
    const libre = souffle(vie) * Math.exp(-0.9 * d) * Math.cos(2 * Math.PI * 0.8 * d);
    return Lm.sech * souffle(t) + (1 - Lm.sech) * libre;
  }
  function table(t, Lm) {
    const k = 0.10 + 0.40 * Lm.p1 + 0.45 * Lm.tab;
    // plateau : tapis caoutchouc strié, vu de haut en fuyant
    V.poly([[TAB.x0, TAB.y, TAB.z0], [TAB.x1, TAB.y, TAB.z0], [TAB.x1, TAB.y, TAB.z1], [TAB.x0, TAB.y, TAB.z1]], lum("#34363A", k));
    for (let z = TAB.z0 + 8; z < TAB.z1; z += 9) V.poly([[TAB.x0 + 6, TAB.y - 0.3, z], [TAB.x1 - 6, TAB.y - 0.3, z], [TAB.x1 - 6, TAB.y - 0.3, z + 2.5], [TAB.x0 + 6, TAB.y - 0.3, z + 2.5]], lum("#222326", k));
    { const [x, y, s] = V.P(LAMPE[0], TAB.y, (TAB.z0 + TAB.z1) / 2); V.halo(x, y, 210 * s, BLANC, 0.30 * Lm.tab, 0.6, 0.28); }
    // la potence : pince sur le chant arrière gauche, mât chromé, coude, bras ; la boucle pend au bout du bras
    V.plan(POT.z, () => {
      const c = V.ctx, ch = (kk) => lum("#B4B9C0", kk);
      c.fillStyle = lum("#1A1A1D", 0.7); V.rr(POT.x - 13, TAB.y - 14, 26, 30, 4); c.fill();
      const g = c.createLinearGradient(POT.x - 5, 0, POT.x + 5, 0);
      g.addColorStop(0, ch(0.15 + 0.25 * Lm.p1)); g.addColorStop(0.4, ch(0.4 + 0.5 * Lm.p1 + 0.2 * Lm.tab)); g.addColorStop(1, ch(0.12 + 0.2 * Lm.p1));
      c.strokeStyle = g; c.lineWidth = 10; c.lineCap = "butt"; c.lineJoin = "round";
      c.beginPath(); c.moveTo(POT.x, TAB.y - 10); c.lineTo(POT.x, POT.haut + 22); c.quadraticCurveTo(POT.x, POT.haut, POT.x + 22, POT.haut); c.lineTo(POT.bout + 6, POT.haut); c.stroke();
      c.strokeStyle = `rgba(255,240,220,${0.14 + 0.16 * Lm.p1})`; c.lineWidth = 2; c.beginPath(); c.moveTo(POT.x + 22, POT.haut - 4); c.lineTo(POT.bout + 4, POT.haut - 4); c.stroke();
      c.fillStyle = lum("#1A1A1D", 0.7); V.rr(POT.bout - 8, POT.haut - 7, 18, 16, 4); c.fill();   // coulisseau
      // la boucle de maintien : sangle nylon rouge, coulant métal, boucle vide
      const th = angleBoucle(t, Lm);
      c.save(); c.translate(POT.bout, POT.haut + 8); c.rotate(th);
      c.strokeStyle = lum("#B0282C", 0.2 + 0.55 * Lm.p1 + 0.3 * Lm.tab); c.lineWidth = 5; c.lineCap = "round";
      c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 62); c.stroke();
      c.beginPath(); c.moveTo(-2, 70); c.bezierCurveTo(-30, 82, -26, 124, 0, 126); c.bezierCurveTo(26, 124, 30, 82, 2, 70); c.stroke();
      c.fillStyle = lum("#C8CCD2", 0.3 + 0.5 * Lm.p1); V.rr(-5, 60, 10, 12, 2); c.fill();
      c.restore();
    });
    // chant avant du plateau (profilé alu), châssis, ciseaux élévateurs, socle
    V.plan(TAB.z0, () => {
      const c = V.ctx;
      c.fillStyle = lum("#141416", 1); c.fillRect(TAB.x0 + 14, TAB.y + 16, TAB.x1 - TAB.x0 - 28, 12);
      const ys = TAB.y + 28, yb = 1514, xa = TAB.x0 + 34, xb = TAB.x1 - 34;
      c.strokeStyle = lum("#3A3C40", 0.3 + 0.35 * Lm.p1); c.lineWidth = 12; c.lineCap = "butt";
      c.beginPath(); c.moveTo(xa, ys); c.lineTo(xb, yb); c.moveTo(xb, ys); c.lineTo(xa, yb); c.stroke();
      c.fillStyle = lum("#B4B9C0", 0.3 + 0.4 * Lm.p1); c.beginPath(); c.arc((xa + xb) / 2, (ys + yb) / 2, 7, 0, Math.PI * 2); c.fill();
      c.fillStyle = lum("#232427", 0.5 + 0.3 * Lm.p1); c.fillRect(TAB.x0 + 20, yb, TAB.x1 - TAB.x0 - 40, 14);
      c.fillStyle = lum("#0E0E10", 1); [TAB.x0 + 26, TAB.x1 - 46].forEach(x => c.fillRect(x, 1528, 20, 12));
      c.fillStyle = "rgba(0,0,0,0.35)"; c.beginPath(); c.ellipse((TAB.x0 + TAB.x1) / 2, 1540, 160, 8, 0, 0, Math.PI * 2); c.fill();
      // chant alu (lumière de bord de la lampe)
      const g = c.createLinearGradient(0, TAB.y, 0, TAB.y + 16);
      g.addColorStop(0, lum("#D4D8DC", 0.2 + 0.4 * Lm.p1 + 0.45 * Lm.tab)); g.addColorStop(1, lum("#6E7378", 0.15 + 0.3 * Lm.p1));
      c.fillStyle = g; c.fillRect(TAB.x0 - 2, TAB.y, TAB.x1 - TAB.x0 + 4, 16);
    });
  }

  // ---------- la lampe émaillée au-dessus de la table (vraie source : elle s'éteint à retour.evt) ----------
  function lampe(Lm) {
    V.plan(LAMPE[2], () => {
      const c = V.ctx, [X, Y] = LAMPE, on = Lm.tab;
      c.fillStyle = "#0C0B0C"; c.fillRect(X - 1.3, V.PLAF, 2.6, Y - 50 - V.PLAF);
      c.fillStyle = lum("#1A1A1D", 0.6); V.rr(X - 7, Y - 54, 14, 10, 3); c.fill();
      const g = c.createLinearGradient(X - 62, 0, X + 62, 0);
      g.addColorStop(0, lum("#BDB8AE", 0.25 + 0.3 * on)); g.addColorStop(0.45, lum("#F2EFE8", 0.3 + 0.5 * on)); g.addColorStop(1, lum("#A8A398", 0.2 + 0.25 * on));
      c.fillStyle = g; c.beginPath(); c.moveTo(X - 9, Y - 46); c.lineTo(X + 9, Y - 46);
      c.bezierCurveTo(X + 38, Y - 40, X + 62, Y - 18, X + 62, Y - 4); c.lineTo(X - 62, Y - 4); c.bezierCurveTo(X - 62, Y - 18, X - 38, Y - 40, X - 9, Y - 46); c.fill();
      c.fillStyle = lum("#2A2A2E", 0.8); c.fillRect(X - 63, Y - 5, 126, 3);   // liseré émaillé noir
      c.fillStyle = lum("#FFF4DE", 0.12 + 0.88 * on); c.beginPath(); c.arc(X, Y - 1, 11, 0, Math.PI * 2); c.fill();
      V.halo(X, Y + 2, 46, BLANC, 0.95 * on, 0.45); V.halo(X, Y + 70, 300, BLANC, 0.26 * on, 0.7, 0.9);
    });
  }

  // ---------- la gamelle inox, au sol ----------
  function gamelle(Lm) {
    V.plan(1468, () => {
      const c = V.ctx, X = 486, k = 0.10 + 0.40 * Lm.p1 + 0.12 * Lm.tab;
      c.fillStyle = "rgba(0,0,0,0.5)"; c.beginPath(); c.ellipse(X + 4, 1540, 46, 9, 0, 0, Math.PI * 2); c.fill();
      c.fillStyle = lum("#141416", 1); c.beginPath(); c.ellipse(X, 1537, 40, 7, 0, 0, Math.PI * 2); c.fill();   // anneau antidérapant
      const g = c.createLinearGradient(X - 38, 0, X + 38, 0);
      g.addColorStop(0, lum("#7E8388", k)); g.addColorStop(0.3, lum("#D8DCE0", k * 1.2)); g.addColorStop(0.6, lum("#8E9398", k)); g.addColorStop(1, lum("#5E6368", k));
      c.fillStyle = g; c.beginPath(); c.moveTo(X - 32, 1514); c.lineTo(X - 38, 1534); c.ellipse(X, 1534, 38, 6, 0, Math.PI, 0, true); c.lineTo(X + 32, 1514); c.closePath(); c.fill();
      c.fillStyle = lum("#E6E9EC", k * 1.2); c.beginPath(); c.ellipse(X, 1514, 33, 15, 0, 0, Math.PI * 2); c.fill();
      const gi = c.createLinearGradient(0, 1500, 0, 1528); gi.addColorStop(0, lum("#4A4E52", k)); gi.addColorStop(1, lum("#9AA0A6", k));
      c.fillStyle = gi; c.beginPath(); c.ellipse(X, 1515, 28, 12, 0, 0, Math.PI * 2); c.fill();
      // l'eau : reflet de la suspension
      c.fillStyle = `rgba(255,236,210,${0.10 + 0.25 * Lm.p1})`; c.beginPath(); c.ellipse(X - 6, 1516, 10, 3, -0.1, 0, Math.PI * 2); c.fill();
    });
  }

  window.VN_METIERS["toiletteur"] = {
    // vitrine claire, brise-vue sablé bas (1400-1540) : la table de toilettage se voit de la rue
    G: { x0: 0, x1: 1080, vit: [70, 760], porte: [790, 1010], haut: 840, depoli: 1400, bas: 1540 },
    murCouleur: "#3A4644",                   // peinture vert-de-gris au-dessus de la faïence
    enseigne: { fond: "#14222A", capitales: false },
    store: "#2E6670",                        // toile bleu canard
    affiche: ["TARIFS TOILETTAGE", 7],
    horaires: ["MAR – SAM", "9 h – 18 h"],
    voisinFond: "#56665A",                   // Patte & Poil : vert sauge
    lumieres(t, c) {
      return {
        tab: V.cl(1 - V.marche(t, c.evt, 0.12) + V.marche(t, c.a, 0.4)) * c.fin,   // lampe de la table
        sech: V.cl(1 - V.marche(t, c.m.interieur.vie, 0.3)),                      // moteur du séchoir
      };
    },
    sources(Lm) { return [[LAMPE[0], LAMPE[1] + 30, LAMPE[2], BLANC, 300, 0.75 * Lm.tab]]; },
    mur(t, Lm) {
      const c = V.ctx, k = 0.07 + 0.26 * Lm.p1 + 0.10 * Lm.tab;
      // faïence blanche 10 × 10 jusqu'à 1,50 m, listel bleu canard
      c.fillStyle = lum("#E4E5E0", k); c.fillRect(-300, 1040, 1700, 500);
      c.fillStyle = "rgba(0,0,0,0.17)";
      for (let y = 1040; y < 1540; y += 33) c.fillRect(-300, y, 1700, 1.6);
      for (let x = -300; x < 1400; x += 33) c.fillRect(x, 1040, 1.6, 500);
      c.fillStyle = lum("#2E6670", k * 0.9 + 0.05); c.fillRect(-300, 1030, 1700, 10);
      c.fillStyle = `rgba(255,240,220,${0.05 + 0.08 * Lm.p1})`; c.fillRect(-300, 1030, 1700, 1.5);
      // la lumière reçue : suspensions (comme sur le mur commun), lampe de la table (forte : on la voit s'éteindre)
      V.halo(500, 1080, 620, V.SOL, 0.16 * Lm.p1, 0.7); V.halo(150, 1080, 620, V.SOL, 0.16 * Lm.p2, 0.7);
      V.halo(LAMPE[0], 1150, 520, BLANC, 0.26 * Lm.tab, 0.7, 0.85);
      // pied de faïence plus sombre (ombre portée de la cuve et de la table)
      const go = c.createLinearGradient(0, 1380, 0, 1540); go.addColorStop(0, "rgba(0,0,0,0)"); go.addColorStop(1, "rgba(0,0,0,0.35)");
      c.fillStyle = go; c.fillRect(-300, 1380, 1700, 160);
      // patères en chêne au-dessus de la baignoire, laisses suspendues (cuir, nylon), mousquetons
      c.fillStyle = lum("#8A6440", k); V.rr(140, 940, 270, 18, 3); c.fill();
      c.fillStyle = `rgba(255,236,210,${0.08 + 0.1 * Lm.p1})`; c.fillRect(142, 941, 266, 2);
      [[176, "#6A3E22", 80], [238, "#9A2226", 64], [302, "#1F2C48", 86], [366, "#B08050", 70]].forEach(([x, col, len], i) => {
        const y0 = 948;
        c.fillStyle = lum("#1A1A1D", 0.7); c.fillRect(x - 3, y0, 6, 14); c.fillRect(x - 3, y0 + 10, 12, 5);
        c.strokeStyle = lum(col, 0.15 + 0.6 * Lm.p1); c.lineWidth = 4.5; c.lineCap = "round";
        c.beginPath(); c.ellipse(x + 3, y0 + 30, 7, 17, 0.05, 0, Math.PI * 2); c.stroke();                       // la poignée sur la patère
        c.lineWidth = 5.5; c.beginPath(); c.moveTo(x + 3, y0 + 46); c.quadraticCurveTo(x + 7 - 4 * (i % 2), y0 + 46 + len * 0.6, x + 2, y0 + 46 + len); c.stroke();
        c.strokeStyle = `rgba(255,236,210,${0.06 + 0.10 * Lm.p1})`; c.lineWidth = 1; c.beginPath(); c.moveTo(x + 1, y0 + 48); c.quadraticCurveTo(x + 5 - 4 * (i % 2), y0 + 46 + len * 0.6, x, y0 + 46 + len); c.stroke();
        c.strokeStyle = lum("#C8CCD2", 0.25 + 0.5 * Lm.p1); c.lineWidth = 2; c.beginPath(); c.arc(x + 2, y0 + 50 + len, 4, 0, Math.PI * 2); c.stroke();   // émerillon
        c.fillStyle = lum("#C8CCD2", 0.25 + 0.5 * Lm.p1); V.rr(x - 1.5, y0 + 54 + len, 7, 16, 3); c.fill();          // mousqueton
      });
    },
    objets(t, Lm) {
      sol(Lm);
      murGauche(Lm);
      baignoire(t, Lm);
      sechoir(t, Lm);
      table(t, Lm);
      lampe(Lm);
      gamelle(Lm);
    },
    facade(t, Lm) {
      // vinyle blanc sur la porte, sous les horaires
      const c = V.ctx;
      c.save(); c.textAlign = "center"; c.fillStyle = `rgba(240,236,228,${0.40 + 0.25 * Lm.ens})`;
      c.font = '11px "Geist"'; c.letterSpacing = "2px"; c.fillText("SUR RENDEZ-VOUS", 900, 1088); c.restore();
    },
    // le fond du voisin passe par voisinAvant (appelé avec t) et non par voisin(t) : dans la composition, interieurLys()
    // appelle PL.voisin(t) sans avoir de t (ReferenceError « t is not defined », le film ne se dessine plus)
    voisinAvant(t) {
      // vu seulement par les ouvertures de Patte & Poil (vitrine et porte), comme le reste de son intérieur
      const c = V.ctx; if (V.C.z >= 995) return;
      c.save(); c.beginPath();
      [[1230, 2010], [2040, 2230]].forEach(([x0, x1]) => { const [a0, b0] = V.P(x0, 840, 1000), [a1, b1] = V.P(x1, 1540, 1000); c.rect(a0, b0, a1 - a0, b1 - b0); });
      c.clip(); V.plan(1700, () => fondVoisin(t));
      // au sol, devant les étagères : un grand coussin-panier rond (velours rouille, bord rembourré), une étiquette de prix
      V.plan(1470, () => { const c = V.ctx, X = 1640, kk = 0.55;
        c.fillStyle = "rgba(0,0,0,0.35)"; c.beginPath(); c.ellipse(X, 1540, 128, 10, 0, 0, Math.PI * 2); c.fill();
        c.fillStyle = lum("#9A4E2E", kk); V.rr(X - 120, 1476, 240, 64, 30); c.fill();
        c.fillStyle = lum("#B8653E", kk); V.rr(X - 112, 1468, 224, 26, 13); c.fill();
        c.fillStyle = lum("#6E3420", kk); c.beginPath(); c.ellipse(X, 1478, 86, 7, 0, 0, Math.PI * 2); c.fill();
        c.fillStyle = lum("#F2EEE6", kk); c.fillRect(X + 70, 1494, 26, 16); c.fillStyle = lum("#2A2A2E", kk); c.fillRect(X + 74, 1500, 18, 2); });
      suspensionsVoisin(); c.restore();
    },
  };
  // les trois suspensions du voisin (mêmes que dans interieurLys), redessinées devant son mur
  function suspensionsVoisin() {
    const lumV = [246, 236, 218];
    [1380, 1655, 1990].forEach(X => V.plan(1330, () => { const c = V.ctx;
      c.fillStyle = "#0C0B0C"; c.fillRect(X - 1.2, V.PLAF, 2.4, 1000 - 42 - V.PLAF);
      c.fillStyle = lum("#D8D3CA", 0.55); c.beginPath(); c.moveTo(X - 7, 958); c.lineTo(X + 7, 958);
      c.lineTo(X + 30, 994); c.lineTo(X - 30, 994); c.closePath(); c.fill();
      V.halo(X, 1000, 34, lumV, 0.5, 0.45); }));
  }
  function fondVoisin(t) {
      // Patte & Poil : étagères de chêne (paniers en osier, jouets, colliers roulés, shampoings), panneau d'accessoires
      const c = V.ctx, k = 0.62;
      // étagères à gauche
      c.fillStyle = lum("#A88456", k * 0.85); c.fillRect(1288, 860, 10, 680); c.fillRect(1590, 860, 10, 680);
      [930, 1010, 1090].forEach(y => { c.fillStyle = lum("#B89262", k); c.fillRect(1288, y, 312, 9); c.fillStyle = "rgba(0,0,0,0.25)"; c.fillRect(1298, y + 9, 292, 4); });
      // paniers en osier (haut)
      [[1310, 120], [1450, 128]].forEach(([x, w]) => {
        c.fillStyle = lum("#A07A48", k); c.beginPath(); c.moveTo(x, 884); c.lineTo(x + w, 884); c.lineTo(x + w - 10, 930); c.lineTo(x + 10, 930); c.closePath(); c.fill();
        c.strokeStyle = lum("#6E5230", k); c.lineWidth = 1.5; for (let yy = 890; yy < 930; yy += 7) { c.beginPath(); c.moveTo(x + 4, yy); c.lineTo(x + w - 4, yy); c.stroke(); }
        c.fillStyle = lum("#C49A62", k); c.fillRect(x - 2, 880, w + 4, 6);
      });
      // jouets et colliers roulés (milieu)
      ["#C8402E", "#E2B33C", "#3A78B0", "#7AB060", "#D86A9A", "#E07A30"].forEach((col, i) => {
        const x = 1310 + i * 46; c.fillStyle = lum(col, k);
        if (i % 2) { c.beginPath(); c.arc(x + 12, 996, 13, 0, Math.PI * 2); c.fill(); }
        else { c.lineWidth = 6; c.strokeStyle = lum(col, k); c.beginPath(); c.ellipse(x + 12, 998, 15, 10, 0, 0, Math.PI * 2); c.stroke(); }
      });
      // shampoings alignés (bas)
      for (let i = 0; i < 9; i++) { const x = 1302 + i * 32, hh = 46 + (i % 3) * 6;
        c.fillStyle = lum(["#E9E2D6", "#B8D6CC", "#F0C8B8"][i % 3], k); V.rr(x, 1090 - hh, 22, hh, 4); c.fill();
        c.fillStyle = lum("#2A2A2E", k); c.fillRect(x + 7, 1090 - hh - 8, 8, 8); }
      // étagères basses : sacs de croquettes en papier kraft, plaids pliés, boîtes de friandises
      [1210, 1330, 1450].forEach(y => { c.fillStyle = lum("#B89262", k); c.fillRect(1288, y, 312, 9); c.fillStyle = "rgba(0,0,0,0.25)"; c.fillRect(1298, y + 9, 292, 4); });
      for (let i = 0; i < 4; i++) { const x = 1304 + i * 72;
        c.fillStyle = lum(["#B8945E", "#A8844E"][i % 2], k); c.beginPath(); c.moveTo(x, 1210); c.lineTo(x + 4, 1132); c.lineTo(x + 56, 1132); c.lineTo(x + 60, 1210); c.closePath(); c.fill();
        c.fillStyle = "rgba(0,0,0,0.2)"; c.fillRect(x + 4, 1132, 52, 6);
        c.fillStyle = lum(["#2E6670", "#C8402E", "#3A6A3A", "#2E6670"][i], k); c.fillRect(x + 12, 1160, 36, 22); }
      ["#D8C8B0", "#8A2E2E", "#2E4A6A", "#D8C8B0", "#6A7A4A"].forEach((col, i) => { c.fillStyle = lum(col, k);
        V.rr(1302 + (i % 3) * 96, 1330 - 22 * (1 + Math.floor(i / 3)), 88, 20, 6); c.fill(); });
      for (let i = 0; i < 6; i++) { c.fillStyle = lum(["#E9E2D6", "#E2B33C", "#B8D6CC"][i % 3], k); V.rr(1302 + i * 48, 1404, 40, 46, 4); c.fill();
        c.fillStyle = "rgba(0,0,0,0.18)"; c.fillRect(1302 + i * 48, 1414, 40, 3); }
      // panneau perforé blanc à droite : harnais et laisses de couleur sur crochets
      c.fillStyle = lum("#E8E4DA", k); c.fillRect(1660, 870, 230, 290);
      c.fillStyle = "rgba(0,0,0,0.18)"; for (let y = 884; y < 1160; y += 16) for (let x = 1672; x < 1890; x += 16) c.fillRect(x, y, 2.5, 2.5);
      // à droite, sur un cube de présentation en chêne : un grand panier en osier rond et son coussin écossais
      c.fillStyle = lum("#B89262", k); c.fillRect(1912, 1128, 170, 412); c.fillStyle = "rgba(0,0,0,0.25)"; c.fillRect(1912, 1136, 170, 3);
      c.fillStyle = "rgba(0,0,0,0.22)"; c.fillRect(1996, 1150, 2, 380); c.fillRect(1912, 1530, 170, 10);
      c.fillStyle = lum("#2A2A2E", k); c.fillRect(1984, 1320, 4, 30); c.fillRect(2006, 1320, 4, 30);
      c.fillStyle = lum("#9A7444", k); c.beginPath(); c.moveTo(1916, 1070); c.quadraticCurveTo(1922, 1130, 1946, 1130); c.lineTo(2052, 1130); c.quadraticCurveTo(2076, 1130, 2080, 1070); c.closePath(); c.fill();
      c.strokeStyle = lum("#6E5230", k); c.lineWidth = 1.5; for (let x = 1924; x < 2076; x += 8) { c.beginPath(); c.moveTo(x, 1074); c.lineTo(x + 3, 1128); c.stroke(); }
      for (let y = 1084; y < 1128; y += 11) { c.beginPath(); c.moveTo(1922, y); c.lineTo(2074, y); c.stroke(); }
      c.fillStyle = lum("#B48A52", k); c.beginPath(); c.ellipse(1998, 1070, 84, 11, 0, 0, Math.PI * 2); c.fill();      // bord tressé
      c.fillStyle = lum("#8A2E2E", k); c.beginPath(); c.ellipse(1998, 1066, 70, 8, 0, Math.PI, 2 * Math.PI); c.fill();     // le coussin qui dépasse
      c.fillStyle = "rgba(20,20,40,0.35)"; for (let x = 1938; x < 2064; x += 14) c.fillRect(x, 1058, 3, 8);
      [["#D86A9A", 1690], ["#2FA39A", 1730], ["#E07A30", 1775], ["#7AB060", 1815], ["#3A78B0", 1858]].forEach(([col, x], i) => {
        c.fillStyle = lum("#3A3A3E", k); c.fillRect(x - 2, 900, 4, 12);
        c.strokeStyle = lum(col, k); c.lineWidth = 5; c.lineCap = "round";
        if (i % 2 === 0) { c.beginPath(); c.moveTo(x - 14, 912); c.lineTo(x - 18, 990); c.quadraticCurveTo(x, 1010, x + 18, 990); c.lineTo(x + 14, 912); c.stroke();   // harnais
          c.beginPath(); c.moveTo(x - 17, 960); c.lineTo(x + 17, 960); c.stroke(); }
        else { c.beginPath(); c.moveTo(x - 4, 912); c.lineTo(x - 6, 1080); c.moveTo(x + 4, 912); c.lineTo(x + 6, 1070); c.stroke(); }   // laisse pliée
      });
  }
})();
