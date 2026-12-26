# Zernio — réseaux sociaux de Construisez

Outils en ligne de commande pour publier et programmer les posts de **Construisez**
(permis de construire en Île-de-France) via l'API [Zernio](https://zernio.com).

Par défaut, `npm run post` publie sur les comptes du profil Zernio **Construisez** :

- Instagram `@permis_de_construire_idf`
- Facebook `Construisez.idf`

La clé API ne doit **jamais** apparaître dans des pages web ni être committée.
Ces scripts s'exécutent en local (ou dans une CI) avec la clé dans un fichier `.env`
ignoré par git.

## Mise en place

```bash
cd zernio
npm install
cp .env.example .env
# puis renseignez ZERNIO_API_KEY dans .env
```

## Utilisation

Lister les profils, leurs comptes et leurs `accountId` :

```bash
npm run accounts
```

Vérifier un post sans rien envoyer (`--dry-run`) :

```bash
npm run post -- --content "Votre permis de construire en Île-de-France 🏗️" --media https://exemple.fr/plan.jpg --dry-run
```

Programmer un post sur Instagram et Facebook (heure de Paris) :

```bash
npm run post -- --content "Dépôt de permis de construire : on s'occupe de tout" --media https://exemple.fr/plan.jpg --schedule "2026-11-03T10:00:00+01:00"
```

Publier immédiatement, sur Facebook seulement :

```bash
npm run post -- --only facebook --content "Nouveau projet accepté en mairie ✅" --now
```

Sans `--schedule` ni `--now`, le post est créé en brouillon dans Zernio.

Instagram exige au moins une image ou une vidéo : passez son URL publique avec `--media`
(option répétable pour un carrousel).

### Horaires de publication

`npm run schedule` place chaque post au créneau de son jour, quelle que soit l'heure écrite dans le JSON
(sauf `"heureFixe": true` sur le post). Les créneaux sont dans `src/horaires.js` : un quart d'heure avant le pic
d'abonnés Instagram en ligne (`analytics.getInstagramOnlineFollowers`, heures Meta en heure du Pacifique = +9 h pour Paris).
Depuis le 22 décembre 2026 : lundi, mardi, mercredi, samedi, dimanche 20h45 ; jeudi 12h15 ; vendredi 17h45 (du 4 au 21 décembre, le lundi était à 19h45)
(le vendredi soir, beaucoup moins d'abonnés en ligne). Stories 5 minutes après.

```bash
npm run recaler                 # essai : ce qui bougerait si horaires.js change
npm run recaler -- --apply      # recale les posts déjà programmés
```

### Programmer un calendrier de posts

Les posts prêts à l'emploi sont dans `posts/` (ex. `posts/calendrier-nov-dec-2026.json` : 13 posts,
mardi et jeudi ; l'heure est fixée par `src/horaires.js`). Chaque post a une date, un texte, une idée de visuel et une liste
`media` à remplir avec les URL publiques des images.

```bash
npm run schedule -- posts/calendrier-nov-dec-2026.json --dry-run   # vérifier
npm run schedule -- posts/calendrier-nov-dec-2026.json             # programmer
```

Un post sans image part uniquement sur Facebook (Instagram exige un visuel).
Les posts dont la date est passée, ou dont une image ne répond plus, sont ignorés.

### Stories

Chaque post a sa story (1080×1920, couverture du post + « À voir sur notre profil »),
publiée 5 minutes après le post sur Instagram et Facebook :

```bash
npm run stories -- posts/<fichier>.json                    # génère, envoie et enregistre les stories
npm run schedule -- posts/<fichier>.json                   # programme les posts et leurs stories
npm run schedule -- posts/<fichier>.json --stories-only    # stories seules (posts déjà programmés)
```

### Google Business Profile

Chaque post a aussi une version Google (champ `google` : texte court sans hashtags,
image 1200×900, bouton « En savoir plus » vers construisez.fr). Elle part à la même heure
que le post dès qu'un compte Google Business Profile est connecté au profil Zernio.

```bash
npm run google -- posts/<fichier>.json                     # génère, envoie et enregistre les images Google
npm run schedule -- posts/<fichier>.json --google-only     # programme les versions Google seules
```

Google refuse les numéros de téléphone dans le texte des posts : renvoyer vers le site.

### Créer les visuels

Les visuels (1080×1350, format portrait Instagram) sont décrits en HTML dans `visuels/`
(ex. `visuels/novembre-2026.html`, une `<section class="slide">` par image). Pour les
modifier : éditez le HTML, puis régénérez les PNG et envoyez-les sur le stockage Zernio.

```bash
npm run visuels -- visuels/novembre-2026.html   # génère visuels/novembre-2026/*.png (Playwright)
npm run upload -- visuels/novembre-2026         # envoie les PNG, URL dans visuels/novembre-2026/urls.json
```

Copiez ensuite les URL de `urls.json` dans le champ `media` des posts.

### Autres profils

Le profil ciblé par défaut se change avec `ZERNIO_PROFILE` dans `.env`, ou ponctuellement
avec `--profile "<nom>"` (créez le profil et connectez ses comptes dans le tableau de bord
Zernio). On peut aussi viser des comptes précis avec `--account <platform>:<accountId>`.

## Référence

- Quickstart : https://zernio.com/agent-quickstart.md
- API complète : https://zernio.com/llms.txt · OpenAPI : https://zernio.com/openapi.yaml
- SDK Node : [`@zernio/node`](https://www.npmjs.com/package/@zernio/node)

## Zones visibles (formats verticaux 1080x1920)

Les Reels, TikTok et stories sont recouverts par l'interface des applications. Les générateurs gardent les textes à l'intérieur :

| Format | Rien au-dessus de | Rien en dessous de | Marge droite |
| --- | --- | --- | --- |
| Reels / TikTok (`make-reel.cjs`, `tiktok-*.html`) | y = 220–240 | y = 1440 (légende, pseudo, musique) | 150 px (boutons) |
| Stories (`generate-stories.cjs`) | y = 250 (barre de progression) | y = 1650 (« Envoyer un message ») | — |

Formats : feed Instagram/Facebook 1080x1350 (4:5, la grille du profil le recadre en 3:4 : garder 90 px de marge sur les côtés), stories/Reels/TikTok 1080x1920 (9:16), Google 1200x900 (4:3), vidéos H.264 + AAC 30 i/s.

## Tout partout : Instagram, Facebook et TikTok

Règle demandée par le client : chaque publication part sur Instagram, Facebook et TikTok.

- `npm run tiktok -- posts/<fichier>.json` prépare la version TikTok des carrousels (images verticales 1080x1920 dans la zone visible, légende courte, musique de la bibliothèque commerciale) et l'enregistre dans le champ `tiktok` du post.
- `npm run schedule -- posts/<fichier>.json` programme alors le carrousel sur TikTok à la même heure que le post. `--tiktok-only` ne programme que la version TikTok (posts déjà programmés).
- Ordre pour un nouveau post : `npm run upload`, `npm run stories`, `npm run google`, `npm run tiktok`, puis `npm run schedule`.
- Les Reels (`format: "reel"`) partent sur TikTok par leur propre fichier (`platforms: ["tiktok"]`).
- Actualité : une veille chaque matin et, s'il y a une information vérifiée, un post « ACTU » le jour même. Règles dans `veille/REGLES.md`, sujets vus dans `veille/journal.json`.
- Musique des Reels Instagram : `"igAudio": "<audioId>"` sur le Reel, un titre différent à chaque fois, pris dans `musiques/instagram.json` (catalogue audio Instagram, `searchInstagramAudio`). Le compte Instagram doit rester connecté via Facebook Login. Le Reel Facebook reste sans musique (pas d'option dans Zernio).
- Musique TikTok : une musique différente par post, jamais deux fois la même. `musiques/tiktok.json` liste les titres (bibliothèque commerciale TikTok) et note le post qui a pris chacun ; `npm run tiktok` attribue le prochain titre libre (carrousels, et vidéos `platforms: ["tiktok"]` sans `music`). Quand la liste est vide, ajouter des titres avec `accounts.listTikTokCommercialMusic` (prendre `clip.id`).
- `"noSeo": true` garde la légende telle quelle (pas de ligne mot-clé ni de hashtags du jour) : pour les Reels qui partagent le jour d'un carrousel (ex. `posts/reels-janvier-2027.json`).
- Google Business Profile reste publié à la main (compte non connecté).

## Vidéos racontées (voix + sous-titres)

`node visuels/reels/make-voice-reel.cjs visuels/reels/<nom>.json` monte une vidéo verticale : une image plein écran par phrase,
un léger mouvement de caméra, le sous-titre synchronisé sur la voix, « MAIS » et « DONC » mis en avant.

- Les scripts suivent la règle « mais / donc » : chaque phrase pose un problème ou une conséquence.
- Les voix sont dans `visuels/reels/voix/` (une ligne par fichier, générées avec vidIQ, voix française « Guillaume »). Le texte parlé est dans `voix/scripts.json`.
- Dans le fichier de posts, `voice: true` garde la voix à plein volume sur TikTok et passe la musique en fond.
- Les images de projet (rendus) portent la mention « IMAGE DU PROJET ».
- Pas de vue 3D brute du dossier (fond blanc, herbe plate) dans une vidéo : on part du photomontage d'insertion et on en fait un rendu réaliste, volumes et ouvertures conservés (`*-rendu-apres`).
- `"kicker": "CAS CLIENT · VILLE (00)"` en tête du fichier ajoute une étiquette sous le logo, sur toutes les images.
- Structure des vidéos « Cas client » (demandée par Nicolas le 26/12/2026) : accroche → valeur → boucle de curiosité → valeur → boucle → valeur → appel à l'action → résolution. On donne la réponse, l'appel à l'action passe avant la dernière information, et la dernière boucle est toujours refermée. Exemple : `visuels/reels/cas-client-groslay.json`.
- Règles d'écriture reprises du projet public `instagram-agent-skill` (lu le 26/12/2026, non installé : ses outils de notation ne lisent que l'anglais) : accroche dite en moins de 3 secondes, sans bonjour ni présentation ; un chiffre plutôt qu'un adjectif ; une seule idée et un seul appel à l'action par vidéo ; l'image change à chaque phrase ; la dernière phrase reprend un mot de l'accroche ; les 125 premiers caractères de la légende sont l'accroche.

## Hashtags

5 hashtags au plus par légende (Instagram réduit progressivement la limite à 5 depuis décembre 2025). `src/hashtags.js` garde jusqu'à 3 hashtags propres au sujet, `#permisdeconstruire`, puis un hashtag local (département, sinon `#iledefrance`). `npm run schedule` applique cette règle automatiquement. Sur TikTok, 98 % des vues viennent du fil « Pour toi » : les mots-clés de la première ligne et du texte à l'écran comptent plus que les hashtags.

## Préparer et programmer un calendrier prêt en local

Quand les visuels sont rendus (`node visuels/generate.cjs …`, contrôle `node visuels/check-overflow.cjs …`) et que le JSON du calendrier cite les images par leur nom de fichier :

```bash
node src/prepare-and-schedule.js posts/<fichier>.json visuels/<dossier>
```

Puis reconstruire la page Google : `python3 -I google-manuel/build.py <sha>` (voir `google-manuel/README.md`).

## Clé Zernio dans une session cloud Claude

La clé est enregistrée comme « secret réseau » de l'environnement cloud (réglages de l'environnement, Network secrets, hôte zernio.com) : elle survit aux redémarrages du conteneur et n'est jamais écrite sur le disque. Le relais réseau l'ajoute aux requêtes vers zernio.com. Les scripts `npm run …` lancent Node avec `NODE_USE_ENV_PROXY=1` pour passer par ce relais ; `src/zernio-client.js` donne alors au SDK une valeur leurre. Hors session cloud, le fichier `.env` fonctionne comme avant.

## URL temporaires

Les images envoyées par `npm run upload` reçoivent une adresse `media.zernio.com/temp/…` qui expire au bout de quelques jours. Zernio garde sa propre copie dès qu'un post est programmé : programmer le jour même de l'envoi. Pour reprogrammer plus tard, retirer le fichier de `urls.json` et le renvoyer.

## Tous les posts : la question, pas la réponse

Demande du client (4 décembre 2026), étendue à tous les posts : on pose la question ou le problème, la réponse précise se donne en DM (image « La réponse dépend de 3 questions », `visuels/teasers-decembre-2026.html`). Un post projet montre le problème, le projet et le résultat, jamais la solution technique ou administrative trouvée (c'est le savoir-faire de Construisez). La solution se donne en message : « Laquelle ? On vous l'explique en DM ».

## Référencement (SEO) des posts

Après chaque programmation, ajouter le jour dans `seo/seo-posts.json` puis lancer `npm run seo` (essai à blanc) et `npm run seo -- --apply` :
- une ligne de mots-clés juste après l'accroche, sous forme de question (ce que les gens tapent dans la recherche Instagram et TikTok), sans donner la réponse ;
- 5 hashtags : le cœur du métier (#permisdeconstruire ou #declarationprealable), 2 sur le sujet précis, le département, la ville ou #iledefrance ;
- un texte alternatif sur chaque image Instagram et Facebook (lu par Instagram pour classer le post).
Google n'utilise pas de hashtags : sa version garde un texte riche en mots-clés.
