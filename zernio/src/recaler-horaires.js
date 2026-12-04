import { zernio } from './zernio-client.js';
import { auCreneau } from './horaires.js';

// Recale les posts déjà programmés sur les créneaux de src/horaires.js (les stories 5 minutes après).
// Usage : npm run recaler -- [--apply] [--a-partir-du AAAA-MM-JJ]   (sans --apply : essai à blanc)
const apply = process.argv.includes('--apply');
const i = process.argv.indexOf('--a-partir-du');
const debut = i > 0 ? process.argv[i + 1] : null;
const paris = (d) => new Date(d).toLocaleString('fr-FR', { timeZone: 'Europe/Paris', dateStyle: 'short', timeStyle: 'short' });

const all = [];
for (let page = 1; page <= 3; page++) {
  const { data } = await zernio.posts.listPosts({ query: { limit: 100, page, status: 'scheduled' } });
  all.push(...(data?.posts ?? []));
  if ((data?.posts ?? []).length < 100) break;
}
let n = 0;
for (const post of all.sort((a, b) => a.scheduledFor.localeCompare(b.scheduledFor))) {
  const jour = new Date(post.scheduledFor).toLocaleDateString('sv-SE', { timeZone: 'Europe/Paris' });
  if (debut && jour < debut) continue;
  const story = !post.content;   // les stories n'ont pas de texte
  const cible = new Date(new Date(auCreneau(post.scheduledFor)).getTime() + (story ? 5 * 60 * 1000 : 0));
  if (cible.getTime() === new Date(post.scheduledFor).getTime()) continue;
  if (cible <= new Date()) { console.log(`⏭ ${paris(post.scheduledFor)} : créneau du jour déjà passé, inchangé`); continue; }
  n++;
  const quoi = story ? 'story' : post.platforms.map((x) => x.platform).join('+');
  console.log(`${apply ? '✅' : '🧪'} ${paris(post.scheduledFor)} → ${paris(cible)}  ${quoi}`);
  if (!apply) continue;
  const { error } = await zernio.posts.updatePost({ path: { postId: post._id }, body: { scheduledFor: cible.toISOString(), timezone: 'Europe/Paris' } });
  if (error) console.log(`❌ ${JSON.stringify(error).slice(0, 200)}`);
}
console.log(`${n} posts ${apply ? 'recalés' : 'à recaler (essai à blanc)'}`);
