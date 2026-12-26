import { readFile, writeFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import path from 'node:path';

// Prépare et programme un calendrier dont les visuels sont prêts en local :
// envoi des images sur Zernio, remplacement des noms de fichiers par leurs URL, versions story, Google
// et TikTok, essai à blanc, puis programmation (Instagram, Facebook, TikTok, stories).
//
// Usage : node src/prepare-and-schedule.js posts/<fichier>.json visuels/<dossier> [--dry-run]
// Dans le JSON, "media" peut contenir de simples noms de fichiers du dossier visuels (ex. "39-surfacesa.png").

const [file, dir] = process.argv.slice(2).filter((a) => !a.startsWith('--'));
const dryRun = process.argv.includes('--dry-run');
if (!file || !dir) {
  console.error('Usage : node src/prepare-and-schedule.js posts/<fichier>.json visuels/<dossier> [--dry-run]');
  process.exit(1);
}
const run = (args) => execFileSync('npm', ['run', '-s', ...args], { stdio: 'inherit' });

run(['upload', '--', dir]);
const urls = JSON.parse(await readFile(path.join(dir, 'urls.json'), 'utf8'));
const posts = JSON.parse(await readFile(file, 'utf8'));
for (const post of posts) {
  post.media = post.media.map((m) => {
    if (/^https?:/.test(m)) return m;
    if (!urls[m]) throw new Error(`${post.date} : ${m} absent de ${dir}/urls.json`);
    return urls[m];
  });
}
// Version TikTok déjà rendue en vertical (ex. carrousels éditoriaux) : noms de fichiers du sous-dossier tiktok/.
if (posts.some((p) => p.tiktok?.media?.some((m) => !/^https?:/.test(m)))) {
  const ttDir = path.join(dir, 'tiktok');
  run(['upload', '--', ttDir]);
  const ttUrls = JSON.parse(await readFile(path.join(ttDir, 'urls.json'), 'utf8'));
  for (const post of posts) {
    if (!post.tiktok?.media) continue;
    post.tiktok.media = post.tiktok.media.map((m) => {
      if (/^https?:/.test(m)) return m;
      if (!ttUrls[m]) throw new Error(`${post.date} : ${m} absent de ${ttDir}/urls.json`);
      return ttUrls[m];
    });
  }
}
await writeFile(file, JSON.stringify(posts, null, 2) + '\n');
run(['stories', '--', file]);
run(['google', '--', file]);
run(['tiktok', '--', file]);
run(['schedule', '--', file, '--dry-run']);
if (!dryRun) run(['schedule', '--', file]);
