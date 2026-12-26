// Contrôle des visuels : chaque élément d'une slide reste dans son cadre, ne chevauche pas le suivant,
// aucun texte ne déborde de sa boîte (éléments imbriqués compris), et dans les listes la 1re colonne
// (chiffre, distance…) n'empiète pas sur le texte.
// Usage : node visuels/check-overflow.cjs visuels/<fichier>.html   (code de sortie 1 en cas de problème)
const path = require('node:path');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.resolve(process.argv[2]));
  await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => [...document.querySelectorAll('section.slide')].flatMap((s) => {
    const sr = s.getBoundingClientRect(); const out = [];
    const kids = [...s.children].filter((k) => k.getBoundingClientRect().height > 0);
    kids.forEach((k, i) => {
      const r = k.getBoundingClientRect();
      if (r.left < sr.left - 1 || r.right > sr.right + 1 || r.top < sr.top - 1 || r.bottom > sr.bottom + 1) out.push(`${s.id} : ${k.className} sort du cadre`);
      const n = kids[i + 1]; if (n && n.getBoundingClientRect().top < r.bottom - 1) out.push(`${s.id} : ${k.className} chevauche ${n.className}`);
    });
    s.querySelectorAll('*').forEach((e) => { if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline') out.push(`${s.id} : ${e.className || e.tagName} déborde en largeur`); });
    s.querySelectorAll('.pt').forEach((pt) => { const [a, c] = pt.children; if (a && c && a.getBoundingClientRect().right > c.getBoundingClientRect().left + 1) out.push(`${s.id} : « ${a.textContent} » empiète sur le texte`); });
    return out;
  }));
  console.log(bad.length ? [...new Set(bad)].join('\n') : 'aucun débordement');
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
