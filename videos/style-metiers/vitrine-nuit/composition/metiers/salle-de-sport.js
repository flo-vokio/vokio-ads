/* « Vitrine de nuit » · salle de sport : Studio Olympe (BRIEF-METIERS-2 § B-C, 14/12/2026).
   Copié par outils/fabriquer.py dans films/salle-de-sport/metier.js (voir _modele.js pour l'API).

   La salle : grande baie SANS dépoli (on voit tout de la rue), sol caoutchouc noir en dalles, mur anthracite ; au fond
   un grand miroir mural (il renvoie les rangées de néons, le rack et le dos des consoles), des casiers métalliques à
   gauche ; devant le miroir un rack d'haltères hexagonaux à deux étages et des disques posés contre la plinthe ; trois
   tapis de course alignés face au miroir (vus de dos : on voit leurs consoles), le comptoir d'accueil à droite.
   Lumière : quatre rangées de réglettes suspendues (Z 1160, 1360, 1560, 1760), vraies sources froides ; les écrans des
   consoles ; le lecteur de badge à côté de la porte.
   Temps forts (minutage) :
   - retour.evt : la console du tapis du milieu se met en veille (bip) ;
   - interieur.vie : les néons s'éteignent PAR RANGÉES, du fond vers la vitrine (trois claquements à 0,32 s) ; la rangée
     de la vitrine reste allumée jusqu'à sortie.plafonnier, avec la console du tapis de droite ;
   - resultat.allume : un autre soir, les rangées se rallument de la vitrine vers le fond, en papillotant (starters).
   Le voisin (Club Pégase) : un studio de biking, plus sombre et plus froid (anneaux LED suspendus, bandeau LED au mur,
   écran, vélos sur gradins), dessiné dans voisinAvant (voisin(t) recevrait un t hors de portée dans interieurLys). */
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });
  window.VN_METIERS = window.VN_METIERS || {};

  const RANGS = [1160, 1360, 1560, 1760];          // profondeur des rangées de réglettes (0 = côté vitrine)
  const TAPIS = [[160, "C"], [400, "A"], [680, "B"]];   // axe x de chaque tapis, console associée
  const ZR = 1400, ZF = 1640, ZC = 1695, YD = 1490;  // arrière et avant du plateau, plan de la console, dessus du plateau
  const MIR = [320, 1010, 920, 1500];               // miroir mural : x0, x1, y0, y1 (plan 1860)
  const FROID = [222, 232, 255], ECRAN = [120, 220, 255];

  // éclairage reçu à la profondeur Z : moyenne des rangées allumées, pondérée par la proximité
  function luz(Lm, Z) {
    const R = Lm.rangs || [1, 1, 1, 1];
    let s = 0, w = 0;
    RANGS.forEach((Zk, k) => { const p = Math.exp(-Math.pow((Z - Zk) / 240, 2)) + 0.12; s += p * R[k]; w += p; });
    return 0.10 + 0.80 * s / w;   // 0,10 : la veilleuse du bloc de secours, toujours là
  }
  // un tube fluorescent qui démarre (starter) : deux éclats, puis allumé ; 0 avant t0
  function demarre(t, t0, k) {
    const d = t - t0 - 0.03 * V.h(k, 41);
    if (d < 0) return 0;
    if (d < 0.05) return 0.75;
    if (d < 0.12) return 0.06;
    if (d < 0.16) return 0.55;
    if (d < 0.26) return 0.1;
    return 1;
  }

  // ---------- une réglette suspendue (plan de sa rangée, ou plan miroir) ----------
  function reglette(on, refl) {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire, PLAF = V.PLAF;
    ctx.fillStyle = "#0B0B0D"; ctx.fillRect(229, PLAF, 1.8, 54); ctx.fillRect(849, PLAF, 1.8, 54);   // câbles
    ctx.fillStyle = css(eclaire("#3A3D43", 0.25 + 0.45 * on)); ctx.fillRect(150, 752, 780, 13);   // profilé alu
    ctx.fillStyle = `rgba(255,255,255,${0.05 + 0.10 * on})`; ctx.fillRect(150, 752, 780, 1.5);
    ctx.fillStyle = css(eclaire("#F2F6FF", 0.10 + 0.90 * on)); ctx.fillRect(154, 765, 772, 6);   // diffuseur opale
    ctx.fillStyle = "rgba(0,0,0,0.5)"; ctx.fillRect(538, 752, 4, 19);                               // jonction des deux tubes
    if (on > 0.01) {
      for (let x = 200; x <= 880; x += 97) V.halo(x, 769, 115, FROID, (refl ? 0.22 : 0.30) * on, 0.55, 0.42);
      V.halo(540, 800, 560, FROID, (refl ? 0.06 : 0.10) * on, 0.8, 0.45);
    }
  }

  // ---------- un tapis de course, vu de dos (la console regarde la caméra, le miroir est derrière elle) ----------
  function tapis(xc, on, veille, Lm) {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire, poly = V.poly, plan = V.plan, rr = V.rr, halo = V.halo, C = V.C;
    const kA = luz(Lm, ZR + 60), kF = luz(Lm, ZF), kC = luz(Lm, ZC);
    const lum = (c, k) => css(eclaire(c, k));
    const glow = on;
    // console : montants, coque, écran, touches, clé de sécurité, poignée avant
    plan(ZC, () => {
      [-1, 1].forEach(sg => {
        const x = xc + sg * 84;
        ctx.fillStyle = lum("#3A3D42", 0.12 + 0.7 * kC); ctx.beginPath(); ctx.moveTo(x - 7, 1196); ctx.lineTo(x + 7, 1196); ctx.lineTo(x + 9 * sg + 7, 1470); ctx.lineTo(x + 9 * sg - 7, 1470); ctx.closePath(); ctx.fill();
        ctx.fillStyle = `rgba(230,236,255,${0.04 + 0.14 * kC})`; ctx.fillRect(x - 4, 1200, 2, 260);
      });
      ctx.fillStyle = lum("#2C2E33", 0.12 + 0.7 * kC); rr(xc - 96, 1204, 192, 12, 6); ctx.fill();
      const g = ctx.createLinearGradient(0, 1112, 0, 1202);
      g.addColorStop(0, lum("#3A3C42", 0.16 + 0.7 * kC)); g.addColorStop(1, lum("#1A1B1E", 0.2 + 0.6 * kC));
      ctx.fillStyle = g; rr(xc - 112, 1112, 224, 90, 16); ctx.fill();
      ctx.fillStyle = `rgba(235,240,255,${0.05 + 0.16 * kC})`; rr(xc - 104, 1114, 208, 3, 1.5); ctx.fill();   // lumière de bord (néons)
      ctx.fillStyle = "#07090C"; rr(xc - 76, 1124, 152, 54, 5); ctx.fill();
      if (glow > 0.01) {
        ctx.save(); ctx.globalAlpha = glow;
        ctx.fillStyle = "#0B2230"; rr(xc - 72, 1128, 144, 46, 3); ctx.fill();
        // profil du programme : barres de la grille (cyan, la colonne en cours en blanc)
        const prof = [2, 2, 3, 4, 4, 5, 6, 6, 5, 4, 5, 6, 7, 6, 4, 3];
        for (let i = 0; i < 16; i++) for (let j = 0; j < prof[i]; j++) {
          ctx.fillStyle = i === 5 ? "rgba(235,250,255,0.95)" : "rgba(110,215,255,0.85)";
          ctx.fillRect(xc - 40 + i * 5.2, 1166 - j * 4.2, 4, 3.2);
        }
        // afficheurs vitesse et temps, en ambre
        ctx.font = '11px "Geist Mono"'; ctx.textAlign = "center"; ctx.fillStyle = "rgba(255,186,90,0.95)";
        ctx.fillText("0.0", xc - 56, 1142); ctx.fillText("0:00", xc + 56, 1142);
        ctx.font = '7px "Geist Mono"'; ctx.fillStyle = "rgba(255,186,90,0.7)"; ctx.fillText("KM/H", xc - 56, 1152); ctx.fillText("MIN", xc + 56, 1152);
        ctx.restore();
      }
      if (glow < 0.99) {
        // écran éteint : reflet de la rangée de néons dans le verre ; voyant de veille rouge
        ctx.fillStyle = `rgba(220,228,255,${(0.03 + 0.08 * kC) * (1 - glow)})`; ctx.beginPath(); ctx.moveTo(xc - 70, 1126); ctx.lineTo(xc - 40, 1126); ctx.lineTo(xc - 58, 1176); ctx.lineTo(xc - 74, 1176); ctx.closePath(); ctx.fill();
        if (veille) { ctx.fillStyle = "rgba(255,70,50,0.95)"; ctx.beginPath(); ctx.arc(xc + 66, 1172, 2, 0, Math.PI * 2); ctx.fill(); halo(xc + 66, 1172, 9, [255, 70, 50], 0.6, 0.4); }
      }
      for (let i = 0; i < 8; i++) { ctx.fillStyle = lum("#4A4D54", 0.15 + 0.5 * kC + 0.3 * glow); rr(xc - 62 + i * 15 + (i > 3 ? 8 : 0), 1184, 11, 7, 2); ctx.fill(); }
      ctx.fillStyle = lum("#B0262A", 0.25 + 0.5 * kC + 0.2 * glow); ctx.beginPath(); ctx.arc(xc - 92, 1158, 8, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = lum("#C8302A", 0.3 + 0.55 * kC); rr(xc + 84, 1150, 12, 14, 3); ctx.fill();
      ctx.strokeStyle = lum("#C8302A", 0.25 + 0.5 * kC); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(xc + 90, 1164); ctx.quadraticCurveTo(xc + 94, 1194, xc + 88, 1212); ctx.stroke();
      if (glow > 0.01) { halo(xc, 1150, 150, ECRAN, 0.34 * glow, 0.55, 0.62); halo(xc, 1150, 60, [190, 236, 255], 0.30 * glow, 0.45, 0.55); }
    });
    // capot moteur, à l'avant du plateau
    poly([[xc - 84, 1458, 1598], [xc + 84, 1458, 1598], [xc + 84, 1458, ZF + 12], [xc - 84, 1458, ZF + 12]], lum("#2E3035", 0.14 + 0.7 * kF));
    plan(1598, () => {
      const g = ctx.createLinearGradient(0, 1456, 0, 1492);
      g.addColorStop(0, lum("#3A3C42", 0.16 + 0.7 * kF)); g.addColorStop(1, lum("#18191C", 0.2 + 0.5 * kF));
      ctx.fillStyle = g; rr(xc - 84, 1456, 168, 36, 10); ctx.fill();
      ctx.fillStyle = `rgba(235,240,255,${0.05 + 0.15 * kF})`; ctx.fillRect(xc - 76, 1458, 152, 2);
    });
    // flanc du plateau tourné vers la caméra
    const fl = C.x > xc + 84 ? xc + 84 : C.x < xc - 84 ? xc - 84 : null;
    if (fl !== null) poly([[fl, YD, ZR], [fl, YD, ZF], [fl, 1530, ZF], [fl, 1530, ZR]], lum("#1C1D21", 0.1 + 0.5 * kA));
    // longerons alu, bande de caoutchouc noir (un reflet allongé des néons)
    [-1, 1].forEach(sg => poly([[xc + sg * 62, YD - 1, ZR], [xc + sg * 84, YD - 1, ZR], [xc + sg * 84, YD - 1, ZF], [xc + sg * 62, YD - 1, ZF]], lum("#62676E", 0.1 + 0.45 * kA)));
    poly([[xc - 62, YD, ZR], [xc + 62, YD, ZR], [xc + 62, YD, ZF - 40], [xc - 62, YD, ZF - 40]], lum("#141417", 0.25 + 0.5 * kA));
    poly([[xc - 14, YD - 0.5, ZR + 10], [xc + 14, YD - 0.5, ZR + 10], [xc + 10, YD - 0.5, ZF - 50], [xc - 10, YD - 0.5, ZF - 50]], `rgba(220,228,255,${0.01 + 0.02 * kA})`);
    // capot arrière (rouleau), patins de réglage
    plan(ZR, () => {
      ctx.fillStyle = lum("#26282C", 0.12 + 0.6 * kA); rr(xc - 86, YD - 4, 172, 34, 6); ctx.fill();
      ctx.fillStyle = `rgba(235,240,255,${0.06 + 0.16 * kA})`; ctx.fillRect(xc - 80, YD - 3, 160, 2);
      ctx.fillStyle = lum("#9AA0A8", 0.1 + 0.4 * kA); ctx.fillRect(xc - 62, YD + 8, 124, 3);
      ctx.fillStyle = "#0A0A0C"; ctx.fillRect(xc - 80, 1530, 18, 10); ctx.fillRect(xc + 62, 1530, 18, 10);
    });
    // mains courantes latérales (tube + capteurs cardio en inox), du pupitre vers l'arrière
    [-1, 1].forEach(sg => {
      const x = xc + sg * 88;
      poly([[x, 1228, 1530], [x, 1228, ZC], [x, 1240, ZC], [x, 1240, 1530]], lum("#2A2C31", 0.14 + 0.7 * kF));
      poly([[x, 1227, 1560], [x, 1227, 1610], [x, 1241, 1610], [x, 1241, 1560]], lum("#7E848C", 0.1 + 0.45 * kF));
      plan(1530, () => { ctx.fillStyle = lum("#202226", 0.14 + 0.6 * kF); rr(x - 6, 1226, 12, 16, 6); ctx.fill(); });
    });
  }

  // ---------- rack d'haltères hexagonaux (deux étages), vu de face : on voit la tête de chaque haltère ----------
  function hex(x, y, r, k, refl) {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire;
    ctx.beginPath();
    for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; const px = x + r * Math.cos(a), py = y + r * Math.sin(a); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
    ctx.closePath(); ctx.fillStyle = css(eclaire("#232326", (refl ? 0.5 : 1) * (0.14 + 0.7 * k))); ctx.fill();
    ctx.fillStyle = `rgba(225,232,255,${(refl ? 0.04 : 0.07) + 0.16 * k})`;   // facettes du haut éclairées par les néons
    ctx.beginPath(); ctx.moveTo(x - r * 0.5, y - r * 0.866); ctx.lineTo(x + r * 0.5, y - r * 0.866); ctx.lineTo(x + r * 0.42, y - r * 0.74); ctx.lineTo(x - r * 0.42, y - r * 0.74); ctx.closePath(); ctx.fill();
    ctx.fillStyle = css(eclaire("#C9CED6", (refl ? 0.45 : 1) * (0.2 + 0.7 * k))); ctx.beginPath(); ctx.arc(x, y, r * 0.3, 0, Math.PI * 2); ctx.fill();   // embout chromé
    ctx.fillStyle = css(eclaire("#5A5F66", 0.3 + 0.4 * k)); ctx.beginPath(); ctx.arc(x, y, r * 0.12, 0, Math.PI * 2); ctx.fill();
  }
  const ETAGE_BAS = [24, 24, 27, 27, 30, 30], ETAGE_HAUT = [16, 16, 18, 18, 20, 20, 22, 22];
  function rack(Lm, refl) {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire, plan = V.plan;
    const Z0 = refl ? 3720 - 1815 : 1815, Z1 = refl ? 3720 - 1790 : 1790, f = refl ? 0.3 : 1;
    plan(Z0, () => {                                    // étage haut (en retrait)
      const k = luz(Lm, 1815) * f;
      ctx.fillStyle = css(eclaire("#141416", 1)); ctx.fillRect(352, 1352, 376, 8);
      let x = 368; ETAGE_HAUT.forEach((r, i) => { hex(x + r, 1352 - r, r, k, refl); x += 2 * r + (i % 2 ? 9 : 3); });
    });
    plan(Z1, () => {                                    // étage bas, montants et piètement (acier noir)
      const k = luz(Lm, 1790) * f;
      ctx.fillStyle = css(eclaire("#1A1B1E", 0.2 + 0.6 * k)); ctx.fillRect(340, 1440, 400, 10);
      ctx.fillStyle = `rgba(230,236,255,${0.04 + 0.12 * k})`; ctx.fillRect(340, 1440, 400, 1.5);
      [344, 728].forEach(x => { ctx.fillStyle = css(eclaire("#1A1B1E", 0.2 + 0.6 * k)); ctx.fillRect(x, 1346, 10, 194); ctx.fillRect(x - 14, 1532, 38, 8); });
      let x = 358; ETAGE_BAS.forEach((r, i) => { hex(x + r, 1440 - r, r, k, refl); x += 2 * r + (i % 2 ? 10 : 3); });
    });
  }
  // disques gainés (bumpers) debout contre la plinthe, à droite du rack
  function disques(Lm) {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire, k = luz(Lm, 1840);
    [[868, 1845, 62], [806, 1835, 50]].forEach(([x, Z, r]) => V.plan(Z, () => {
      const y = 1540 - r;
      ctx.fillStyle = css(eclaire("#1E1F22", 0.16 + 0.7 * k)); ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = `rgba(225,232,255,${0.05 + 0.14 * k})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, r - 2, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke();
      ctx.strokeStyle = "rgba(0,0,0,0.35)"; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(x, y, r * 0.62, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = css(eclaire("#C9CED6", 0.2 + 0.7 * k)); ctx.beginPath(); ctx.arc(x, y, 13, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#0A0A0C"; ctx.beginPath(); ctx.arc(x, y, 8, 0, Math.PI * 2); ctx.fill();
    }));
  }

  // un vélo de biking de profil, tourné vers la gauche : piètement, volant d'inertie chromé dans son carter, cadre,
  // tige de selle, selle, potence et cintre ; k = lumière reçue (froide)
  function velo(x, y, k) {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire, rr = V.rr;
    const noir = css(eclaire("#16181D", 0.4 + 0.5 * k)), bord = `rgba(200,220,255,${0.10 + 0.25 * k})`;
    ctx.lineCap = "round"; ctx.strokeStyle = noir;
    ctx.fillStyle = noir; rr(x - 150, y - 12, 90, 12, 4); ctx.fill(); rr(x + 70, y - 12, 90, 12, 4); ctx.fill();   // pieds
    ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(x - 105, y - 12); ctx.lineTo(x + 115, y - 12); ctx.stroke();   // longeron
    ctx.lineWidth = 18; ctx.beginPath(); ctx.moveTo(x + 100, y - 14); ctx.lineTo(x + 50, y - 170); ctx.lineTo(x - 70, y - 215); ctx.stroke();   // cadre
    // volant d'inertie sous son carter noir : seuls la jante chromée (en bas, à l'avant) et le moyeu brillent
    ctx.fillStyle = noir; ctx.beginPath(); ctx.arc(x - 85, y - 105, 80, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = css(eclaire("#9AA3B0", 0.3 + 0.6 * k)); ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x - 85, y - 105, 76, Math.PI * 0.55, Math.PI * 1.05); ctx.stroke();
    ctx.strokeStyle = bord; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x - 85, y - 105, 80, Math.PI * 1.15, Math.PI * 1.7); ctx.stroke();
    ctx.fillStyle = css(eclaire("#7A828E", 0.4 + 0.5 * k)); ctx.beginPath(); ctx.arc(x - 85, y - 105, 14, 0, Math.PI * 2); ctx.fill();
    // pédalier
    ctx.fillStyle = noir; ctx.beginPath(); ctx.arc(x + 5, y - 120, 18, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = noir; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(x + 5, y - 120); ctx.lineTo(x + 35, y - 70); ctx.stroke();
    rr(x + 22, y - 74, 34, 9, 3); ctx.fill();
    // tige de selle et selle
    ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(x + 62, y - 160); ctx.lineTo(x + 48, y - 285); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x + 10, y - 296); ctx.quadraticCurveTo(x + 50, y - 306, x + 92, y - 296); ctx.lineTo(x + 88, y - 284); ctx.quadraticCurveTo(x + 48, y - 290, x + 12, y - 284); ctx.closePath(); ctx.fill();
    // potence et cintre (cornes de vache)
    ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(x - 62, y - 212); ctx.lineTo(x - 78, y - 318); ctx.stroke();
    ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(x - 62, y - 322); ctx.lineTo(x - 128, y - 322); ctx.quadraticCurveTo(x - 150, y - 320, x - 148, y - 298); ctx.stroke();
    // lumière de bord sur le dessus (anneaux LED au-dessus)
    ctx.fillStyle = bord; ctx.fillRect(x + 16, y - 302, 70, 2); ctx.fillRect(x - 130, y - 328, 66, 2); ctx.fillRect(x - 160, y - 18, 300, 2);
  }

  // ---------- le voisin : Club Pégase, un studio de biking (sombre, froid) ----------
  const LED_V = [190, 214, 255];
  function voisinBiking() {
    const ctx = V.ctx, css = V.css, eclaire = V.eclaire, plan = V.plan, P = V.P, L2 = V.L2, halo = V.halo, rr = V.rr;
    // ne peindre QUE dans les ouvertures du voisin (sinon ces plans passeraient aussi par notre porte)
    ctx.save(); ctx.beginPath();
    [L2.vit, L2.porte].forEach(([x0, x1]) => { const [a0, b0] = P(x0, L2.haut, 1000), [a1, b1] = P(x1, L2.bas, 1000); ctx.rect(a0, b0, a1 - a0, b1 - b0); });
    ctx.clip();
    plan(1700, () => {
      ctx.fillStyle = css(eclaire("#1B1E25", 0.55)); ctx.fillRect(1100, 560, 1300, 1000);
      // panneaux acoustiques, bandeau LED froid (vraie source), grand écran mural
      for (let i = 0; i < 9; i++) { ctx.fillStyle = css(eclaire(i % 2 ? "#23262E" : "#1E2128", 0.6)); ctx.fillRect(1240 + i * 86, 720, 80, 150); }
      ctx.fillStyle = css(eclaire("#E8F0FF", 0.95)); ctx.fillRect(1240, 884, 780, 5);
      for (let x = 1280; x <= 1990; x += 110) halo(x, 887, 120, LED_V, 0.32, 0.55, 0.4);
      ctx.fillStyle = "#0A0B0E"; rr(1560, 930, 300, 170, 6); ctx.fill();
      const g = ctx.createLinearGradient(1566, 936, 1854, 1094); g.addColorStop(0, "#1A3A66"); g.addColorStop(1, "#0C1A30");
      ctx.fillStyle = g; ctx.fillRect(1566, 936, 288, 158);
      ctx.fillStyle = "rgba(230,240,255,0.75)"; ctx.fillRect(1600, 1000, 120, 6); ctx.fillRect(1600, 1014, 70, 4);
      halo(1710, 1015, 260, [120, 160, 230], 0.22, 0.6, 0.7);
      halo(1640, 1110, 560, LED_V, 0.10, 0.8, 0.45);   // le bandeau lave le bas du mur : les vélos s'y découpent
    });
    // sol du studio (béton ciré sombre, reflet froid), gradin, deux rangées de vélos de biking entiers, de profil
    V.poly([[1180, 1540, 1000], [2260, 1540, 1000], [2260, 1540, 1700], [1180, 1540, 1700]], css(eclaire("#16181D", 0.7)));
    { const [x, y, s] = P(1640, 1540, 1350); halo(x, y, 700 * s, LED_V, 0.08, 0.7, 0.2); }
    V.poly([[1180, 1470, 1450], [2260, 1470, 1450], [2260, 1470, 1700], [1180, 1470, 1700]], css(eclaire("#1C1F26", 0.7)));
    [1350, 1640, 1930].forEach(x => plan(1560, () => velo(x, 1470, 0.55)));
    plan(1450, () => {
      ctx.fillStyle = css(eclaire("#121419", 0.75)); ctx.fillRect(1100, 1470, 1300, 70);
      ctx.fillStyle = "rgba(190,214,255,0.22)"; ctx.fillRect(1100, 1470, 1300, 2);           // nez de marche (lumière de bord)
      ctx.fillStyle = "rgba(150,200,255,0.55)"; ctx.fillRect(1100, 1534, 1300, 2);            // ruban LED au pied du gradin
    });
    [1260, 1530, 1800].forEach(x => plan(1300, () => velo(x, 1540, 0.7)));
    // anneaux LED suspendus (vraies sources froides), vus un peu par en dessous
    [[1380, 1300], [1700, 1380], [1990, 1300]].forEach(([x, Z]) => plan(Z, () => {
      ctx.fillStyle = "#0A0B0E"; ctx.fillRect(x - 1, V.PLAF, 2, 160);
      ctx.strokeStyle = "rgba(235,243,255,0.95)"; ctx.lineWidth = 5; ctx.beginPath(); ctx.ellipse(x, 862, 64, 9, 0, 0, Math.PI * 2); ctx.stroke();
      halo(x, 864, 110, LED_V, 0.42, 0.5, 0.35); halo(x, 900, 260, LED_V, 0.10, 0.7, 0.6);
    }));
    ctx.restore();
  }

  window.VN_METIERS["salle-de-sport"] = {
    G: { x0: 0, x1: 1080, vit: [70, 760], porte: [790, 1010], haut: 840, depoli: 1540, bas: 1540 },   // grande baie claire, sans dépoli
    murCouleur: "#2E3035",
    enseigne: { fond: "#111317", capitales: true },
    store: "#24272D",
    affiche: ["TARIFS ABONNEMENTS", 5],
    horaires: ["LUN – VEN", "6 h – 23 h", "SAM – DIM", "8 h – 20 h"],
    voisinFond: "#1B1E25",

    lumieres(t, c) {
      const m = c.m, vie = m.interieur.vie, ferme = m.sortie.plafonnier, a = c.a, evt = c.evt;
      // rangées : du fond (3) vers la vitrine pendant la phrase ; celle de la vitrine (0) tient jusqu'à la fermeture ;
      // un autre soir (resultat.allume), elles redémarrent de la vitrine vers le fond
      const rangs = RANGS.map((Z, k) => {
        if (t < a - 0.15) return 1 - V.marche(t, k === 0 ? ferme : vie + (3 - k) * 0.32, 0.03);
        return demarre(t, a + 0.14 * k, k);
      });
      const moy = rangs.reduce((s, v) => s + v, 0) / 4;
      const A = t < a ? 1 - V.marche(t, evt, 0.03) : V.marche(t, a + 0.8, 0.03);
      const B = t < a ? 1 - V.marche(t, ferme, 0.03) : V.marche(t, a + 0.95, 0.03);
      // la suspension de l'entrée (V.SUSP1) : éteinte le soir de l'histoire, allumée l'autre soir, après les néons ; c'est
      // son ampoule qui devient le point solaire de la fin
      return { rangs, moy, cA: A, cB: B, cC: 0, p1: 0.6 * moy, p2: 0, lampe: V.marche(t, a + 0.45, 0.1) };
    },
    sources(Lm) { return []; },

    mur(t, Lm) {
      const ctx = V.ctx, css = V.css, eclaire = V.eclaire, halo = V.halo, rr = V.rr, k = luz(Lm, 1840);
      ctx.fillStyle = css(eclaire("#2E3035", 0.12 + 0.75 * k)); ctx.fillRect(-300, 560, 1700, 1000);
      halo(540, 800, 620, FROID, 0.07 * Lm.rangs[3], 0.8, 0.45);
      ctx.fillStyle = css(eclaire("#101113", 1)); ctx.fillRect(-300, 1514, 1700, 26);   // plinthe
      // casiers métalliques (3 colonnes × 3 portes), à gauche
      ctx.fillStyle = "#0C0D10"; ctx.fillRect(76, 982, 216, 558);
      for (let cI = 0; cI < 3; cI++) for (let r = 0; r < 3; r++) {
        const x = 80 + cI * 70, y = 986 + r * 176;
        ctx.fillStyle = css(eclaire("#5A6270", 0.12 + 0.7 * k)); ctx.fillRect(x, y, 66, 172);
        ctx.fillStyle = "rgba(0,0,0,0.38)"; for (let i = 0; i < 4; i++) ctx.fillRect(x + 18, y + 14 + i * 7, 30, 2.5);   // ouïes
        ctx.fillStyle = css(eclaire("#D8DCE2", 0.15 + 0.6 * k)); rr(x + 24, y + 48, 18, 10, 2); ctx.fill();               // porte-étiquette
        ctx.fillStyle = css(eclaire("#2A2C30", 0.4 + 0.4 * k)); ctx.beginPath(); ctx.arc(x + 54, y + 92, 5, 0, Math.PI * 2); ctx.fill();   // serrure
        ctx.fillStyle = `rgba(230,236,255,${0.04 + 0.10 * k})`; ctx.fillRect(x, y, 66, 1.5);
      }
      // bloc de secours (BAES) au-dessus des casiers : toujours allumé, vraie source verte ; il garde la salle lisible
      // quand les néons sont éteints
      ctx.fillStyle = css(eclaire("#E8EAE6", 0.35 + 0.4 * k)); rr(180, 926, 124, 44, 4); ctx.fill();
      ctx.fillStyle = "rgba(60,215,120,0.95)"; rr(186, 931, 112, 34, 2); ctx.fill();
      ctx.fillStyle = "rgba(240,255,245,0.95)"; ctx.beginPath(); ctx.moveTo(196, 948); ctx.lineTo(210, 938); ctx.lineTo(210, 944); ctx.lineTo(226, 944); ctx.lineTo(226, 952); ctx.lineTo(210, 952); ctx.lineTo(210, 958); ctx.closePath(); ctx.fill();
      ctx.font = '13px "Geist"'; ctx.textAlign = "left"; ctx.fillText("SORTIE", 234, 953);
      halo(242, 948, 70, [80, 235, 140], 0.45, 0.45, 0.6); halo(242, 1000, 420, [80, 235, 140], 0.09, 0.8, 0.9);
      // le grand miroir : cadre alu fin ; il renvoie la salle (rangées de néons, dos des consoles)
      const [x0, x1, y0, y1] = MIR;
      ctx.fillStyle = css(eclaire("#8A9098", 0.15 + 0.6 * k)); ctx.fillRect(x0 - 6, y0 - 6, x1 - x0 + 12, y1 - y0 + 12);
      const g = ctx.createLinearGradient(0, y0, 0, y1);
      g.addColorStop(0, css(eclaire("#20232A", 0.25 + 0.6 * Lm.moy))); g.addColorStop(1, css(eclaire("#121418", 0.3 + 0.5 * Lm.moy)));
      ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
      ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
      // la salle dans le miroir (image virtuelle à Z' = 2 × 1860 − Z)
      V.plan(3720 - 1100, () => { ctx.fillStyle = css(eclaire("#18191C", 0.2 + 0.5 * Lm.moy)); ctx.fillRect(-600, 560, 2300, 270); });
      RANGS.forEach((Z, kk) => V.plan(3720 - Z, () => reglette(Lm.rangs[kk], true)));
      TAPIS.forEach(([xc, id]) => V.plan(3720 - ZC, () => {
        const kc = luz(Lm, ZC) * 0.55, on = Lm["c" + id];
        ctx.fillStyle = css(eclaire("#2A2C31", 0.12 + 0.6 * kc)); rr(xc - 112, 1112, 224, 90, 16); ctx.fill();
        ctx.fillStyle = css(eclaire("#2A2C31", 0.1 + 0.5 * kc)); ctx.fillRect(xc - 91, 1196, 14, 280); ctx.fillRect(xc + 77, 1196, 14, 280);
        if (on > 0.01) halo(xc, 1150, 150, ECRAN, 0.12 * on, 0.6, 0.6);
      }));
      ctx.fillStyle = "rgba(200,210,230,0.035)"; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
      ctx.fillStyle = `rgba(230,238,255,${0.03 + 0.04 * Lm.moy})`; ctx.beginPath(); ctx.moveTo(x0 + 120, y0); ctx.lineTo(x0 + 200, y0); ctx.lineTo(x0 + 60, y1); ctx.lineTo(x0 - 20, y1); ctx.closePath(); ctx.fill();
      ctx.restore();
    },

    objets(t, Lm) {
      const ctx = V.ctx, css = V.css, eclaire = V.eclaire, poly = V.poly, plan = V.plan, SOLB = V.SOLB, PLAF = V.PLAF;
      const kM = luz(Lm, 1500);
      // coque repeinte : plafond noir mat, murs anthracite, sol caoutchouc noir en dalles de 1 m
      poly([[40, PLAF, 1000], [1040, PLAF, 1000], [1040, PLAF, 1860], [40, PLAF, 1860]], css(eclaire("#16171A", 0.15 + 0.6 * kM)));
      poly([[40, PLAF, 1000], [40, PLAF, 1860], [40, SOLB, 1860], [40, SOLB, 1000]], css(eclaire("#33363C", 0.1 + 0.6 * kM)));
      poly([[1040, PLAF, 1000], [1040, PLAF, 1860], [1040, SOLB, 1860], [1040, SOLB, 1000]], css(eclaire("#33363C", 0.08 + 0.5 * kM)));
      for (let z = 1000; z < 1860; z += 172) {
        const k = luz(Lm, z + 86), z1 = Math.min(1860, z + 172);
        poly([[40, SOLB, z], [1040, SOLB, z], [1040, SOLB, z1], [40, SOLB, z1]], css(eclaire("#1A1B1D", 0.2 + 0.8 * k)));
      }
      ctx.save(); ctx.globalAlpha = 0.55;
      for (let x = 40; x <= 1040; x += 250) poly([[x - 1.2, SOLB - 0.2, 1000], [x + 1.2, SOLB - 0.2, 1000], [x + 1.2, SOLB - 0.2, 1860], [x - 1.2, SOLB - 0.2, 1860]], "#060607");
      for (let z = 1000; z <= 1860; z += 250) poly([[40, SOLB - 0.2, z - 1.2], [1040, SOLB - 0.2, z - 1.2], [1040, SOLB - 0.2, z + 1.2], [40, SOLB - 0.2, z + 1.2]], "#060607");
      ctx.restore();
      // granulés EPDM du caoutchouc (gris), hasard fixe
      for (let i = 0; i < 260; i++) {
        const X = 50 + 980 * V.h(i, 71), Z = 1010 + 840 * V.h(i, 72);
        if (Z - V.C.z < 30) continue;
        const k = luz(Lm, Z), [x, y, s] = V.P(X, SOLB, Z);
        ctx.fillStyle = css(eclaire("#6A6D73", 0.15 + 0.6 * k), 0.5); ctx.fillRect(x, y, 2.2 * s, 1.1 * s);
      }
      // reflet satiné des rangées sur le caoutchouc, à la verticale de chacune
      RANGS.forEach((Z, k) => { if (Lm.rangs[k] > 0.01 && Z - V.C.z > 30) { const [x, y, s] = V.P(540, SOLB, Z); V.halo(x, y, 420 * s, FROID, 0.07 * Lm.rangs[k], 0.7, 0.18); } });
      // comptoir d'accueil (même place que le comptoir commun : stratifié clair, plateau chêne)
      const kB = 0.1 + 0.7 * luz(Lm, 1500);
      poly([[830, 1240, 1500], [1030, 1240, 1500], [1030, 1240, 1580], [830, 1240, 1580]], css(eclaire("#B89A72", kB)));
      plan(1500, () => {
        ctx.fillStyle = css(eclaire("#6E7176", kB * 0.8)); ctx.fillRect(830, 1246, 200, 294);
        ctx.fillStyle = css(eclaire("#C8A97E", kB)); ctx.fillRect(826, 1240, 208, 8);
        ctx.fillStyle = "rgba(0,0,0,0.25)"; ctx.fillRect(830, 1514, 200, 26);
      });
      disques(Lm);
      rack(Lm, false);
      TAPIS.forEach(([xc, id]) => tapis(xc, Lm["c" + id], id === "C", Lm));
    },

    plafond(t, Lm) {
      RANGS.forEach((Z, k) => V.plan(Z, () => reglette(Lm.rangs[k], false)));
      // suspension industrielle au-dessus de l'entrée, EXACTEMENT en V.SUSP1 : abat-jour dôme en tôle noire, ampoule
      // nue de 8,5 (même place et même taille que le point qui en naît à la fin)
      const [X, Y, Z] = V.SUSP1, on = Lm.lampe || 0, ctx = V.ctx, css = V.css, eclaire = V.eclaire;
      V.plan(Z, () => {
        ctx.fillStyle = "#0B0B0D"; ctx.fillRect(X - 1.2, V.PLAF, 2.4, Y - 46 - V.PLAF);
        ctx.fillStyle = css(eclaire("#2A2C30", 0.3 + 0.4 * on)); ctx.fillRect(X - 5, Y - 48, 10, 8);
        const g = ctx.createLinearGradient(X - 34, 0, X + 34, 0);
        g.addColorStop(0, css(eclaire("#1A1B1E", 0.4 + 0.3 * on))); g.addColorStop(0.45, css(eclaire("#3E4146", 0.35 + 0.45 * on))); g.addColorStop(1, css(eclaire("#16171A", 0.4 + 0.3 * on)));
        ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(X - 7, Y - 41); ctx.lineTo(X + 7, Y - 41);
        ctx.bezierCurveTo(X + 26, Y - 34, X + 34, Y - 18, X + 34, Y - 5); ctx.lineTo(X - 34, Y - 5);
        ctx.bezierCurveTo(X - 34, Y - 18, X - 26, Y - 34, X - 7, Y - 41); ctx.fill();
        ctx.fillStyle = `rgba(230,236,255,${0.10 + 0.08 * Lm.moy})`; ctx.fillRect(X - 30, Y - 7, 60, 2);   // bord roulé
        ctx.fillStyle = css(eclaire("#FFF3DA", 0.15 + 0.85 * on)); ctx.beginPath(); ctx.arc(X, Y - 2, 8.5, 0, Math.PI * 2); ctx.fill();
        if (on > 0.01) { V.halo(X, Y + 4, 34, V.CHAUD, 0.9 * on, 0.45); V.halo(X, Y + 40, 190, V.CHAUD, 0.22 * on, 0.7, 0.8); }
      });
    },

    facade(t, Lm) {
      // lecteur de badge à côté de la porte (voyant : vraie source, minuscule)
      const ctx = V.ctx, css = V.css, eclaire = V.eclaire, rr = V.rr, on = Lm.ouvert > 0.5;
      ctx.fillStyle = css(eclaire("#1A1B1F", 0.6)); rr(1044, 1168, 34, 56, 5); ctx.fill();
      ctx.fillStyle = css(eclaire("#2A2C31", 0.6)); rr(1049, 1176, 24, 30, 3); ctx.fill();
      ctx.fillStyle = "rgba(255,255,255,0.10)"; ctx.fillRect(1049, 1176, 24, 1);
      ctx.fillStyle = on ? "rgba(90,255,150,0.95)" : "rgba(255,80,60,0.9)"; ctx.beginPath(); ctx.arc(1061, 1215, 2.5, 0, Math.PI * 2); ctx.fill();
      V.halo(1061, 1215, 14, on ? [90, 255, 150] : [255, 80, 60], 0.6, 0.4);
    },

    voisinAvant(t) {
      // la lumière froide de nos néons sort par la baie et tombe sur le trottoir
      const Lm = V.lumieres(t), [x, y, s] = V.P(415, 1560, 930);
      V.halo(x, y, 560 * s, FROID, 0.10 * Lm.moy, 0.6, 0.30);
      voisinBiking();
    },
  };
})();
