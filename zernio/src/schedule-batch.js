import { readFile } from 'node:fs/promises';
import { zernio, findProfile, DEFAULT_PROFILE } from './zernio-client.js';
import { limitHashtags } from './hashtags.js';
import { SEO, seoDay, withSeo, altText } from './seo.js';
import { auCreneau } from './horaires.js';

// Programme tous les posts d'un fichier de calendrier (ex. posts/novembre-2026.json) sur le profil par défaut.
//
// Usage :
//   npm run schedule -- posts/<fichier>.json [--profile "<nom>"] [--dry-run] [--stories-only]
//
// Chaque post est un objet { date, content, media: [urls publiques], story?: url, platforms?: [...] }.
// Sans "platforms", un post part sur Instagram et Facebook uniquement (jamais TikTok par défaut).
// Instagram exige une image ou une vidéo : un post sans media part uniquement sur les autres plateformes.
// Si le post a une story (voir `npm run stories`), elle est publiée 5 minutes après le post,
// sur Instagram et Facebook. --stories-only programme uniquement les stories (posts déjà programmés).
// Si un compte Google Business Profile est connecté et que le post a une version "google"
// (voir `npm run google`), elle est publiée à la même heure avec un bouton vers construisez.fr.
// --google-only programme uniquement les versions Google.
// Si le post a une version "tiktok" (voir `npm run tiktok`), le carrousel part aussi sur TikTok à la même heure,
// en images verticales avec une musique. --tiktok-only programme uniquement ces versions (posts déjà programmés).
// Les posts dont la date est déjà passée sont ignorés.

const STORY_DELAY_MS = 5 * 60 * 1000;

// Lieu Instagram par ville (champ "city" du post) : identifiant de la page Facebook du lieu.
// N'ajouter que des identifiants vérifiés : un identifiant invalide fait échouer la publication.
// Les stories n'acceptent pas de lieu.
const LOCATIONS = JSON.parse(await readFile(new URL('../posts/lieux.json', import.meta.url), 'utf8').catch(() => '{}'));
// Lieu TikTok par ville (posts/lieux-tiktok.json, { ville: { id, name } }, voir accounts.searchTikTokLocations).
// Ville inconnue : Saint-Maur-des-Fossés.
const TIKTOK_LOCATIONS = JSON.parse(await readFile(new URL('../posts/lieux-tiktok.json', import.meta.url), 'utf8').catch(() => '{}'));
const tiktokLocation = (city) => TIKTOK_LOCATIONS[(city ?? '').replace(/\s*\(\d+\)$/, '')] ?? TIKTOK_LOCATIONS['Saint-Maur-des-Fossés'];

const args = process.argv.slice(2);
const file = args.find((a) => !a.startsWith('--') && args[args.indexOf(a) - 1] !== '--profile');
const profileArg = args.includes('--profile') ? args[args.indexOf('--profile') + 1] : DEFAULT_PROFILE;
const dryRun = args.includes('--dry-run');
const storiesOnly = args.includes('--stories-only');
const googleOnly = args.includes('--google-only');
const tiktokOnly = args.includes('--tiktok-only');
const GOOGLE_URL = 'https://www.construisez.fr/?utm_source=google&utm_medium=gbp&utm_campaign=posts';

if (!file) {
  console.error('Usage : npm run schedule -- posts/<fichier>.json [--profile "<nom>"] [--dry-run] [--stories-only]');
  process.exit(1);
}

const posts = JSON.parse(await readFile(file, 'utf8'));
let profile;
try {
  profile = await findProfile(profileArg);
} catch (err) {
  console.error(err.message);
  process.exit(1);
}
const active = profile.accounts.filter((acc) => acc.isActive !== false);
const google = active.find((acc) => acc.platform === 'googlebusiness');
const accounts = active.filter((acc) => acc.platform !== 'googlebusiness');
const tiktok = accounts.find((acc) => acc.platform === 'tiktok');
const mediaType = (url) =>
  /\.(mp4|mov|webm|m4v)(\?|$)/i.test(url) ? 'video' : /\.gif(\?|$)/i.test(url) ? 'gif' : 'image';

// Facebook rend les liens cliquables dans le texte : on y ajoute un lien suivi vers le site.
const withLink = (post) => {
  const url = `https://www.construisez.fr/?utm_source=facebook&utm_medium=social&utm_campaign=${post.date.slice(0, 10)}`;
  const line = `🔗 Devis gratuit sous 24 h : ${url}`;
  const i = post.content.lastIndexOf('\n\n#');
  return i < 0 ? `${post.content}\n\n${line}` : `${post.content.slice(0, i)}\n\n${line}${post.content.slice(i)}`;
};
const platformData = (platform, post) => {
  const data = {};
  if (platform === 'instagram' && LOCATIONS[post.city]) data.locationId = LOCATIONS[post.city];
  if (platform === 'facebook' && post.format === 'reel') data.contentType = 'reel';
  // Reel Instagram : musique du catalogue Instagram (post.igAudio = audioId, voir musiques/instagram.json).
  // Le son de la vidéo (muet) est coupé ; avec une voix (post.voice), la musique passe en fond. Demande un compte Instagram connecté via Facebook Login.
  if (platform === 'instagram' && post.format === 'reel' && post.igAudio) data.audioConfiguration = post.voice ? { audioId: post.igAudio, audioVolume: 12, videoVolume: 100 } : { audioId: post.igAudio, audioVolume: 100, videoVolume: 0 };
  // TikTok (compte Business) : les brouillons n'arrivent pas dans l'application, on publie donc directement,
  // avec un titre de la bibliothèque commerciale TikTok (post.music = clip.id, voir accounts.listTikTokCommercialMusic).
  if (platform === 'tiktok') {
    Object.assign(data, { draft: false, privacyLevel: 'PUBLIC_TO_EVERYONE', allowComment: true, allowDuet: true, allowStitch: true, commercialContentType: 'brand_organic' });
    // Vidéo avec voix (post.voice) : la musique passe en fond, la voix de la vidéo reste à plein volume.
    if (post.music) data.musicSoundInfo = { musicSoundId: post.music, ...(post.voice ? { musicSoundVolume: 12 } : {}) };
    if (post.music && post.voice) data.videoOriginalSoundVolume = 100;
    // Lieu : uniquement sur les vidéos. TikTok refuse le lieu sur les carrousels photo des comptes Business
    // (la publication échoue), donc jamais de lieu sur un post d'images.
    const place = post.format === 'reel' ? tiktokLocation(post.city) : null;
    if (place) Object.assign(data, { locationId: place.id, locationName: place.name });
  }
  return Object.keys(data).length ? { platformSpecificData: data } : {};
};

const isOnline = async (url) => (await fetch(url, { method: 'HEAD' }).catch(() => null))?.ok;

console.log(`Profil "${profile.name}" — ${posts.length} posts${dryRun ? ' (--dry-run : rien ne sera envoyé)' : ''}${storiesOnly ? ' (stories uniquement)' : ''}${googleOnly ? ' (Google uniquement)' : ''}\n`);

let scheduled = 0;
let stories = 0;
let googlePosts = 0;
let tiktokPosts = 0;
for (const post of posts) {
  // Heure : le créneau du jour (src/horaires.js), sauf si le post impose la sienne avec "heureFixe": true
  if (!post.heureFixe) post.date = auCreneau(post.date);
  // 5 hashtags au plus par légende (limite d'Instagram, voir src/hashtags.js)
  post.content = limitHashtags(post.content);
  if (post.tiktok?.content) post.tiktok.content = limitHashtags(post.tiktok.content);
  // Référencement (seo/seo-posts.json) : mots-clés après l'accroche, hashtags ciblés, texte alternatif
  // "noSeo": true (ex. Reels qui partagent le jour d'un carrousel) : légende et hashtags gardés tels quels.
  const seo = post.noSeo ? null : SEO[seoDay(post.date)];
  if (seo) {
    const [kw, tags] = seo;
    post.content = withSeo(post.content, kw, tags);
    if (post.tiktok?.content) post.tiktok.content = withSeo(post.tiktok.content, kw, tags);
    if (post.google?.content && !post.google.content.startsWith(kw)) post.google.content = kw + '\n\n' + post.google.content;
  }
  const label = `${post.date} — ${post.theme ?? post.content.split('\n')[0].slice(0, 60)}`;

  if (!storiesOnly && !googleOnly && !tiktokOnly) {
    if (new Date(post.date) <= new Date()) {
      console.log(`⏭️  ${label} : date passée, ignoré`);
      continue;
    }
    const media = post.media ?? [];
    const broken = [];
    for (const url of media) if (!(await isOnline(url))) broken.push(url);
    if (broken.length) {
      console.log(`❌ ${label} : image introuvable, ignoré (${broken.join(', ')})`);
      continue;
    }
    const wanted = post.platforms ?? ['instagram', 'facebook'];
    const targets = accounts.filter((acc) => wanted.includes(acc.platform) && (media.length || acc.platform !== 'instagram'));
    if (!targets.length) {
      console.log(`⚠️  ${label} : aucun compte possible sans visuel, ignoré`);
      continue;
    }
    const body = {
      content: post.content,
      profileId: profile._id,
      platforms: targets.map((acc) => ({
        platform: acc.platform,
        accountId: acc._id,
        ...(acc.platform === 'facebook' ? { customContent: withLink(post) } : {}),
        ...platformData(acc.platform, post),
      })),
      scheduledFor: post.date,
      timezone: 'Europe/Paris',
    };
    if (media.length) body.mediaItems = media.map((url, i) => ({ type: mediaType(url), url, ...(seo && mediaType(url) === 'image' ? { altText: altText(seo[2], seo[0], i, media.length) } : {}) }));

    const where = targets.map((acc) => acc.platform).join(' + ');
    const note = media.length ? '' : ' (pas de visuel → sans Instagram)';
    if (dryRun) {
      console.log(`🧪 ${label} → ${where}${note}`);
    } else {
      const { data, error } = await zernio.posts.createPost({ body });
      if (error) {
        console.error(`❌ ${label} : ${JSON.stringify(error)}`);
        continue;
      }
      scheduled++;
      console.log(`✅ ${label} → ${where}${note} (id: ${data?.post?._id ?? data?._id})`);
    }
  }

  if (post.tiktok?.media?.length && tiktok && !storiesOnly && !googleOnly && new Date(post.date) > new Date()) {
    const broken = [];
    for (const url of post.tiktok.media) if (!(await isOnline(url))) broken.push(url);
    if (broken.length) {
      console.log(`❌ TikTok ${label} : image introuvable (${broken.join(', ')})`);
    } else {
      const tiktokBody = {
        content: post.tiktok.content,
        profileId: profile._id,
        platforms: [{ platform: 'tiktok', accountId: tiktok._id, ...platformData('tiktok', { music: post.tiktok.music, city: post.city }) }],
        mediaItems: post.tiktok.media.map((url) => ({ type: 'image', url })),
        scheduledFor: post.date,
        timezone: 'Europe/Paris',
      };
      if (dryRun) {
        console.log(`🧪 TikTok ${label} → tiktok (${post.tiktok.media.length} images)`);
      } else {
        const { data, error } = await zernio.posts.createPost({ body: tiktokBody });
        if (error) console.error(`❌ TikTok ${label} : ${JSON.stringify(error)}`);
        else {
          tiktokPosts++;
          console.log(`✅ TikTok ${label} (id: ${data?.post?._id ?? data?._id})`);
        }
      }
    }
  }

  if (post.google?.image && !tiktokOnly && (googleOnly || !storiesOnly) && new Date(post.date) > new Date()) {
    if (!google) {
      if (googleOnly) console.log(`⚠️  Google ${label} : aucun compte Google Business Profile connecté`);
    } else if (!(await isOnline(post.google.image))) {
      console.log(`❌ Google ${label} : image introuvable (${post.google.image})`);
    } else {
      const googleBody = {
        content: post.google.content,
        profileId: profile._id,
        platforms: [{
          platform: 'googlebusiness',
          accountId: google._id,
          platformSpecificData: { languageCode: 'fr', callToAction: { type: 'LEARN_MORE', url: GOOGLE_URL } },
        }],
        mediaItems: [{ type: 'image', url: post.google.image }],
        scheduledFor: post.date,
        timezone: 'Europe/Paris',
      };
      if (dryRun) {
        console.log(`🧪 Google ${label} → googlebusiness`);
      } else {
        const { data, error } = await zernio.posts.createPost({ body: googleBody });
        if (error) console.error(`❌ Google ${label} : ${JSON.stringify(error)}`);
        else {
          googlePosts++;
          console.log(`✅ Google ${label} (id: ${data?.post?._id ?? data?._id})`);
        }
      }
    }
  }

  if (!post.story || googleOnly || tiktokOnly) continue;
  const storyDate = new Date(new Date(post.date).getTime() + STORY_DELAY_MS);
  if (storyDate <= new Date()) {
    console.log(`⏭️  story ${label} : date passée, ignorée`);
    continue;
  }
  if (!(await isOnline(post.story))) {
    console.log(`❌ story ${label} : image introuvable (${post.story})`);
    continue;
  }
  const storyTargets = accounts.filter((acc) => ['instagram', 'facebook'].includes(acc.platform));
  const storyBody = {
    content: '',
    profileId: profile._id,
    platforms: storyTargets.map((acc) => ({ platform: acc.platform, accountId: acc._id, platformSpecificData: { contentType: 'story' } })),
    mediaItems: [{ type: 'image', url: post.story }],
    scheduledFor: storyDate.toISOString(),
    timezone: 'Europe/Paris',
  };
  if (dryRun) {
    console.log(`🧪 story ${label} → ${storyTargets.map((a) => a.platform).join(' + ')} à ${storyDate.toLocaleTimeString('fr-FR', { timeZone: 'Europe/Paris', hour: '2-digit', minute: '2-digit' })}`);
    continue;
  }
  const { data, error } = await zernio.posts.createPost({ body: storyBody });
  if (error) {
    console.error(`❌ story ${label} : ${JSON.stringify(error)}`);
    continue;
  }
  stories++;
  console.log(`✅ story ${label} (id: ${data?.post?._id ?? data?._id})`);
}

if (!dryRun) console.log(`\n${scheduled} posts, ${stories} stories, ${tiktokPosts} carrousels TikTok et ${googlePosts} posts Google programmés.`);
