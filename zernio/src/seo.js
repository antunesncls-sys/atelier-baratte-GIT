import { readFile } from 'node:fs/promises';

// Référencement : ligne de mots-clés après l'accroche, 5 hashtags ciblés, texte alternatif des images.
// Données par jour (heure de Paris) dans seo/seo-posts.json : [ligne de mots-clés, hashtags, sujet].
export const SEO = JSON.parse(await readFile(new URL('../seo/seo-posts.json', import.meta.url), 'utf8').catch(() => '{}'));
export const seoDay = (date) => new Date(date).toLocaleDateString('sv-SE', { timeZone: 'Europe/Paris' });

export function withSeo(text, kw, tags) {
  if (!text) return text;
  let blocks = text.split('\n\n').filter((b) => b !== kw);
  blocks = blocks.map((b) => (/^#/.test(b.trim()) ? tags : b));
  if (!blocks.includes(tags)) blocks.push(tags);
  blocks.splice(1, 0, kw);
  return blocks.join('\n\n');
}

export const altText = (topic, kw, i, n) => `Carrousel Construisez, ${topic} (image ${i + 1} sur ${n}) : ${kw}`;
