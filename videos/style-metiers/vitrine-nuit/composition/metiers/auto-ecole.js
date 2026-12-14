/* Auto-école Belvédère, métier en module pour « Vitrine de nuit » (BRIEF-METIERS-2 § B et C, 14/12/2026).
   Copié par outils/fabriquer.py dans films/auto-ecole/metier.js. Repères et outils : voir _modele.js.

   Ce qu'on voit :
   - la façade : enseigne bleu nuit, vitrine claire au-dessus d'une bande sablée (on voit la salle de code), l'affiche
     du forfait collée contre la vitre (« PERMIS B 1 290 € », « Code seul 199 € »), vinyle « CODE · CONDUITE · PERMIS B · AAC »,
     agrément préfectoral en vinyle sur la porte sous les horaires, feuille des tarifs (affichage obligatoire) ;
   - devant la porte, la VOITURE-ÉCOLE garée de face (face avant dans le plan Z 955, x 649-1055 rétroviseurs compris) :
     carrosserie blanche, pare-brise, optiques, calandre, plaque fictive, rétroviseurs, panneau de toit « AUTO-ÉCOLE »
     lumineux (vraie source : lumière sur le toit, le capot, la porte vitrée et le trottoir) ;
   - l'événement vu de la rue (retour.evt) : les deux phares s'allument face à nous (lumière sur le trottoir) et le
     clignotant gauche de la voiture (à droite pour nous) bat à 1,6 Hz (angle de l'optique, répétiteur du rétroviseur,
     reflet orange au sol) ; tout s'éteint quand la caméra est dedans (invisible) ;
   - l'intérieur : salle de code, grand écran mural (une question du code, puis « 38/40 »), affiche des panneaux,
     horloge, deux rangées de chaises à tablette, vues de dos ;
   - la vie (interieur.vie) : l'écran du code passe en veille (l'image et sa lumière bleue disparaissent, le voyant
     rouge de veille s'allume) ;
   - le voisin (Auto-école Horizon) : fond gris froid, vinyle « CODE · CONDUITE · MOTO » et liseré bleu sur sa vitre.
   Aucun personnage ; chaque lumière a sa source dessinée ; tout est fonction pure du temps.
*/
(function () {
  const V = new Proxy({}, { get: (_, k) => window.VN[k] });   // window.VN n'existe qu'une fois la composition lancée
  window.VN_METIERS = window.VN_METIERS || {};

  const ECRAN = [186, 210, 255], PHARE = [255, 244, 228], ORANGE = [255, 148, 36], ROUGE = [255, 46, 36],
        TOIT = [196, 216, 255], RUE = [233, 220, 196];
  const VX = 852, VZ = 955, SOL = 1560;                       // la voiture : axe en x 852, face avant dans le plan Z 955 (lampadaire : x 1130, Z 930)
  const col = (hx, k) => V.css(V.eclaire(hx, k));

  // ---------- la voiture-école, garée de face devant la porte (repère local : u depuis l'axe de la voiture, y négatif = hauteur) ----------
  // vue de face : 370 de carrosserie + rétroviseurs (x 649-1055), entière dans le cadre quand la caméra est sur la boutique,
  // loin de l'axe x 540 où la caméra entre et ressort, et loin de la vitrine du voisin (x ≥ 1214)
  const B = 185;                                             // demi-largeur de la carrosserie
  function voiture(t, Lm) {
    const toit = Lm.toit, ph = Lm.phares, cg = Lm.clig;
    V.plan(VZ, () => {
      const x = V.ctx;
      x.save(); x.translate(VX, SOL);
      // ombre au sol et pneus (on voit leur bande de roulement sous la caisse)
      x.fillStyle = "rgba(3,3,6,0.85)"; x.beginPath(); x.ellipse(0, 2, B + 26, 10, 0, 0, Math.PI * 2); x.fill();
      x.fillStyle = "#050507"; x.fillRect(-B + 30, -40, 2 * B - 60, 40);
      [-1, 1].forEach(sg => { const u = sg * (B - 26);
        x.fillStyle = "#0E0E10"; V.rr(u - 21, -92, 42, 92, 10); x.fill();
        x.fillStyle = "rgba(233,220,196,0.07)"; for (let i = 0; i < 5; i++) x.fillRect(u - 17, -80 + i * 16, 34, 2); });
      // la carrosserie de face : boucliers et ailes (surfaces verticales, plus sombres sur les flancs qui tournent)
      const corps = () => { x.beginPath(); x.moveTo(-B + 4, -40); x.lineTo(-B - 2, -120); x.bezierCurveTo(-B - 4, -150, -B, -168, -B + 8, -178);
        x.lineTo(B - 8, -178); x.bezierCurveTo(B, -168, B + 4, -150, B + 2, -120); x.lineTo(B - 4, -40);
        x.bezierCurveTo(B - 40, -34, -B + 40, -34, -B + 4, -40); x.closePath(); };
      corps();
      const gh = x.createLinearGradient(-B, 0, B, 0);
      gh.addColorStop(0, col("#D4D7DA", 0.20)); gh.addColorStop(0.18, col("#E2E4E6", 0.36)); gh.addColorStop(0.82, col("#E2E4E6", 0.40)); gh.addColorStop(1, col("#D4D7DA", 0.26));
      x.fillStyle = gh; x.fill();
      x.save(); corps(); x.clip();
      const gv = x.createLinearGradient(0, -178, 0, -40); gv.addColorStop(0, "rgba(0,0,0,0)"); gv.addColorStop(1, "rgba(0,0,0,0.35)");
      x.fillStyle = gv; x.fillRect(-B - 10, -180, 2 * B + 20, 140);
      x.fillStyle = col("#2A2C30", 0.55); x.fillRect(-B - 10, -58, 2 * B + 20, 18);           // jupe en plastique noir
      x.restore();
      // capot (surface presque horizontale : il prend la lumière du lampadaire, et du panneau de toit)
      const capot = () => { x.beginPath(); x.moveTo(-B + 8, -178); x.lineTo(-162, -218); x.lineTo(162, -218); x.lineTo(B - 8, -178); x.closePath(); };
      capot(); const gc = x.createLinearGradient(0, -218, 0, -178); gc.addColorStop(0, col("#E6E8EA", 0.62)); gc.addColorStop(1, col("#E2E4E6", 0.48));
      x.fillStyle = gc; x.fill();
      x.save(); capot(); x.clip(); V.halo(0, -220, 200, TOIT, 0.16 * toit, 0.6, 0.4); x.restore();
      x.strokeStyle = "rgba(0,0,0,0.14)"; x.lineWidth = 2; x.beginPath(); x.moveTo(-64, -180); x.lineTo(-52, -216); x.moveTo(64, -180); x.lineTo(52, -216); x.stroke();
      // montants, pare-brise, pavillon
      x.fillStyle = col("#D8DBDE", 0.34); x.beginPath(); x.moveTo(-162, -218); x.lineTo(-118, -306); x.lineTo(118, -306); x.lineTo(162, -218); x.closePath(); x.fill();
      x.beginPath(); x.moveTo(-150, -222); x.lineTo(-112, -299); x.lineTo(112, -299); x.lineTo(150, -222); x.closePath();
      const gw = x.createLinearGradient(0, -299, 0, -222); gw.addColorStop(0, "#2A3038"); gw.addColorStop(0.5, "#151920"); gw.addColorStop(1, "#0C0E12");
      x.fillStyle = gw; x.fill();
      x.save(); x.clip();
      x.fillStyle = "rgba(233,220,196,0.10)"; x.beginPath(); x.moveTo(40, -300); x.lineTo(90, -300); x.lineTo(40, -222); x.lineTo(-10, -222); x.closePath(); x.fill();   // le lampadaire dans le pare-brise
      x.fillStyle = "rgba(233,220,196,0.05)"; x.beginPath(); x.moveTo(-90, -300); x.lineTo(-60, -300); x.lineTo(-110, -222); x.lineTo(-140, -222); x.closePath(); x.fill();
      if (toit > 0.01) { x.fillStyle = `rgba(196,216,255,${0.12 * toit})`; x.fillRect(-112, -300, 224, 7); }
      x.fillStyle = "#08090B"; V.rr(-16, -296, 32, 11, 3); x.fill();                          // rétroviseur intérieur
      x.restore();
      x.fillStyle = col("#E6E8EA", 0.58); x.beginPath(); x.moveTo(-118, -306); x.lineTo(-110, -322); x.lineTo(110, -322); x.lineTo(118, -306); x.closePath(); x.fill();
      // rétroviseurs : coque blanche, bras noir, répétiteur orange sur la tranche extérieure
      [-1, 1].forEach(sg => { const u0 = sg > 0 ? 166 : -196;
        x.fillStyle = "#0B0C0E"; x.fillRect(sg > 0 ? 150 : -166, -240, 16, 8);
        x.fillStyle = col("#E2E4E6", 0.42); V.rr(u0, -256, 30, 24, 8); x.fill();
        x.fillStyle = "rgba(0,0,0,0.25)"; V.rr(u0, -240, 30, 8, 4); x.fill();
        const on = sg > 0 ? cg : 0;                                                            // clignotant gauche de la voiture = à droite pour nous
        x.fillStyle = on > 0.02 ? `rgba(255,170,60,${0.55 + 0.45 * on})` : col("#7A4A1A", 0.5); x.fillRect(sg > 0 ? u0 + 22 : u0 + 2, -252, 6, 14); });
      // calandre haute, optiques (projecteur, feu de jour, clignotant à l'angle)
      x.fillStyle = "#121316"; V.rr(-70, -172, 140, 14, 6); x.fill();
      [-1, 1].forEach(sg => {
        x.beginPath(); x.moveTo(sg * (B - 6), -174); x.lineTo(sg * 84, -170); x.lineTo(sg * 90, -152); x.lineTo(sg * (B - 2), -146); x.closePath();
        x.fillStyle = col("#9AA2AC", 0.30); x.fill(); x.strokeStyle = "#0C0D10"; x.lineWidth = 2; x.stroke();
        x.fillStyle = ph > 0.02 ? `rgba(255,250,238,${0.6 + 0.4 * ph})` : col("#C8CED6", 0.35); x.beginPath(); x.arc(sg * 124, -160, 10, 0, Math.PI * 2); x.fill();
        x.fillStyle = ph > 0.02 ? `rgba(255,250,240,${0.5 + 0.5 * ph})` : col("#B8BEC6", 0.3); x.fillRect(sg > 0 ? 90 : -104, -156, 14, 3);
        const on = sg > 0 ? cg : 0;
        x.fillStyle = on > 0.02 ? `rgba(255,165,50,${0.6 + 0.4 * on})` : col("#B07A30", 0.35);
        x.beginPath(); x.moveTo(sg * (B - 6), -174); x.lineTo(sg * (B - 26), -173); x.lineTo(sg * (B - 24), -148); x.lineTo(sg * (B - 2), -146); x.closePath(); x.fill(); });
      // prise d'air basse à lamelles, antibrouillards, plaque (numéro fictif)
      x.fillStyle = "#101114"; x.beginPath(); x.moveTo(-122, -116); x.lineTo(122, -116); x.lineTo(106, -58); x.lineTo(-106, -58); x.closePath(); x.fill();
      x.fillStyle = "rgba(255,255,255,0.05)"; for (let i = 0; i < 5; i++) x.fillRect(-112 + i * 2, -108 + i * 11, 224 - i * 4, 2);
      [-1, 1].forEach(sg => { x.fillStyle = "#1A1B1F"; x.beginPath(); x.arc(sg * 152, -74, 10, 0, Math.PI * 2); x.fill(); x.fillStyle = col("#B8BEC6", 0.3); x.beginPath(); x.arc(sg * 152, -74, 5, 0, Math.PI * 2); x.fill(); });
      x.fillStyle = col("#F2F2EE", 0.42); x.fillRect(-62, -106, 124, 26);
      x.fillStyle = col("#1E3A9A", 0.42); x.fillRect(-62, -106, 11, 26); x.fillRect(51, -106, 11, 26);
      texte(x, "AE-427-BV", 0, -87, '700 15px "Inter"', col("#18181C", 0.6));
      // le panneau de toit « AUTO-ÉCOLE » : face avant du boîtier, plastique bleu éclairé de l'intérieur, sur deux patins
      x.fillStyle = "#0C0D10"; x.fillRect(-70, -328, 18, 6); x.fillRect(52, -328, 18, 6);
      x.beginPath(); x.moveTo(-106, -326); x.lineTo(106, -326); x.lineTo(95, -380); x.lineTo(-95, -380); x.closePath();
      const gp = x.createLinearGradient(0, -380, 0, -326);
      gp.addColorStop(0, col("#3A6CD8", 0.30 + 0.70 * toit)); gp.addColorStop(1, col("#1E4AA8", 0.25 + 0.60 * toit));
      x.fillStyle = gp; x.fill(); x.strokeStyle = "#0E1220"; x.lineWidth = 2; x.stroke();
      x.fillStyle = col("#E8EEF8", 0.25 + 0.75 * toit); x.fillRect(-106, -330, 212, 4);
      x.fillStyle = `rgba(255,255,255,${0.12 + 0.12 * toit})`; x.fillRect(-92, -378, 184, 2);
      texte(x, "AUTO-ÉCOLE", 0, -343, '700 27px "Inter"', toit > 0.02 ? `rgba(255,255,255,${0.35 + 0.65 * toit})` : col("#DDE4F0", 0.3), 1);
      // les lumières (additives), une source dessinée chacune
      V.halo(0, -354, 130, TOIT, 0.30 * toit, 0.5, 0.45);
      V.halo(0, -336, 330, TOIT, 0.12 * toit, 0.7, 0.5);
      if (ph > 0.01) [-1, 1].forEach(sg => { V.halo(sg * 124, -160, 46, PHARE, 0.95 * ph, 0.4); V.halo(sg * 124, -158, 190, PHARE, 0.30 * ph, 0.6, 0.6); });
      if (cg > 0.01) { V.halo(B - 14, -160, 42, ORANGE, 0.95 * cg, 0.4); V.halo(B - 14, -158, 140, ORANGE, 0.30 * cg, 0.6, 0.7); V.halo(192, -246, 26, ORANGE, 0.75 * cg, 0.4, 0.8); }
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
    voisinFond: "#3C4048",                                   // le voisin : agence claire et froide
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
      return { toit, ecran, phares, clig };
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
      V.halo(VX, 1170, 280, TOIT, 0.08 * Lm.toit, 0.7, 0.7);
    },

    // le voisin : vinyle sur le haut de sa vitre (dessiné avant la façade : les cadres et le sablé passent devant).
    // NB : pas de crochet voisin(t) : la composition l'appelle avec un t hors de portée (ReferenceError)
    voisinAvant(t) {
      const x = V.ctx, L2 = V.L2;
      x.save(); x.beginPath();
      [[L2.vit[0], L2.vit[1]], [L2.porte[0], L2.porte[1]]].forEach(([a, b]) => { const [x0, y0] = V.P(a, L2.haut, 1000), [x1, y1] = V.P(b, L2.bas, 1000); x.rect(x0, y0, x1 - x0, y1 - y0); });
      x.clip();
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
      flaque(VX, 945, 420, TOIT, 0.07 * Lm.toit);
      // les phares éclairent le trottoir devant la voiture, vers la rue (vers nous)
      flaque(VX, 880, 300, PHARE, 0.30 * Lm.phares, 0.3); flaque(VX, 780, 460, PHARE, 0.12 * Lm.phares, 0.3);
      flaque(VX + 170, 900, 150, ORANGE, 0.16 * Lm.clig, 0.3);
      voiture(t, Lm);
    },
  };
})();
