# Construit les configs de visuels, les fichiers de posts et les entrées SEO à partir de specs-dec-jan.py.
# Usage (depuis zernio/) : python3 visuels/editorial/lots/build-dec-jan.py
import json, re, unicodedata, os, html
from pathlib import Path
here = Path(__file__).parent
exec((here / 'specs-dec-jan.py').read_text(encoding='utf-8'))
Z = here.parents[2]  # zernio/
V = Z / 'visuels'
SIG = "🏡 Construisez · Permis de construire et déclarations préalables en Île-de-France, depuis 2018\n🌐 construisez.fr · devis sous 24 h"
HOME = "📍 Saint-Maur-des-Fossés (94) · Île-de-France"
MUSIC = ['7395017880255989776', '6867622442538371073', '6716010812382644226', '7338118640749365249', '7244681450854975489']
END = {'CONSEIL': "Chaque projet a sa réponse.", 'VRAI OU FAUX': "Vrai ? Faux ? Ça dépend de votre cas.", 'CHECKLIST': "Enregistrez ce post avant de vous lancer.",
       'QUESTION DE CLIENT': "Vous vous posez la même question ?", 'COULISSES': "Votre projet commence par une question."}
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()).strip('-')
plain = lambda t: t.replace('[[', '').replace(']]', '')
tiktok_caption = lambda hook, kw, tags: f"{hook}\n\n👉 Écrivez « {kw} » en commentaire pour la réponse.\n\n{tags}"
lots = {'fin-decembre-2026': [], 'janvier-2027': []}
seo = json.loads((Z / 'seo/seo-posts.json').read_text(encoding='utf-8'))
def photo(date):
    if date not in PHOTOS: return {}
    src, label, fit = PHOTOS[date]
    return dict(photo=dict(src=src, label=label, **({'fit': fit} if fit else {})))
music_i = 0

def lot(date): return 'fin-decembre-2026' if date < '2027' else 'janvier-2027'

for t in TEASERS:
    nom = f"{t['date'][5:]}-{slug(t['kw'])}"
    n = len(t['qs'])
    text = sum(([q, ''] for q in t['qs']), [])[:-1]
    cfg = dict(label={'QUESTION DE CLIENT': 'VOS QUESTIONS'}.get(t['fmt'], t['fmt']), kicker=t['kicker'], title=t['title'], sub=t['sub'],
               steps=[dict(title=t.get('qtitle', "La réponse dépend de votre cas"), text=text,
                           quote="La réponse dépend de votre cas. On vous la donne en message." if 'qtitle' in t else "On vous répond sur votre cas, en message.")],
               end=END[t['fmt']], meta=["Île-de-France.", "construisez.fr · devis sous 24 h"], cta=f"Écrivez « {t['kw']} » en DM pour la réponse", **photo(t['date']))
    (V / 'editorial' / f'{nom}.json').write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    hook = plain(t['title'])
    intro = {'VRAI OU FAUX': "Vrai ou faux ? La réponse dépend de votre cas :", 'CHECKLIST': f"{n} questions à se poser avant de vous lancer :"}.get(t['fmt'], "La réponse dépend de votre cas :")
    qs = '\n'.join(f"❓ {q}" for q in t['qs'])
    extra = "\n\n📌 Enregistrez ce post pour votre projet." if t['fmt'] == 'CHECKLIST' else ''
    tags = t['seo'][1]
    content = f"{t['emoji']} {hook}\n\n{intro}\n\n{qs}\n\nChaque situation est différente : on vous donne la réponse sur la vôtre, en message.{extra}\n\n👉 Écrivez « {t['kw']} » en DM pour la réponse.\n\n{HOME}\n\n{SIG}\n\n{tags}"
    google = f"{hook} La réponse dépend de votre cas : {' '.join(t['qs'])}\n\nConstruisez vous répond sur votre projet, partout en Île-de-France. Devis sous 24 h."
    lots[lot(t['date'])].append(dict(date=f"{t['date']}T12:00:00+01:00", theme=t['theme'] + " (version teaser)", objectif=f"{t['fmt'].capitalize()} : question sans réponse, réponse en DM",
        city="Saint-Maur-des-Fossés (94)", media=[f"{nom}-e{i}.png" for i in (1, 2, 3)], content=content, google=dict(content=google),
        tiktok=dict(media=[f"{nom}-e{i}.jpg" for i in (1, 2, 3)], content=tiktok_caption(hook, t['kw'], tags), music=MUSIC[music_i % 5]), _render=['editorial', nom]))
    music_i += 1
    seo[t['date']] = t['seo']

for p in PROJETS_CLAIRS:
    nom = p['nom']
    cfg = dict(label='PROJET', kicker=p['kicker'], title=p['title'], sub=p['sub'], steps=p['steps'], end=p['end'],
               meta=["Île-de-France.", "construisez.fr · devis sous 24 h"], cta=f"Écrivez « {p['kw']} » en DM pour savoir comment", **photo(p['date']))
    (V / 'editorial' / f'{nom}.json').write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    hook = plain(p['title'])
    n = len(p['steps']) + 2
    intro = f"À {p['city']}, ce projet :" if p['city'] != 'Île-de-France' else "En Île-de-France, ce projet :"
    lignes = '\n'.join(f"{e} {l}" for e, l in zip(['1️⃣', '2️⃣', '3️⃣'], p['lignes']))
    dossier = f"\n\nLe dossier : {p['dossier']}." if p['dossier'] else ''
    place = f"📍 {p['city']} · {p['dept']}" if p['dept'] else "📍 Île-de-France"
    tags = p['seo'][1]
    content = f"{p['emoji']} {hook}\n\n{intro}\n\n{lignes}{dossier}\n\n{p['question']}\n\n👉 Un projet comme celui-ci ? Écrivez « {p['kw']} » en DM.\n\n{place}\n\n{SIG}\n\n{tags}"
    google = f"{hook} {intro} " + ', '.join(l[0].lower() + l[1:] for l in p['lignes']) + '.' + (f" Le dossier : {p['dossier']}." if p['dossier'] else '') + \
             "\n\nUn projet comme celui-ci ? Construisez étudie votre cas partout en Île-de-France. Devis sous 24 h."
    lots[lot(p['date'])].append(dict(date=f"{p['date']}T12:00:00+01:00", theme=p['theme'], objectif="Projet : le problème et le résultat, la méthode en DM",
        city=p['city'], media=[f"{nom}-e{i}.png" for i in range(1, n + 1)], content=content, google=dict(content=google),
        tiktok=dict(media=[f"{nom}-e{i}.jpg" for i in range(1, n + 1)], content=tiktok_caption(hook, p['kw'], tags).replace('pour la réponse', 'pour savoir comment'), music=MUSIC[music_i % 5]), _render=['editorial', nom]))
    music_i += 1
    seo[p['date']] = p['seo']

# Projets sombres de décembre : un fichier HTML au style d'origine, rendu par generate.cjs
head = (V / 'realisation-courtry.html').read_text(encoding='utf-8').split('<body>')[0]
foot = lambda swipe=True: f'<div class="footer"><span class="brand"><img src="brand/logo-mark.png" alt="">CONSTRUISEZ</span><span{" class=\"swipe\"" if swipe else ""}>{"GLISSEZ →" if swipe else "construisez.fr"}</span></div>'
sections = []
for p in PROJETS_SOMBRES:
    i = p['id']
    pts = '\n    '.join(f'<div class="pt"><div class="n">{n}</div><div><span>{html.escape(t).replace(' ?', '&nbsp;?')}</span></div></div>' for n, t in p['pts'])
    sections.append(f'''<section class="slide" id="{i}a">
  <div class="photo" style="background-image:url('{p['photo']}')"></div>
  <div class="kicker">{p['kicker']}</div>
  <h1 class="xl">{p['h1']}</h1>
  <div class="sub push">{p['sub']}</div>
  {foot()}
</section>

<section class="slide" id="{i}b">
  <div class="kicker">Avant / après · côté rue</div>
  <h1 class="s">{p['ba']}</h1>
  <div class="ba">
    <figure><img src="{p['avant']}" alt=""><figcaption>AVANT</figcaption></figure>
    <figure class="after"><img src="{p['apres']}" alt=""><figcaption>APRÈS · IMAGE DU PROJET</figcaption></figure>
  </div>
  {foot()}
</section>

<section class="slide" id="{i}c">
  <div class="kicker">La réponse dépend de 3 questions</div>
  <h1 class="m">Et chez vous, <em>comment faire&nbsp;?</em></h1>
  <div class="pts big">
    {pts}
  </div>
  <div class="push"></div>
  <div class="btn">Écrivez «&nbsp;{p['kw']}&nbsp;» en DM pour savoir comment →</div>
  {foot(False)}
</section>
''')
    hook = p['hook']
    lignes = '\n'.join(f"{e} {l}" for e, l in zip(['1️⃣', '2️⃣', '3️⃣'], p['lignes']))
    tags = p['seo'][1]
    content = f"{p['emoji']} {hook}\n\nEn Île-de-France, ce projet :\n\n{lignes}\n\n{p['question']}\n\n👉 Un projet comme celui-ci ? Écrivez « {p['kw']} » en DM.\n\n📍 Île-de-France\n\n{SIG}\n\n{tags}"
    google = f"{hook} En Île-de-France, ce projet : " + ', '.join(l[0].lower() + l[1:] for l in p['lignes']) + ".\n\nUn projet comme celui-ci ? Construisez étudie votre cas partout en Île-de-France. Devis sous 24 h."
    lots[lot(p['date'])].append(dict(date=f"{p['date']}T12:00:00+01:00", theme=p['theme'], objectif="Projet : le problème et le résultat, la méthode en DM",
        city='Île-de-France', media=[f"{i}{x}.png" for x in 'abc'], content=content, google=dict(content=google), _render=['sombre', 'projets-fin-decembre-2026']))
    seo[p['date']] = p['seo']
(V / 'projets-fin-decembre-2026.html').write_text(head + '<body>\n<style>.pts.big { gap: 22px; margin-top: 56px; } .pts.big .pt { grid-template-columns: 210px 1fr; padding: 32px 30px; } .pts.big .pt .n { font-size: 28px; letter-spacing: .1em; padding-top: 10px; } .pts.big .pt span { font-size: 38px; line-height: 1.3; color: #fff; }</style>\n\n' + '\n'.join(sections) + '</body>\n</html>\n', encoding='utf-8')

for name, posts in lots.items():
    posts.sort(key=lambda p: p['date'])
    (Z / 'posts' / f'{name}.json').write_text(json.dumps(posts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(name, len(posts), [p['date'][5:10] for p in posts])
(Z / 'seo/seo-posts.json').write_text(json.dumps(dict(sorted(seo.items())), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
