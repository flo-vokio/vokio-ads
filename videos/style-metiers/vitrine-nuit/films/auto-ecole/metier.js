/* Auto-école Belvédère, métier en module pour « Vitrine de nuit » (BRIEF-METIERS-2 § B et C, 14/12/2026).
   Copié par outils/fabriquer.py dans films/auto-ecole/metier.js. Repères et outils : voir _modele.js.

   Ce qu'on voit :
   - la façade : enseigne bleu nuit, vitrine claire au-dessus d'une bande sablée (on voit la salle de code), l'affiche
     du forfait collée contre la vitre (« PERMIS B 1 290 € », « Code seul 199 € »), vinyle « CODE · CONDUITE · PERMIS B · AAC »,
     agrément préfectoral en vinyle sur la porte sous les horaires, feuille des tarifs (affichage obligatoire) ;
   - la VOITURE-ÉCOLE garée le long du trottoir, de profil (plan Z 955, x −10 à 1179, 3,75 m ; nez à gauche, côté
     conducteur vers la rue ; le plan de rue est reculé pour ce film, z_rue −700) : carrosserie blanche, vitres, roues,
     rétroviseur, lettrage « Belvédère » sur la portière arrière, panneau de toit « AUTO-ÉCOLE » lumineux (vraie source :
     lumière sur le pavillon, la façade et le trottoir) ; elle est partie pendant la sortie (on était dedans) et revient
     sous l'iPhone, pour le résultat ;
   - l'événement vu de la rue (retour.evt) : feux de croisement et feux arrière s'allument, le clignotant gauche bat à
     1,6 Hz (pointe du phare, répétiteur du rétroviseur, bloc arrière, reflet orange au sol) ; tout s'éteint quand la
     caméra est dedans (invisible) ;
   - l'intérieur : salle de code, grand écran mural (une question du code, puis « 38/40 »), affiche des panneaux,
     horloge, deux rangées de chaises à tablette, vues de dos ;
   - la vie (interieur.vie) : l'écran du code passe en veille (l'image et sa lumière bleue disparaissent, le voyant
     rouge de veille s'allume) ;
   - le voisin (Auto-école Horizon) : agence claire, mur à bandeau bleu, photo de route, simulateur de conduite à trois
     écrans, comptoir blanc à bande bleue, vinyle « CODE · CONDUITE · MOTO » sur sa vitre.
   Aucun personnage ; chaque lumière a sa source dessinée ; tout est fonction pure du temps.
*/
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });   // window.VN n'existe qu'une fois la composition lancée
  window.VN_METIERS = window.VN_METIERS || {};

  const ECRAN = [186, 210, 255], PHARE = [255, 244, 228], ORANGE = [255, 148, 36], ROUGE = [255, 46, 36],
        TOIT = [196, 216, 255], RUE = [233, 220, 196];
  const VX = -10, VZ = 955, SOL = 1560;                       // la voiture : nez en x −10, profil dans le plan Z 955 (derrière le lampadaire, Z 930)
  const col = (hx, k) => V.css(V.eclaire(hx, k));

  // ---------- la voiture-école de profil, le long du trottoir (repère local : u depuis le nez vers l'arrière, y négatif
  // = hauteur, en unités « 240 px/m » ; mise à l'échelle K pour l'échelle vraie de la rue, 1 m ≈ 305 px : 3,75 m de long) ----------
  // nez à gauche (côté conducteur vers la rue), x −10 à 1179 : entière dans x 100-940 de l'écran avec le plan de rue
  // reculé (z_rue −700) ; panneau de toit centré en x ≈ 803, loin de l'axe x 540 où la caméra entre et ressort
  const K = 1.27, roues = [197, 807], RR = 74, ARC = 86;
  function caisse(x) {
    x.beginPath();
    x.moveTo(14, -44);
    x.bezierCurveTo(2, -60, 0, -100, 2, -128);                // bouclier avant
    x.bezierCurveTo(4, -150, 10, -168, 26, -178);
    x.bezierCurveTo(90, -196, 180, -212, 268, -224);          // capot
    x.lineTo(284, -228);
    x.bezierCurveTo(332, -262, 392, -306, 452, -316);         // pare-brise, montant avant
    x.bezierCurveTo(560, -324, 730, -322, 822, -312);         // pavillon
    x.bezierCurveTo(862, -308, 884, -298, 894, -280);         // becquet
    x.bezierCurveTo(908, -236, 924, -192, 932, -150);         // hayon
    x.lineTo(936, -100);
    x.bezierCurveTo(936, -70, 932, -50, 922, -42);            // bouclier arrière
    x.lineTo(886, -40);
    x.arc(roues[1], -74, ARC, 0.406, Math.PI - 0.406, true);  // passage de roue arrière
    x.lineTo(276, -40);
    x.arc(roues[0], -74, ARC, 0.406, Math.PI - 0.406, true);  // passage de roue avant
    x.closePath();
  }
  function vitres(x) {
    x.beginPath();
    x.moveTo(306, -236);
    x.bezierCurveTo(344, -264, 392, -298, 446, -305);
    x.bezierCurveTo(550, -313, 690, -312, 770, -304);
    x.bezierCurveTo(792, -300, 804, -282, 808, -254);
    x.lineTo(306, -236);
    x.closePath();
  }
  function roue(x, u) {
    x.fillStyle = "#0E0E10"; x.beginPath(); x.arc(u, -74, RR, 0, Math.PI * 2); x.fill();
    x.strokeStyle = "rgba(233,220,196,0.16)"; x.lineWidth = 3; x.beginPath(); x.arc(u, -74, RR - 4, -2.5, -0.6); x.stroke();   // flanc, lumière du lampadaire
    const g = x.createLinearGradient(u, -124, u, -24);                                                                        // jante alliage cinq branches
    g.addColorStop(0, col("#C4C9D0", 0.51)); g.addColorStop(1, col("#5A5F66", 0.37));
    x.fillStyle = g; x.beginPath(); x.arc(u, -74, 50, 0, Math.PI * 2); x.fill();
    x.fillStyle = "#1A1B1F";
    for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + Math.PI / 5 + i * 2 * Math.PI / 5;
      x.beginPath(); x.moveTo(u + 16 * Math.cos(a - 0.30), -74 + 16 * Math.sin(a - 0.30)); x.lineTo(u + 44 * Math.cos(a - 0.42), -74 + 44 * Math.sin(a - 0.42));
      x.arc(u, -74, 44, a - 0.42, a + 0.42); x.lineTo(u + 16 * Math.cos(a + 0.30), -74 + 16 * Math.sin(a + 0.30)); x.closePath(); x.fill(); }
    x.strokeStyle = col("#3A3D42", 0.5); x.lineWidth = 2; x.beginPath(); x.arc(u, -74, 50, 0, Math.PI * 2); x.stroke();
    x.fillStyle = col("#9EA3AA", 0.48); x.beginPath(); x.arc(u, -74, 11, 0, Math.PI * 2); x.fill();
  }
  function voiture(t, Lm) {
    const toit = Lm.toit, ph = Lm.phares, cg = Lm.clig;
    V.plan(VZ, () => {
      const x = V.ctx;
      x.save(); x.translate(VX, SOL); x.scale(K, K);
      // ombre au sol, dessous de caisse, passages de roue, roues
      x.fillStyle = "rgba(3,3,6,0.85)"; x.beginPath(); x.ellipse(468, 2, 480, 9, 0, 0, Math.PI * 2); x.fill();
      x.fillStyle = "#050507"; x.fillRect(110, -44, 790, 44);
      roues.forEach(u => { x.fillStyle = "#060608"; x.beginPath(); x.arc(u, -74, ARC, Math.PI, 0); x.lineTo(u + ARC, 0); x.lineTo(u - ARC, 0); x.closePath(); x.fill(); });
      roues.forEach(u => roue(x, u));
      // la carrosserie : blanc, éclairé d'en haut (lampadaire), flanc plus sombre vers le bas
      caisse(x);
      const g = x.createLinearGradient(0, -330, 0, -40);
      g.addColorStop(0, col("#E6E8EA", 0.62)); g.addColorStop(0.30, col("#E2E4E6", 0.50)); g.addColorStop(0.34, col("#E2E4E6", 0.40));
      g.addColorStop(0.60, col("#DADDE0", 0.27)); g.addColorStop(1, col("#C8CBCF", 0.12));
      x.fillStyle = g; x.fill();
      x.save(); caisse(x); x.clip();
      V.halo((1130 - VX) / K, -300, 520, RUE, 0.20, 0.7, 0.7);                      // le lampadaire, juste devant, au-dessus du coffre
      V.halo(640, -328, 260, TOIT, 0.30 * toit, 0.6, 0.5);                           // le panneau de toit sur le pavillon
      x.fillStyle = "rgba(255,248,236,0.13)"; x.beginPath(); x.moveTo(40, -168); x.bezierCurveTo(300, -176, 600, -180, 900, -186); x.lineTo(900, -183); x.bezierCurveTo(600, -177, 300, -173, 40, -165); x.closePath(); x.fill();
      x.fillStyle = "rgba(0,0,0,0.10)"; x.fillRect(0, -164, 940, 10);               // nervure de caisse et son ombre
      x.fillStyle = col("#2A2C30", 0.6); x.fillRect(0, -64, 940, 24);                // bas de caisse en plastique
      x.fillStyle = "rgba(255,255,255,0.05)"; x.fillRect(0, -64, 940, 2);
      x.restore();
      // vitres teintées, reflets du lampadaire et du panneau de toit
      vitres(x);
      const gv = x.createLinearGradient(0, -312, 0, -234);
      gv.addColorStop(0, "#2A3038"); gv.addColorStop(0.5, "#161A20"); gv.addColorStop(1, "#0E1014");
      x.fillStyle = gv; x.fill();
      x.save(); vitres(x); x.clip();
      x.fillStyle = "rgba(233,220,196,0.10)"; x.beginPath(); x.moveTo(350, -320); x.lineTo(400, -320); x.lineTo(340, -230); x.lineTo(290, -230); x.closePath(); x.fill();
      x.fillStyle = "rgba(233,220,196,0.06)"; x.beginPath(); x.moveTo(640, -320); x.lineTo(720, -320); x.lineTo(660, -230); x.lineTo(580, -230); x.closePath(); x.fill();
      if (toit > 0.01) { x.fillStyle = `rgba(196,216,255,${0.10 * toit})`; x.fillRect(520, -314, 240, 6); }
      x.restore();
      x.fillStyle = "#0A0B0D"; x.fillRect(552, -314, 20, 80);                        // montant central
      x.strokeStyle = "#0A0B0D"; x.lineWidth = 4; vitres(x); x.stroke();
      // découpes des portières, poignées, trappe à carburant
      x.strokeStyle = "rgba(0,0,0,0.42)"; x.lineWidth = 2;
      x.beginPath(); x.moveTo(302, -234); x.bezierCurveTo(292, -170, 288, -110, 300, -48); x.stroke();
      x.beginPath(); x.moveTo(562, -234); x.lineTo(560, -46); x.stroke();
      x.beginPath(); x.moveTo(810, -252); x.bezierCurveTo(800, -170, 760, -150, 748, -120); x.bezierCurveTo(740, -96, 730, -70, 726, -48); x.stroke();
      [[492, -208], [716, -210]].forEach(([u, y]) => { x.fillStyle = col("#D8DBDE", 0.38); V.rr(u, y, 40, 9, 4.5); x.fill();
        x.fillStyle = "rgba(0,0,0,0.35)"; x.fillRect(u + 3, y + 7, 34, 2); });
      x.strokeStyle = "rgba(0,0,0,0.3)"; x.lineWidth = 1.5; x.beginPath(); x.arc(858, -196, 13, 0, Math.PI * 2); x.stroke();
      // lettrage vinyle sur la portière arrière : le nom de l'auto-école
      texte(x, "AUTO-ÉCOLE", 662, -150, '11px "Geist"', col("#1E3A78", 0.55), 3);
      texte(x, "Belvédère", 662, -116, 'italic 40px "Instrument Serif"', col("#1E3A78", 0.55));
      x.fillStyle = col("#C8323F", 0.5); x.fillRect(604, -104, 116, 3);
      // rétroviseur (coque blanche, embase noire, répétiteur orange)
      x.fillStyle = "#0B0C0E"; x.beginPath(); x.moveTo(304, -234); x.lineTo(330, -236); x.lineTo(322, -248); x.lineTo(306, -248); x.closePath(); x.fill();
      x.fillStyle = col("#E2E4E6", 0.5); V.rr(282, -272, 50, 28, 11); x.fill();
      x.fillStyle = "rgba(0,0,0,0.25)"; V.rr(282, -254, 50, 10, 5); x.fill();
      x.fillStyle = cg > 0.02 ? `rgba(255,170,60,${0.55 + 0.45 * cg})` : col("#7A4A1A", 0.5); V.rr(288, -248, 38, 5, 2.5); x.fill();
      // optique avant : bloc phare étiré sur l'aile, clignotant ambre à la pointe
      x.beginPath(); x.moveTo(6, -140); x.lineTo(22, -168); x.lineTo(112, -188); x.lineTo(128, -178); x.lineTo(92, -160); x.lineTo(22, -136); x.closePath();
      x.fillStyle = col("#9AA2AC", 0.30); x.fill(); x.strokeStyle = "#0C0D10"; x.lineWidth = 2; x.stroke();
      x.fillStyle = ph > 0.02 ? `rgba(255,250,238,${0.6 + 0.4 * ph})` : col("#C8CED6", 0.35); V.rr(46, -172, 40, 13, 6); x.fill();
      x.fillStyle = cg > 0.02 ? `rgba(255,165,50,${0.6 + 0.4 * cg})` : col("#B07A30", 0.35);
      x.beginPath(); x.moveTo(8, -141); x.lineTo(20, -164); x.lineTo(34, -166); x.lineTo(26, -139); x.closePath(); x.fill();
      x.fillStyle = "#121316"; V.rr(4, -122, 22, 44, 6); x.fill(); x.fillStyle = "#1A1B1F"; V.rr(18, -84, 30, 12, 6); x.fill();
      // feu arrière : rouge (allumé avec les phares) et clignotant ambre en bas du bloc
      x.beginPath(); x.moveTo(894, -278); x.lineTo(918, -234); x.lineTo(930, -176); x.lineTo(914, -182); x.lineTo(892, -246); x.closePath();
      x.fillStyle = ph > 0.02 ? `rgba(255,60,48,${0.55 + 0.4 * ph})` : col("#6A1418", 0.6); x.fill();
      x.beginPath(); x.moveTo(914, -200); x.lineTo(929, -184); x.lineTo(930, -176); x.lineTo(914, -182); x.closePath();
      x.fillStyle = cg > 0.02 ? `rgba(255,165,50,${0.6 + 0.4 * cg})` : col("#8A5A22", 0.4); x.fill();
      x.fillStyle = "#121316"; x.beginPath(); x.moveTo(752, -318); x.quadraticCurveTo(778, -338, 792, -316); x.closePath(); x.fill();   // antenne requin
      // le panneau de toit « AUTO-ÉCOLE » : boîtier en plastique bleu éclairé de l'intérieur, sur deux patins
      x.fillStyle = "#0C0D10"; x.fillRect(556, -328, 22, 7); x.fillRect(702, -328, 22, 7);
      x.beginPath(); x.moveTo(536, -326); x.lineTo(744, -326); x.lineTo(732, -380); x.lineTo(548, -380); x.closePath();
      const gp = x.createLinearGradient(0, -380, 0, -326);
      gp.addColorStop(0, col("#3A6CD8", 0.30 + 0.70 * toit)); gp.addColorStop(1, col("#1E4AA8", 0.25 + 0.60 * toit));
      x.fillStyle = gp; x.fill(); x.strokeStyle = "#0E1220"; x.lineWidth = 2; x.stroke();
      x.fillStyle = col("#E8EEF8", 0.25 + 0.75 * toit); x.fillRect(536, -330, 208, 4);
      x.fillStyle = `rgba(255,255,255,${0.12 + 0.12 * toit})`; x.fillRect(550, -378, 180, 2);
      texte(x, "AUTO-ÉCOLE", 640, -343, '700 27px "Inter"', toit > 0.02 ? `rgba(255,255,255,${0.35 + 0.65 * toit})` : col("#DDE4F0", 0.3), 1);
      // les lumières (additives), une source dessinée chacune
      V.halo(640, -354, 120, TOIT, 0.30 * toit, 0.5, 0.45);
      V.halo(640, -336, 340, TOIT, 0.12 * toit, 0.7, 0.5);
      if (ph > 0.01) { V.halo(66, -166, 54, PHARE, 0.9 * ph, 0.4, 0.6); V.halo(30, -160, 200, PHARE, 0.30 * ph, 0.6, 0.5); V.halo(914, -230, 40, ROUGE, 0.6 * ph, 0.45, 1.3); }
      if (cg > 0.01) { V.halo(20, -152, 46, ORANGE, 0.95 * cg, 0.4); V.halo(20, -150, 150, ORANGE, 0.28 * cg, 0.6, 0.7);
        V.halo(307, -246, 34, ORANGE, 0.75 * cg, 0.4, 0.6); V.halo(922, -186, 30, ORANGE, 0.8 * cg, 0.4); }
      x.restore();
    });
  }

  // ---------- l'écran de code (mur du fond, plan 1860) ----------
  function ecranCode(x, t, Lm) {
    const e = Lm.ecran, X0 = 336, Y0 = 931, W = 408, H = 223;
    x.fillStyle = "#0A0A0C"; V.rr(X0 - 7, Y0 - 7, W + 14, H + 16, 5); x.fill();                    // cadre
    x.fillStyle = "#121318"; x.fillRect(X0, Y0, W, H);                                               // dalle éteinte
    if (e > 0.01) {
      x.save(); x.globalAlpha = e; x.beginPath(); x.rect(X0, Y0, W, H); x.clip();
      const q = t < V.MZ.retour.vitre || t > V.MZ.resultat.allume - 0.5;                               // vu de la rue : une question ; dedans : le résultat
      if (q) {
        // une question du code : vue du poste de conduite (route, ligne, panneau), réponses A B C en bas
        const gc = x.createLinearGradient(0, Y0, 0, Y0 + 120); gc.addColorStop(0, "#8FB4DA"); gc.addColorStop(1, "#D6E2EC");
        x.fillStyle = gc; x.fillRect(X0, Y0, W, 120);
        x.fillStyle = "#5E7A52"; x.fillRect(X0, Y0 + 110, W, 66);
        x.fillStyle = "#4A4E56"; x.beginPath(); x.moveTo(X0 + 188, Y0 + 110); x.lineTo(X0 + 222, Y0 + 110); x.lineTo(X0 + 330, Y0 + 176); x.lineTo(X0 + 70, Y0 + 176); x.closePath(); x.fill();
        x.fillStyle = "#F2F2EE"; for (let i = 0; i < 3; i++) x.fillRect(X0 + 203, Y0 + 116 + i * 20, 4, 10 + i * 2);
        x.fillStyle = "#3A3A3E"; x.fillRect(X0 + 300, Y0 + 70, 4, 50);                                  // panneau « danger »
        x.fillStyle = "#D02A2A"; x.beginPath(); x.moveTo(X0 + 302, Y0 + 40); x.lineTo(X0 + 326, Y0 + 80); x.lineTo(X0 + 278, Y0 + 80); x.closePath(); x.fill();
        x.fillStyle = "#F6F4EE"; x.beginPath(); x.moveTo(X0 + 302, Y0 + 52); x.lineTo(X0 + 316, Y0 + 75); x.lineTo(X0 + 288, Y0 + 75); x.closePath(); x.fill();
        x.fillStyle = "#1E2A44"; x.fillRect(X0, Y0 + 176, W, 47);
        ["A", "B", "C"].forEach((l, i) => { const bx = X0 + 12 + i * 132;
          x.fillStyle = "#2E4A86"; V.rr(bx, Y0 + 184, 122, 30, 4); x.fill();
          x.fillStyle = "#F2F4F8"; x.font = '700 16px "Inter"'; x.textAlign = "left"; x.fillText(l, bx + 9, Y0 + 205);
          x.fillStyle = "rgba(242,244,248,0.7)"; x.fillRect(bx + 30, Y0 + 197, 70 - 14 * i, 4); });
        x.fillStyle = "rgba(10,14,24,0.7)"; V.rr(X0 + 10, Y0 + 10, 64, 24, 4); x.fill();
        x.fillStyle = "#F2F4F8"; x.font = '600 14px "Inter"'; x.textAlign = "center"; x.fillText("12/40", X0 + 42, Y0 + 27);
      } else {
        // fin de série : le score, en grand
        const gb = x.createLinearGradient(0, Y0, 0, Y0 + H); gb.addColorStop(0, "#1C3466"); gb.addColorStop(1, "#122248");
        x.fillStyle = gb; x.fillRect(X0, Y0, W, H);
        x.textAlign = "center"; x.fillStyle = "rgba(230,238,252,0.8)"; x.font = '500 15px "Inter"'; x.letterSpacing = "4px"; x.fillText("SÉRIE TERMINÉE", 540, Y0 + 44); x.letterSpacing = "0px";
        x.fillStyle = "#FFFFFF"; x.font = '800 92px "Inter"'; x.fillText("38/40", 540, Y0 + 148);
        x.fillStyle = "#3FBF6A"; V.rr(470, Y0 + 170, 140, 26, 13); x.fill();
        x.fillStyle = "#FFFFFF"; x.font = '700 14px "Inter"'; x.fillText("RÉUSSI", 540, Y0 + 188);
      }
      x.restore();
    }
    // reflet discret de la salle sur la dalle (le verre reste du verre, allumé ou non)
    x.fillStyle = `rgba(255,236,210,${0.04 + 0.04 * Lm.p1})`; x.beginPath(); x.moveTo(X0 + 40, Y0); x.lineTo(X0 + 110, Y0); x.lineTo(X0 + 50, Y0 + H); x.lineTo(X0, Y0 + H); x.closePath(); x.fill();
    // voyant de veille : rouge quand l'écran dort
    const veille = Lm.ouvert * (1 - e);
    x.fillStyle = veille > 0.05 ? `rgba(255,50,40,${0.5 + 0.5 * veille})` : "#2A1414"; x.beginPath(); x.arc(X0 + W - 6, Y0 + H + 4, 2.6, 0, Math.PI * 2); x.fill();
    if (veille > 0.05) V.halo(X0 + W - 6, Y0 + H + 4, 14, [255, 50, 40], 0.7 * veille, 0.4);
    // la lumière de l'écran sur le mur
    V.halo(540, 1040, 560, ECRAN, 0.30 * e, 0.7, 0.75);
    V.halo(540, 1040, 260, ECRAN, 0.18 * e, 0.6, 0.7);
  }

  // ---------- une chaise de salle de code, vue de dos (dossier rembourré bleu, piètement noir, tablette à droite) ----------
  function chaise(X, Z, Lm, tab) {
    const k = 0.10 + 0.42 * Lm.p1, e = Lm.ecran;
    if (tab) {   // tablette écritoire (stratifié bois) et le boîtier de réponse posé dessus
      V.poly([[X + 44, 1364, Z + 10], [X + 96, 1364, Z + 10], [X + 96, 1364, Z + 118], [X + 34, 1364, Z + 118]], col("#9A7652", k * 1.15 + 0.08 * e));
      V.poly([[X + 58, 1362, Z + 46], [X + 80, 1362, Z + 46], [X + 80, 1362, Z + 76], [X + 58, 1362, Z + 76]], col("#E4E2DC", k * 1.2 + 0.10 * e));
      V.plan(Z + 10, () => { const x = V.ctx; x.fillStyle = col("#7A5C40", k); x.fillRect(X + 44, 1364, 52, 5); x.fillStyle = "#111114"; x.fillRect(X + 84, 1369, 5, 60); });
    }
    V.plan(Z + 96, () => { const x = V.ctx; x.fillStyle = col("#1C1D22", 0.4 + 0.3 * k); x.fillRect(X - 48, 1424, 5, 116); x.fillRect(X + 43, 1424, 5, 116); });
    V.plan(Z, () => {
      const x = V.ctx;
      x.fillStyle = col("#1C1D22", 0.4 + 0.3 * k); x.fillRect(X - 53, 1330, 6, 210); x.fillRect(X + 47, 1330, 6, 210);   // montants (luge)
      x.fillStyle = col("#1E2C4A", k * 0.8); V.rr(X - 60, 1412, 120, 16, 6); x.fill();                              // assise (chant)
      const g = x.createLinearGradient(0, 1298, 0, 1416);
      g.addColorStop(0, col("#34507E", k * 1.1)); g.addColorStop(1, col("#1E3050", k * 0.8));
      x.fillStyle = g; V.rr(X - 56, 1298, 112, 118, 16); x.fill();                                                    // dossier
      x.strokeStyle = "rgba(0,0,0,0.25)"; x.lineWidth = 2; V.rr(X - 50, 1304, 100, 106, 12); x.stroke();            // couture
      // lumière de bord : l'écran, devant elle, dessine le haut du dossier
      if (e > 0.01) { x.fillStyle = `rgba(186,210,255,${0.30 * e})`; V.rr(X - 50, 1298, 100, 3, 1.5); x.fill(); }
      x.fillStyle = `rgba(255,236,210,${0.05 + 0.10 * Lm.p1})`; V.rr(X - 44, 1302, 88, 3, 1.5); x.fill();
    });
  }

  // ---------- l'affiche contre la vitre de gauche (plan 1000, dessinée avec la façade ; la vitre de droite reste dégagée : l'axe de la poussée) ----------
  function texte(x, s, X, Y, font, fill, esp = 0) { x.save(); x.font = font; x.fillStyle = fill; x.textAlign = "center"; x.letterSpacing = esp + "px"; x.fillText(s, X, Y); x.restore(); }
  function affiches(x, Lm) {
    const k = 0.34 + 0.30 * Lm.ens + 0.12 * Lm.p1;
    // « PERMIS B », le forfait, prix en gros
    const X0 = 96, Y0 = 872, W = 186, H = 246;
    x.fillStyle = col("#F3F0E8", k); x.fillRect(X0, Y0, W, H);
    x.fillStyle = col("#1F3F8A", k); x.fillRect(X0, Y0, W, 52);
    texte(x, "PERMIS B", X0 + W / 2, Y0 + 36, '700 27px "Inter"', col("#FFFFFF", k), 1);
    texte(x, "Forfait 20 h de conduite", X0 + W / 2, Y0 + 80, '500 13px "Inter"', col("#2A2E38", k));
    texte(x, "1 290 €", X0 + W / 2, Y0 + 140, '800 46px "Inter"', col("#14244E", k));
    texte(x, "code inclus", X0 + W / 2, Y0 + 166, '500 14px "Inter"', col("#2A2E38", k));
    x.fillStyle = col("#C8323F", k); x.fillRect(X0 + 18, Y0 + 186, W - 36, 3);
    texte(x, "Code seul  199 €", X0 + W / 2, Y0 + 218, '700 16px "Inter"', col("#B8283A", k));
    x.fillStyle = `rgba(255,255,255,${0.10 * k})`; x.fillRect(X0 - 4, Y0 - 3, 20, 7); x.fillRect(X0 + W - 16, Y0 - 3, 20, 7);
  }

  window.VN_METIERS["auto-ecole"] = {
    murCouleur: "#3A3D44",                                    // mur peint gris bleuté (salle de code)
    enseigne: { fond: "#0F1A2E", capitales: false },         // bandeau bleu nuit, lettres crème en italique
    store: "#1E2E52",                                        // toile bleu marine
    affiche: ["TARIFS", 6],                                  // affichage des prix (obligatoire), contre la vitre
    horaires: ["LUN – VEN", "9 h – 19 h", "SAM 9 h – 13 h"],
    voisinFond: "#B4B8BE",                                   // le voisin : agence claire et froide (mur blanc cassé)
    // vitrine claire (on voit la salle de code), bande sablée basse de y 1400 à 1540
    G: { x0: 0, x1: 1080, vit: [70, 760], porte: [790, 1010], haut: 840, depoli: 1400, bas: 1540 },

    lumieres(t, c) {
      const m = c.m;
      const toit = V.cl(1 - V.marche(t, m.sortie.enseigne, 0.1) + V.marche(t, c.a, 0.4));            // panneau de toit : comme l'enseigne
      const ecran = V.cl(1 - V.marche(t, m.interieur.vie, 0.12) + V.marche(t, c.a, 0.4)) * c.fin;     // l'écran du code se met en veille
      const fin = m.comptoir.entre;                                                                   // tout s'éteint pendant qu'on est dedans
      const phares = V.marche(t, c.evt, 0.08) * (1 - V.marche(t, fin, 0.2));
      let clig = 0;
      if (t >= c.evt && t < fin) { const f = ((t - c.evt) * 1.6) % 1; clig = V.lisse(0, 0.05, f) * (1 - V.lisse(0.47, 0.53, f)); }
      // la voiture est partie pendant qu'on était dedans (la sortie montre la boutique qui ferme) ; elle revient sous l'iPhone
      const voiture = (t >= m.sortie.recul && t < m.tel.approche) ? 0 : 1;
      return { toit, ecran, phares, clig, voiture };
    },
    // la lumière de l'écran traverse la bande sablée
    sources(Lm) { return [[540, 1040, 1860, ECRAN, 300, 0.40 * Lm.ecran]]; },

    mur(t, Lm) {
      const x = V.ctx, k = 0.12 + 0.45 * Lm.p1 + 0.25 * Lm.ecran;
      // affiche des panneaux de signalisation (à gauche)
      x.fillStyle = col("#EDEAE2", k); x.fillRect(138, 958, 164, 206);
      texte(x, "SIGNALISATION", 220, 980, '600 12px "Inter"', col("#2A2E38", k), 2);
      const sig = (i, j) => { const cx = 170 + i * 50, cy = 1012 + j * 50, f = (i + j * 3) % 6;
        if (f === 0) { x.fillStyle = col("#C8283A", k); x.beginPath(); x.moveTo(cx, cy - 16); x.lineTo(cx + 18, cy + 14); x.lineTo(cx - 18, cy + 14); x.closePath(); x.fill(); x.fillStyle = col("#F6F4EE", k); x.beginPath(); x.moveTo(cx, cy - 7); x.lineTo(cx + 10, cy + 10); x.lineTo(cx - 10, cy + 10); x.closePath(); x.fill(); }
        if (f === 1) { x.fillStyle = col("#C8283A", k); x.beginPath(); x.arc(cx, cy, 16, 0, Math.PI * 2); x.fill(); x.fillStyle = col("#F6F4EE", k); x.beginPath(); x.arc(cx, cy, 11, 0, Math.PI * 2); x.fill(); }
        if (f === 2) { x.fillStyle = col("#2456B0", k); x.beginPath(); x.arc(cx, cy, 16, 0, Math.PI * 2); x.fill(); x.fillStyle = col("#F6F4EE", k); x.fillRect(cx - 2, cy - 10, 4, 20); }
        if (f === 3) { x.fillStyle = col("#C8283A", k); x.beginPath(); for (let n = 0; n < 8; n++) { const a = Math.PI / 8 + n * Math.PI / 4; x.lineTo(cx + 16 * Math.cos(a), cy + 16 * Math.sin(a)); } x.closePath(); x.fill(); }
        if (f === 4) { x.fillStyle = col("#C8283A", k); x.beginPath(); x.moveTo(cx - 18, cy - 14); x.lineTo(cx + 18, cy - 14); x.lineTo(cx, cy + 16); x.closePath(); x.fill(); x.fillStyle = col("#F6F4EE", k); x.beginPath(); x.moveTo(cx - 9, cy - 9); x.lineTo(cx + 9, cy - 9); x.lineTo(cx, cy + 7); x.closePath(); x.fill(); }
        if (f === 5) { x.fillStyle = col("#2456B0", k); x.fillRect(cx - 15, cy - 15, 30, 30); x.fillStyle = col("#F6F4EE", k); x.fillRect(cx - 4, cy - 10, 8, 20); } };
      for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) sig(i, j);
      // horloge murale (à droite, au-dessus du comptoir)
      x.fillStyle = col("#E8E6E0", k); x.beginPath(); x.arc(880, 980, 30, 0, Math.PI * 2); x.fill();
      x.strokeStyle = "#141416"; x.lineWidth = 4; x.beginPath(); x.arc(880, 980, 30, 0, Math.PI * 2); x.stroke();
      x.lineWidth = 3; x.lineCap = "round"; x.beginPath(); x.moveTo(880, 980); x.lineTo(880 + 14 * Math.sin(5.2), 980 - 14 * Math.cos(5.2)); x.stroke();
      x.lineWidth = 2; x.beginPath(); x.moveTo(880, 980); x.lineTo(880 + 22 * Math.sin(1.05), 980 - 22 * Math.cos(1.05)); x.stroke(); x.lineCap = "butt";
      // l'écran de code et son support
      x.fillStyle = "#0E0E10"; x.fillRect(520, 1160, 40, 10);
      ecranCode(x, t, Lm);
    },

    objets(t, Lm) {
      // la lumière de l'écran sur le sol de la salle
      const [fx, fy, fs] = V.P(540, 1540, 1760);
      V.halo(fx, fy, 520 * fs, ECRAN, 0.16 * Lm.ecran, 0.6, 0.3);
      // deux rangées de chaises face à l'écran
      // sol en dalles plombantes (joints), la flaque de la suspension
      for (let Z = 1060; Z < 1860; Z += 100) V.poly([[40, 1539.5, Z], [1040, 1539.5, Z], [1040, 1539.5, Z + 3], [40, 1539.5, Z + 3]], "rgba(0,0,0,0.35)");
      for (let X = 90; X < 1040; X += 100) V.poly([[X, 1539.5, 1000], [X + 3, 1539.5, 1000], [X + 3, 1539.5, 1860], [X, 1539.5, 1860]], "rgba(0,0,0,0.30)");
      const [sx, sy, ss] = V.P(500, 1540, 1420);
      V.halo(sx, sy, 420 * ss, [255, 196, 120], 0.10 * Lm.p1, 0.6, 0.35);
      [300, 480, 660, 840].forEach(X => chaise(X, 1690, Lm, false));
      [420, 640].forEach(X => chaise(X, 1550, Lm, true));
      // l'accueil : sur le comptoir commun, le dos d'un moniteur (sa lumière déborde sur le mur) et des livrets de code
      V.plan(1500, () => {
        const x = V.ctx, k = 0.14 + 0.45 * Lm.p1;
        V.halo(978, 1180, 90, ECRAN, 0.22 * Lm.ouvert, 0.5, 0.9);
        x.fillStyle = "#16171B"; x.fillRect(970, 1214, 16, 26); x.fillRect(952, 1236, 52, 5);
        x.fillStyle = col("#2A2C32", 0.5 + 0.3 * Lm.p1); V.rr(938, 1140, 82, 76, 4); x.fill();
        ["#2456B0", "#C8283A", "#E8B030", "#2456B0"].forEach((c, i) => { x.fillStyle = col(c, k); x.fillRect(850, 1232 - i * 6, 60 - 3 * (i % 2), 6); });
      });
    },

    facade(t, Lm) {
      const x = V.ctx, e = Lm.ens;
      affiches(x, Lm);
      // vinyle blanc au-dessus de la bande sablée (vitre de droite)
      texte(x, "CODE  ·  CONDUITE  ·  PERMIS B  ·  AAC", 532, 1388, '14px "Geist"', `rgba(240,238,232,${0.45 + 0.25 * e})`, 3);
      // agrément préfectoral (numéro fictif), en vinyle sous les horaires de la porte
      texte(x, "AGRÉMENT PRÉFECTORAL", 900, 1098, '9px "Geist"', `rgba(240,236,228,${0.40 + 0.22 * e})`, 2);
      texte(x, "N° E 13 013 0427 0", 900, 1113, '11px "Geist"', `rgba(240,236,228,${0.42 + 0.22 * e})`, 1);
      // la lumière du panneau de toit sur la façade derrière la voiture (la porte vitrée, le trumeau)
      V.halo(VX + 640 * K, 1100, 300, TOIT, 0.08 * Lm.toit * Lm.voiture, 0.7, 0.7);
    },

    // le voisin, Auto-école Horizon : agence claire et froide, d'une autre allure que la nôtre (mur blanc à bandeau
    // bleu, photo de route, simulateur de conduite à trois écrans, comptoir blanc) ; vitrine claire jusqu'à y 1400
    voisin(t) {   // mur du fond (plan 1700 déjà ouvert)
      const x = V.ctx, k = 0.62;
      x.fillStyle = col("#2E5FB8", k); x.fillRect(1000, 990, 1300, 58);
      texte(x, "PERMIS B  ·  MOTO  ·  CODE  ·  AAC", 1700, 1028, '24px "Geist"', col("#F4F6FA", 0.9), 6);
      // photo encadrée : une route qui file vers les collines
      x.fillStyle = "#1A1C20"; x.fillRect(1236, 1096, 300, 180);
      const gc = x.createLinearGradient(0, 1104, 0, 1200); gc.addColorStop(0, col("#8FB4DA", k)); gc.addColorStop(1, col("#E8D8BC", k));
      x.fillStyle = gc; x.fillRect(1244, 1104, 284, 96);
      x.fillStyle = col("#5E7A52", k); x.beginPath(); x.moveTo(1244, 1200); x.quadraticCurveTo(1330, 1170, 1420, 1192); x.quadraticCurveTo(1480, 1176, 1528, 1196); x.lineTo(1528, 1268); x.lineTo(1244, 1268); x.closePath(); x.fill();
      x.fillStyle = col("#4A4E56", k); x.beginPath(); x.moveTo(1380, 1196); x.lineTo(1392, 1196); x.lineTo(1470, 1268); x.lineTo(1300, 1268); x.closePath(); x.fill();
      x.fillStyle = col("#F2F2EE", k); for (let i = 0; i < 3; i++) x.fillRect(1385 - i, 1204 + i * 22, 3, 9 + i * 3);
      // plinthe
      x.fillStyle = col("#C8CACE", 0.5); x.fillRect(1000, 1526, 1300, 14);
    },
    voisinAvant(t) {   // ce qui est entre sa vitre et son mur du fond (dessiné avant la façade : cadres et sablé passent devant)
      const x = V.ctx, L2 = V.L2, NEU = [246, 236, 218], k = 0.6;
      x.save(); x.beginPath();
      [[L2.vit[0], L2.vit[1]], [L2.porte[0], L2.porte[1]]].forEach(([a, b]) => { const [x0, y0] = V.P(a, L2.haut, 1000), [x1, y1] = V.P(b, L2.bas, 1000); x.rect(x0, y0, x1 - x0, y1 - y0); });
      x.clip();
      // le sol (grandes dalles claires)
      V.poly([[1180, 1540, 1000], [2260, 1540, 1000], [2260, 1540, 1700], [1180, 1540, 1700]], col("#8C8E92", 0.5));
      for (let Z = 1100; Z < 1700; Z += 120) V.poly([[1180, 1539.5, Z], [2260, 1539.5, Z], [2260, 1539.5, Z + 4], [1180, 1539.5, Z + 4]], "rgba(0,0,0,0.18)");
      // le simulateur de conduite : trois grands écrans sur un portique, baquet vu de dos sur son châssis, volant
      V.plan(1470, () => {
        const y = V.ctx;
        y.fillStyle = "#141518"; y.fillRect(1352, 1196, 8, 344); y.fillRect(1688, 1196, 8, 344); y.fillRect(1352, 1190, 344, 8);
        [[1362, -1], [1472, 0], [1582, 1]].forEach(([sx, d]) => {
          y.fillStyle = "#0C0C0E"; y.fillRect(sx - 3, 1199, 110, 72);
          const g = y.createLinearGradient(0, 1203, 0, 1267); g.addColorStop(0, "#9CC0E6"); g.addColorStop(0.5, "#DCE6EE"); g.addColorStop(0.51, "#5E7A52"); g.addColorStop(1, "#4A5A44");
          y.fillStyle = g; y.fillRect(sx + 1, 1203, 102, 64);
          y.fillStyle = "#50545C"; y.beginPath(); y.moveTo(sx + 50 - 50 * d, 1236); y.lineTo(sx + 54 - 50 * d, 1236); y.lineTo(sx + 84 - 90 * d, 1267); y.lineTo(sx + 20 - 90 * d, 1267); y.closePath(); y.fill(); });
        V.halo(1524, 1236, 260, [190, 214, 255], 0.30, 0.6, 0.6);
      });
      V.plan(1400, () => {
        const y = V.ctx;
        y.strokeStyle = "#141518"; y.lineWidth = 7; y.beginPath(); y.arc(1524, 1300, 42, Math.PI * 1.02, Math.PI * 1.98); y.stroke();   // volant
        y.fillStyle = "#141518"; y.fillRect(1420, 1446, 210, 12); y.fillRect(1428, 1458, 10, 82); y.fillRect(1612, 1458, 10, 82);           // châssis
        const g = y.createLinearGradient(0, 1306, 0, 1446); g.addColorStop(0, col("#2A2B30", 0.9)); g.addColorStop(1, col("#121316", 0.9));
        y.fillStyle = g; V.rr(1474, 1306, 100, 142, 28); y.fill();
        y.fillStyle = col("#C8323F", 0.6); y.fillRect(1486, 1326, 6, 104); y.fillRect(1556, 1326, 6, 104);
        y.fillStyle = col("#2A2B30", 0.9); V.rr(1496, 1276, 56, 32, 10); y.fill();
        y.fillStyle = "rgba(190,214,255,0.18)"; V.rr(1480, 1306, 88, 4, 2); y.fill();   // le haut du baquet pris par la lumière des écrans
      });
      // le comptoir d'accueil : façade blanche à bande bleue, plateau, dos d'écran
      V.poly([[1780, 1250, 1220], [1990, 1250, 1220], [1990, 1250, 1300], [1780, 1250, 1300]], col("#ECECEE", k * 1.1));
      V.plan(1220, () => {
        const y = V.ctx;
        y.fillStyle = "#1A1B1F"; y.fillRect(1900, 1186, 70, 56); y.fillRect(1930, 1242, 10, 8);
        y.fillStyle = col("#E6E6E8", k); y.fillRect(1780, 1250, 210, 290);
        y.fillStyle = col("#2E5FB8", k); y.fillRect(1780, 1300, 210, 20);
        y.fillStyle = "rgba(0,0,0,0.12)"; y.fillRect(1780, 1250, 210, 6);
      });
      // vinyle sur le haut de sa vitre
      V.plan(1002, () => {
        const y = V.ctx;
        y.fillStyle = "rgba(40,110,220,0.85)"; y.fillRect(L2.vit[0], 1070, L2.vit[1] - L2.vit[0], 6);
        texte(y, "CODE  ·  CONDUITE  ·  MOTO", 1422, 1058, '16px "Geist"', "rgba(244,244,240,0.80)", 5);
      });
      x.restore();
    },

    // devant la façade : la voiture-école et ce que ses feux posent sur le trottoir
    rue(t, Lm) {
      const flaque = (X, Z, r, c, a, sy = 0.28) => { if (a <= 0.002) return; const [x, y, s] = V.P(X, SOL, Z); V.halo(x, y, r * s, c, a, 0.6, sy); };
      if (Lm.voiture < 0.5) return;
      flaque(VX + 640 * K, 940, 560, TOIT, 0.07 * Lm.toit);
      // les phares éclairent le trottoir devant le nez (vers la gauche), le clignotant pose son orange au sol
      flaque(VX - 260, 948, 420, PHARE, 0.30 * Lm.phares, 0.2); flaque(VX - 520, 948, 600, PHARE, 0.12 * Lm.phares, 0.2);
      flaque(VX + 10, 945, 190, ORANGE, 0.16 * Lm.clig, 0.25); flaque(VX + 1180, 945, 150, ORANGE, 0.12 * Lm.clig, 0.25);
      voiture(t, Lm);
    },
  };
})();
