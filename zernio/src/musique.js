import { readFileSync, writeFileSync } from 'node:fs';

// Musiques TikTok : une musique différente par post, jamais deux fois la même.
// musiques/tiktok.json liste les titres choisis dans la bibliothèque commerciale TikTok (id = clip.id,
// voir accounts.listTikTokCommercialMusic) ; « post » note la date du post qui a pris le titre.
const FILE = new URL('../musiques/tiktok.json', import.meta.url);

export function nextMusic(date) {
  const lib = JSON.parse(readFileSync(FILE, 'utf8'));
  const taken = lib.titres.find((t) => t.post === date);
  if (taken) return taken.id;
  const free = lib.titres.find((t) => !t.post);
  if (!free) throw new Error('musiques/tiktok.json : plus de musique libre, ajoutez des titres (accounts.listTikTokCommercialMusic).');
  free.post = date;
  writeFileSync(FILE, JSON.stringify(lib, null, 1) + '\n');
  return free.id;
}
