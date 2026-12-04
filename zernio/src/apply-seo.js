import { readFile } from 'node:fs/promises';
import { zernio } from './zernio-client.js';

// Référencement des posts déjà programmés : ligne de mots-clés après l'accroche, 5 hashtags ciblés,
// texte alternatif sur chaque image Instagram / Facebook. Données : seo/seo-posts.json
// ({ "AAAA-MM-JJ": [ligne de mots-clés, hashtags, sujet pour le texte alternatif] }).
// Usage : node src/apply-seo.js [--apply]   (sans --apply : essai à blanc)
const apply = process.argv.includes('--apply');
const SEO = JSON.parse(await readFile(new URL('../seo/seo-posts.json', import.meta.url), 'utf8'));

const withSeo = (text, kw, tags) => {
  if (!text) return text;
  let blocks = text.split('\n\n').filter((b) => b !== kw);
  blocks = blocks.map((b) => (/^#/.test(b.trim()) ? tags : b));
  if (!blocks.some((b) => b === tags)) blocks.push(tags);
  blocks.splice(1, 0, kw);                    // juste après l'accroche
  return blocks.join('\n\n');
};

const all = [];
for (let page = 1; page <= 3; page++) {
  const { data } = await zernio.posts.listPosts({ query: { limit: 100, page, status: 'scheduled' } });
  all.push(...(data?.posts ?? []));
  if ((data?.posts ?? []).length < 100) break;
}
let n = 0, shown = 0;
for (const post of all) {
  const day = new Date(post.scheduledFor).toLocaleDateString('sv-SE', { timeZone: 'Europe/Paris' });
  const seo = SEO[day];
  const kinds = post.platforms.map((x) => x.platform);
  if (!seo || !post.content || kinds.includes('googlebusiness')) continue;   // stories sans texte, Google sans hashtags
  const [kw, tags, topic] = seo;
  const content = withSeo(post.content, kw, tags);
  const platforms = post.platforms.map((x) => ({
    platform: x.platform, accountId: x.accountId?._id ?? x.accountId,
    ...(x.customContent ? { customContent: withSeo(x.customContent, kw, tags) } : {}),
    ...(x.platformSpecificData && Object.keys(x.platformSpecificData).length ? { platformSpecificData: x.platformSpecificData } : {}),
  }));
  const images = (post.mediaItems ?? []);
  const mediaItems = kinds.includes('instagram')
    ? images.map((m, i) => ({ type: m.type, url: m.url, altText: `Carrousel Construisez, ${topic} (image ${i + 1} sur ${images.length}) : ${kw}` }))
    : undefined;
  n++;
  if (!apply) {
    if (shown++ < 2) console.log(`— ${day} ${kinds.join('+')}\n${content.slice(0, 420)}\n…\n${mediaItems ? 'alt : ' + mediaItems[0].altText : ''}\n`);
    continue;
  }
  const { error } = await zernio.posts.updatePost({ path: { postId: post._id }, body: { content, platforms, ...(mediaItems ? { mediaItems } : {}) } });
  if (error) console.log(`❌ ${day} ${kinds.join('+')} ${JSON.stringify(error).slice(0, 200)}`);
}
console.log(`${n} posts ${apply ? 'mis à jour' : 'à mettre à jour (essai à blanc)'}`);
