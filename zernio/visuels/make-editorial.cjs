// Fabrique un carrousel « éditorial » clair (grand titre en italique, phrases courtes) à partir d'un fichier JSON.
// Usage : node visuels/make-editorial.cjs visuels/editorial/<nom>.json
//
// Le JSON : { "kicker": "AVANT DE DÉPOSER", "title": "…", "sub": "…",
//   "steps": [ { "title": "…", "text": ["ligne", "ligne", "", "ligne"], "quote": "…",   // "" = saut de paragraphe
//                "imgs": [ { "src": "brand/photos/projets/x.jpg", "label": "EXISTANT" }, { …, "after": true } ], "cols": 1 } ],
//                « "photo": { "src": "brand/photos/…", "label": "IMAGE DU PROJET", "fit": "contain" } » : couverture photo, sans sous-titre
//                (« fit: contain » pour un plan ou une vue 3D sur fond blanc, montrés en entier)
//                (« "fit": "cover" » sur une image : photo recadrée sur toute la largeur, sans bandes blanches)
//   "end": "…", "meta": ["Île-de-France.", "construisez.fr"], "cta": "Écrivez « DOSSIER » en commentaire" }
//
// Écrit :
//   visuels/<nom>/<nom>-eN.png          1080x1350, pour Instagram et Facebook
//   visuels/<nom>/tiktok/<nom>-eN.jpg   1080x1920, pour TikTok (textes dans la zone visible)
const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const cfgPath = path.resolve(process.argv[2]);
const d = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
const name = path.basename(cfgPath, '.json');
const visuels = __dirname;
// [[mots]] dans un titre : passage en vert.
const nb = (s) => s.replace(/ ([?!:;»])/g, '&nbsp;$1').replace(/« /g, '«&nbsp;').replace(/\[\[(.+?)\]\]/g, '<span class="g">$1</span>');
const total = d.steps.length + 2;
const head = (i) => `<div class="head"><span>${d.label ?? 'ÉDUCATIF'} · ${i}/${total}</span><b><img src="brand/logo-mark.png" alt="">CONSTRUISEZ</b></div>`;
const paras = (lines) => lines.join('\n').split('\n\n').map((p) => `<p>${nb(p).replace(/\n/g, '<br>')}</p>`).join('\n  ');

const html = `<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="brand/construisez.css"><style>
@font-face { font-family: 'Newsreader'; font-style: italic; font-weight: 500; src: url('brand/fonts/newsreader-latin-italic-500.woff2') format('woff2'); }
/* Zone visible TikTok : y entre 220 et 1440, marge droite 160 px. La version Instagram recadre y 160 → 1510. */
.slide.ed { width: 1080px; height: 1920px; padding: 0 160px 180px 110px; background: #f4f2ee; color: #1c1d21; display: flex; flex-direction: column; justify-content: center; }
.ed .head { position: absolute; left: 110px; right: 160px; top: 230px; display: flex; justify-content: space-between; align-items: center; font-family: 'IBM Plex Mono', monospace; font-size: 26px; letter-spacing: .22em; color: #8a8c92; }
.ed .head b { font-family: 'Public Sans', sans-serif; font-weight: 700; color: #1c1d21; letter-spacing: .26em; display: flex; align-items: center; gap: 14px; }
.ed .head img { width: 40px; height: 40px; }
.ed .num { font-family: 'Newsreader', Georgia, serif; font-style: italic; font-size: 56px; color: #3f8f22; margin-bottom: 26px; }
/* Vert du logo Construisez (#61BE39) pour les formes ; une nuance plus foncée (#3F8F22) pour le texte, lisible sur fond clair. */
.ed .g { color: #3f8f22; }
.ed h1 { font-family: 'Newsreader', Georgia, serif; font-style: italic; font-weight: 500; font-size: 118px; line-height: 1.05; letter-spacing: -.015em; color: #1c1d21; }
.ed h1.big { font-size: 126px; }
.ed .rule { width: 96px; height: 5px; background: #61be39; margin: 52px 0 46px; }
.ed .kick + .rule { margin: 0 0 44px; }
.ed p { font-family: 'Public Sans', sans-serif; font-size: 44px; line-height: 1.55; color: #4a4c52; }
.ed p + p { margin-top: 34px; }
.ed .sub { font-family: 'Newsreader', Georgia, serif; font-style: italic; font-size: 50px; line-height: 1.3; color: #6b6d73; margin-top: 54px; }
.ed blockquote { margin-top: 58px; padding-left: 44px; border-left: 5px solid #61be39; font-family: 'Newsreader', Georgia, serif; font-style: italic; font-size: 56px; line-height: 1.3; color: #5d5f65; }
.ed .kick { font-family: 'IBM Plex Mono', monospace; font-size: 28px; letter-spacing: .22em; color: #8a8c92; margin-bottom: 30px; }
.ed .meta { font-family: 'Public Sans', sans-serif; font-size: 40px; line-height: 1.6; color: #6b6d73; margin-top: 50px; }
.ed .body { display: flex; flex-direction: column; }
/* Images (projets) : cadre fin, intitulé en petites capitales. */
.ed .figs { display: grid; gap: 22px; margin-top: 40px; }
.ed .figs figure { margin: 0; display: flex; flex-direction: column; gap: 12px; }
.ed .figs img { width: 100%; max-height: 520px; object-fit: contain; background: #fff; border: 2px solid #1c1d21; }
.ed .figs figcaption { font-family: 'IBM Plex Mono', monospace; font-size: 24px; letter-spacing: .16em; color: #6b6d73; }
.ed .figs figcaption b { color: #3f8f22; font-weight: 500; }
/* Couverture photo (« photo »: { "src", "label" }) : image en haut, accroche dessous, sans sous-titre. */
.slide.ed.ph { padding: 0; justify-content: flex-start; }
.ed.ph .pic { position: absolute; left: 0; right: 0; top: 0; height: 960px; background-size: cover; background-position: center; }
.ed.ph .pic::after { content: ''; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(16,19,15,.62) 0%, rgba(16,19,15,.38) 24%, rgba(16,19,15,0) 42%, rgba(16,19,15,0) 85%, rgba(16,19,15,.25) 100%); }
.ed.ph .head { z-index: 2; color: rgba(255,255,255,.85); }
.ed.ph .head b { color: #fff; }
.ed.ph.ct .pic { top: 300px; height: 660px; }
.ed.ph.ct .pic::after { background: none; }
.slide.ed.ph.ct { background: #fff; }
.ed.ph.ct .head { color: #8a8c92; }
.ed.ph.ct .head b { color: #1c1d21; }
.ed.ph .lab { position: absolute; left: 110px; top: 892px; z-index: 2; font-family: 'IBM Plex Mono', monospace; font-size: 22px; letter-spacing: .16em; color: #fff; background: rgba(16,19,15,.62); padding: 8px 14px; }
.ed.ph .body { position: absolute; left: 110px; right: 160px; top: 1010px; }
.ed.ph .kick + .rule { margin: 0 0 34px; }
.ed.ph h1 { font-size: 92px; }
.ed .cta { margin-top: 56px; align-self: flex-start; font-family: 'Public Sans', sans-serif; font-weight: 700; font-size: 40px; color: #10130f; background: #61be39; padding: 26px 42px; border-radius: 4px; }
</style></head><body>
${d.photo ? `<section class="slide ed ph${d.photo.fit === 'contain' ? ' ct' : ''}" id="e1">
  <div class="pic" style="background-image:url('${d.photo.src}');background-position:${d.photo.pos ?? 'center'}${d.photo.fit === 'contain' ? ';background-size:contain;background-repeat:no-repeat;background-color:#fff' : ''}"></div>
  ${head(1)}
  <div class="lab">${d.photo.label ?? 'IMAGE DU PROJET'}</div>
  <div class="body"><div class="kick">${d.kicker}</div><div class="rule"></div>
  <h1>${nb(d.title)}</h1></div>
</section>` : `<section class="slide ed" id="e1">
  ${head(1)}
  <div class="body"><div class="kick">${d.kicker}</div><div class="rule"></div>
  <h1 class="big">${nb(d.title)}</h1>
  ${d.sub ? `<div class="sub">${nb(d.sub)}</div>` : ''}</div>
</section>`}
${d.steps.map((s, k) => `<section class="slide ed" id="e${k + 2}">
  ${head(k + 2)}
  <div class="body"><div class="num">0${k + 1}</div>
  <h1>${nb(s.title)}</h1>
  <div class="rule"></div>
  ${s.text ? paras(s.text) : ''}
  ${s.imgs ? `<div class="figs" style="grid-template-columns:repeat(${s.cols ?? 1},1fr)">${s.imgs.map((i) => `<figure><img src="${i.src}" alt=""${i.fit === 'cover' ? ' style="height:480px;object-fit:cover"' : ''}><figcaption>${i.after ? '<b>' + i.label + '</b>' : i.label}</figcaption></figure>`).join('')}</div>` : ''}
  ${s.quote ? `<blockquote>${nb(s.quote)}</blockquote>` : ''}</div>
</section>`).join('\n')}
<section class="slide ed" id="e${total}">
  ${head(total)}
  <div class="body"><div class="kick">CONSTRUISEZ</div><div class="rule"></div>
  <h1>${nb(d.end)}</h1>
  <div class="meta">${d.meta.join('<br>')}</div>
  ${d.cta ? `<div class="cta">${nb(d.cta)}</div>` : ''}</div>
</section>
</body></html>`;

(async () => {
  const page = path.join(visuels, `.editorial-${name}.html`);
  fs.writeFileSync(page, html);
  const dir = path.join(visuels, name);
  fs.mkdirSync(path.join(dir, 'tiktok'), { recursive: true });
  const browser = await chromium.launch();
  const p = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(pathToFileURL(page).href);
  await p.evaluate(() => document.fonts.ready);
  // Une image trop chargée est réduite jusqu'à tenir dans la zone visible (1 100 px de haut au plus)
  await p.evaluate(() => document.querySelectorAll('.body').forEach((b) => { let z = 1; while (b.getBoundingClientRect().height > 1100 && z > 0.6) { z -= 0.02; b.style.zoom = z; } }));
  await p.evaluate(() => document.querySelectorAll('.ed.ph h1').forEach((h) => { let f = 92; const top = h.closest('.slide').getBoundingClientRect().top; while (h.getBoundingClientRect().bottom - top > 1430 && f > 64) { f -= 2; h.style.fontSize = f + 'px'; } }));
  // Contrôle : aucun texte hors de la zone visible (TikTok y 220 → 1440, Instagram y 160 → 1510)
  const bad = await p.evaluate(() => [...document.querySelectorAll('.slide')].flatMap((s) => {
    const top = s.getBoundingClientRect().top;
    return [...s.querySelectorAll('h1, p, blockquote, .sub, .meta, .cta, .num, .kick')].map((e) => e.getBoundingClientRect())
      .filter((r) => r.top - top < 300 || r.bottom - top > 1450).map((r) => `${s.id} : y ${Math.round(r.top - top)} → ${Math.round(r.bottom - top)}`);
  }));
  if (bad.length) console.warn('⚠️  texte hors zone :\n' + bad.join('\n'));
  for (let i = 1; i <= total; i++) {
    const full = path.join(dir, `.plein-e${i}.png`);
    await p.locator('#e' + i).screenshot({ path: full });
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', full, '-vf', 'crop=1080:1350:0:160', path.join(dir, `${name}-e${i}.png`)]);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', full, '-q:v', '2', path.join(dir, 'tiktok', `${name}-e${i}.jpg`)]);
    fs.rmSync(full);
  }
  await browser.close();
  if (!process.env.GARDER_HTML) fs.rmSync(page);   // GARDER_HTML=1 : pour node visuels/check-overflow.cjs
  console.log(`${total} images dans visuels/${name}/ et visuels/${name}/tiktok/`);
})();
