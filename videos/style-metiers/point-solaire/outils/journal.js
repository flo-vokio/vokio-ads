// Journal du minutage pour le son et les contrôles : node outils/journal.js films/<métier> > films/<métier>/son/journal.json
// Charge ancres.js puis minutage.js comme le fait index.html, et imprime instants, impacts et anticipations.
const fs = require("fs"), path = require("path"), vm = require("vm");
const ici = process.argv[2] ? path.resolve(process.argv[2]) : path.resolve(__dirname, "..");
const ctx = { window: {} }; ctx.globalThis = ctx.window; vm.createContext(ctx);
const html = fs.readFileSync(path.join(ici, "index.html"), "utf8");
const m = html.match(/<script>window\.METIER = (.*?);<\/script>/s);
if (m) vm.runInContext("window.METIER = " + m[1] + ";", ctx);
for (const f of ["ancres.js", "minutage.js"]) vm.runInContext(fs.readFileSync(path.join(ici, f), "utf8"), ctx);
const M = ctx.window.M;
const r = x => Math.round(x * 1000) / 1000;
console.log(JSON.stringify({
  T: M.T, EV: M.EV, LU: M.LU, metier: M.metier.code,
  fiche: { sons: M.metier.sons, cloche: M.metier.cloche, avis: M.metier.avis, avis_fin: M.metier.avis_fin, prenom: M.metier.prenom },
  impacts: M.IMP.map(i => ({ t: r(i.t), f: r(i.f), n: i.n, nom: i.nom, v: Math.round(i.v) })),
  anticipations: M.ANT.map(a => ({ t: r(a.t), f: r(a.f) })),
  segments: M.S.map(s => ({ k: s.k, t0: r(s.t0), t1: r(s.t1), nom: s.nom })),
  tics: (() => { const out = []; let prev = Math.floor(M.angleMin(M.T.deux.tour0) / 30);
    for (let t = M.T.deux.tour0; t <= M.T.deux.tour1 + 0.01; t += 0.001) { const k = Math.floor(M.angleMin(t) / 30 + 1e-9); if (k > prev) { out.push(r(t)); prev = k; } } return out; })(),
}, null, 1));
