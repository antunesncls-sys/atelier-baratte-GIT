import { zernio } from './zernio-client.js';

// Supprime tout ce qui est programmé sur certains jours (post, TikTok, Google, story), avant de les reprogrammer.
// Usage : node src/supprimer-jours.js [--apply] AAAA-MM-JJ [...]   (sans --apply : essai à blanc)
const apply = process.argv.includes('--apply');
const jours = new Set(process.argv.slice(2).filter((a) => !a.startsWith('--')));
const all = [];
for (let page = 1; page <= 5; page++) {
  const { data } = await zernio.posts.listPosts({ query: { limit: 100, page, status: 'scheduled' } });
  all.push(...(data?.posts ?? []));
  if ((data?.posts ?? []).length < 100) break;
}
let n = 0;
const parJour = {};
for (const post of all) {
  const jour = new Date(post.scheduledFor).toLocaleDateString('sv-SE', { timeZone: 'Europe/Paris' });
  if (!jours.has(jour)) continue;
  n++;
  const quoi = !post.content ? 'story' : post.platforms.map((x) => x.platform).join('+');
  (parJour[jour] ??= []).push(quoi);
  if (!apply) continue;
  const { error } = await zernio.posts.deletePost({ path: { postId: post._id } });
  if (error) console.log(`❌ ${jour} ${quoi} : ${JSON.stringify(error).slice(0, 200)}`);
}
for (const j of [...jours].sort()) console.log(`${j} : ${(parJour[j] ?? []).join(', ') || 'rien'}`);
console.log(`${n} éléments ${apply ? 'supprimés' : 'à supprimer (essai à blanc)'}`);
