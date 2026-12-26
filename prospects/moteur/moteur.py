"""Génère les maquettes de prospection : python3 moteur.py [slug ...]
Un fichier sites.py décrit chaque commerce ; la direction artistique de chacun est dans son champ css."""
import json,os,re,shutil,sys,html
from PIL import Image
ICI=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(ICI)
J=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'];JE=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
def img(n,alt,cls='',eager=False):
    w,h=Image.open(f'{ICI}/img/{n}.jpg').size
    return f'<img src="assets/img/{n}.jpg" alt="{html.escape(alt)}" width="{w}" height="{h}"'+(f' class="{cls}"' if cls else '')+(' fetchpriority="high"' if eager else ' loading="lazy"')+'>'
def hd(h2,p=''): return f'<div class="hd rv"><h2>{h2}</h2>'+(f'<p>{p}</p>' if p else '')+'</div>'
def sec(i,inner,cls=''): return f'<section class="s {cls}" id="{i}"><div class="wrap">{inner}</div></section>'
def cards(L,n=3): return f'<div class="cards" style="--n:{n}">'+''.join(f'<article class="card rv"><h3>{a}</h3><p>{b}</p></article>' for a,b in L)+'</div>'
def rows(L): return '<ul class="rows">'+''.join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a,b in L)+'</ul>'
def steps(L): return f'<ol class="steps" style="--n:{len(L)}">'+''.join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a,b in L)+'</ol>'
def facts(L): return '<dl class="facts">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in L)+'</dl>'
def gal(L,n=3,ar='16/10'): return f'<div class="gal" style="--n:{n};--ar:{ar}">'+''.join(f'<figure class="rv">{img(a,b)}<figcaption>{b}</figcaption></figure>' for a,b in L)+'</div>'
def prix(T):
    t='<div class="tabs" role="tablist" aria-label="Tarifs">'+''.join(f'<button role="tab" aria-selected="{"true" if i==0 else "false"}" aria-controls="t{i}">{k}</button>' for i,(k,_) in enumerate(T))+'</div>'
    return t+''.join(f'<ul class="pr" role="tabpanel" id="t{i}"{" hidden" if i else ""}>'+''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a,b in L)+'</ul>' for i,(_,L) in enumerate(T))
def two(a,b,cls=''): return f'<div class="two {cls}"><div class="rv">{a}</div><div class="rv">{b}</div></div>'
def txt(h2,*p,extra=''): return f'<div class="txt"><h2>{h2}</h2>'+''.join(f'<p>{x}</p>' for x in p)+extra+'</div>'
def telh(t): return '+33'+re.sub(r'\D','',t)[1:]
def hh(x): return re.sub(r'h00$','h',x.lstrip('0').replace(':','h'))
def typo(s):
    # typographie française, hors balises, scripts et attributs
    out=[];sk=False
    for p in re.split(r'(<[^>]+>)',s):
        if p.startswith('<'):
            if re.match(r'<(script|style)',p): sk=True
            elif re.match(r'</(script|style)',p): sk=False
        elif not sk: p=re.sub(r' ([:;?!»€])','\u00a0\\1',p.replace("'",'’')).replace('« ','«\u00a0')
        out.append(p)
    return ''.join(out)
def build(k,s):
    d=f'{OUT}/{k}';shutil.rmtree(d,ignore_errors=True);[os.makedirs(f'{d}/assets/{x}') for x in('img','css','js','fonts')]
    url=f'https://{k}-maquette.netlify.app/';a=s['addr'];adr=f'{a[0]}, {a[1]} {a[2]}';tel=s['tel'];H=s.get('h')
    P=dict(s['pages'])
    nav=''.join(f'<a href="#{i}">{l}</a>' for i,l in s['nav'])
    st='<p class="st"><i></i><span>Horaires et accès</span></p>' if H else ''
    hero=f'<section class="hero {s.get("hcls","")}" id="accueil">'+s['hero'](f'<div class="ht"><h1><small>{s["kw"]}</small>{s["h1"]}</h1><p class="lead">{s["lead"]}</p><div class="acts"><a class="btn" href="#contact">{s["cta"]}</a><a class="btn alt" href="tel:{telh(tel)}">{tel}</a></div>{st}</div>')+'</section>'
    faq=sec('questions',hd(s.get('faqh','Vos questions'))+'<div class="faq">'+''.join(f'<details class="rv"{" open" if i==0 else ""}><summary>{q}</summary><p>{r}</p></details>' for i,(q,r) in enumerate(s['faq']))+'</div>',s.get('faqc',''))
    if H:
        T='<table class="hrs"><caption class="skip">Horaires d’ouverture</caption>'+''.join(f'<tr data-d="{i}"><th scope="row">{J[i]}</th><td>'+(' · '.join(f'{hh(o)} – {hh(c)}' for o,c in H[i]) or 'Fermé')+'</td></tr>' for i in(1,2,3,4,5,6,0))+'</table>'
    else: T=f'<p>{s["nohours"]}</p>'
    inf=f'<div class="info"><h2>{s["infh"]}</h2><dl><div><dt>Adresse</dt><dd>{a[0]}<br>{a[1]} {a[2]}</dd></div><div><dt>Téléphone</dt><dd><a href="tel:{telh(tel)}">{tel}</a>'+(f'<br><a href="tel:{telh(s["tel2"])}">{s["tel2"]}</a>' if s.get('tel2') else '')+f'</dd></div><div><dt>Email</dt><dd><a href="mailto:{s["mail"]}">{s["mail"]}</a></dd></div>'+(f'<div><dt>Accès</dt><dd>{s["acces"]}</dd></div>' if s.get('acces') else '')+f'</dl><div class="map"><button class="btn alt" data-map="{html.escape(s["name"]+", "+adr)}">Afficher le plan</button></div></div>'
    infos=sec('infos',two(inf,f'<h3 style="margin-bottom:18px">Horaires</h3>{T}','t'),s.get('infc','alt'))
    opt=''.join(f'<option>{x}</option>' for x in s['besoins'])
    form=f'<form><div class="g2"><label>Votre nom<input name="nom" autocomplete="name" required></label><label>Téléphone<input name="tel" type="tel" autocomplete="tel" required></label></div><label>Votre demande<select name="besoin">{opt}</select></label><label>Précisions<textarea name="message" rows="4" placeholder="{html.escape(s["ph"])}"></textarea></label><button class="btn">{s["cta"]}</button><p class="ok" role="status" hidden></p><p class="n">Vos informations servent uniquement à répondre à votre demande.</p></form>'
    contact=sec('contact',two(txt(s['ch2'],s['cp'],extra=f'<a class="btn alt" href="tel:{telh(tel)}">Appeler le {tel}</a>'),form),s.get('cc','dark'))
    P.update(questions=faq,infos=infos,contact=contact)
    body=''.join(P[i] for i in s['order'])
    ld={"@context":"https://schema.org","@graph":[{"@type":s['type'],"@id":url+"#commerce","name":s['name'],"url":url,"image":url+"assets/img/partage.jpg","description":s['desc'],"telephone":telh(tel),"email":s['mail'],"address":{"@type":"PostalAddress","streetAddress":a[0],"postalCode":a[1],"addressLocality":a[2],"addressRegion":"Île-de-France","addressCountry":"FR"},"areaServed":s['zone'],**s.get('ld',{}),
        "hasOfferCatalog":{"@type":"OfferCatalog","name":"Prestations","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":x}} for x in s['besoins'] if not x.startswith('Autre')]}},
        {"@type":"WebSite","@id":url+"#site","url":url,"name":s['name'],"inLanguage":"fr-FR","publisher":{"@id":url+"#commerce"}},
        {"@type":"FAQPage","@id":url+"#questions","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',r)}} for q,r in s['faq']]}]}
    if H: ld['@graph'][0]['openingHoursSpecification']=[{"@type":"OpeningHoursSpecification","dayOfWeek":JE[i],"opens":o,"closes":c} for i in range(7) for o,c in H[i]]
    tel1=telh(tel)
    doc=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{s["title"]}</title>
<meta name="description" content="{html.escape(s["desc"])}">
<!-- MAQUETTE : à retirer au lancement officiel -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="{html.escape(s["name"])}">
<meta property="og:title" content="{html.escape(s["title"])}"><meta property="og:description" content="{html.escape(s["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{url}assets/img/partage.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{s["theme"]}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/{s["f"][0]}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body data-h='{json.dumps(H) if H else "null"}'>
<a class="skip" href="#contenu">Aller au contenu</a>
<!-- MAQUETTE : bandeau à retirer au lancement officiel -->
<div class="demo-banner" role="note">Maquette de démonstration · Proposition de site non officielle</div>
<header class="top"><div class="wrap"><a class="brand" href="#accueil">{s["brand"]}</a><nav id="menu" aria-label="Navigation principale">{nav}</nav><a class="btn" href="#contact">{s["cta"]}</a><button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false"><i></i><i></i><i></i></button></div></header>
<main id="contenu">{hero}{body}</main>
<footer><div class="wrap"><div><a class="brand" href="#accueil">{s["brand"]}</a><p>{s["foot"]}</p></div><ul><li>{a[0]}</li><li>{a[1]} {a[2]}</li><li><a href="tel:{tel1}">{tel}</a></li><li><a href="mailto:{s["mail"]}">{s["mail"]}</a></li></ul><ul>{"".join(f'<li><a href="#{i}">{l}</a></li>' for i,l in s["nav"])}<li><a href="mentions-legales.html">Mentions légales</a></li></ul></div></footer>
<div class="bar"><a href="tel:{tel1}">Appeler</a><a href="#contact">{s["cta"]}</a></div>
<script src="assets/js/main.js" defer></script>
</body>
</html>'''
    doc=typo(doc)
    open(f'{d}/index.html','w').write(doc)
    faces=''
    for n in s['f']:
        it=n.endswith('-italic');fam=n.replace('-italic','')
        w='400' if fam in('marcellus','libre-caslon-display','yeseva-one') else '100 900'
        faces+=f'@font-face{{font-family:"{fam}";src:url(../fonts/{n}.woff2) format("woff2");font-weight:{w};font-style:{"italic" if it else "normal"};font-display:swap{";font-stretch:62% 125%" if fam=="archivo" else ""}}}\n'
        shutil.copy(f'{ICI}/fonts/{n}.woff2',f'{d}/assets/fonts/')
    open(f'{d}/assets/css/style.css','w').write(faces+f':root{{--disp:"{s["f"][0]}";--body:"{s["f"][-1]}";{s["vars"]}}}\n'+open(f'{ICI}/base.css').read()+s['css'])
    shutil.copy(f'{ICI}/main.js',f'{d}/assets/js/main.js')
    for n in set(re.findall(r'assets/img/([\w-]+)\.jpg',doc+s['css']))|set(re.findall(r'\.\./img/([\w-]+)\.jpg',s['css'])):
        if n!='partage': shutil.copy(f'{ICI}/img/{n}.jpg',f'{d}/assets/img/')
    for n in re.findall(r'assets/img/([\w-]+\.png)',doc): shutil.copy(f'{ICI}/img/{n}',f'{d}/assets/img/')
    open(f'{d}/assets/img/favicon.svg','w').write(s['ico'])
    leg=typo(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Mentions légales | {s["name"]}</title><meta name="robots" content="noindex, nofollow"><link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/css/style.css"></head><body><div class="demo-banner">Maquette de démonstration · Proposition de site non officielle</div><main class="wrap txt" style="padding:70px 0 100px;max-width:760px"><p><a href="index.html">Retour au site</a></p><h1 style="font-size:46px;margin:26px 0">Mentions légales</h1><h2 style="font-size:26px;margin:32px 0 10px">Éditeur du site</h2><p>{s["name"]}, {adr}. Téléphone : {tel}. Raison sociale, SIRET et directeur de la publication : à compléter avant la mise en ligne.</p><h2 style="font-size:26px;margin:32px 0 10px">Hébergement</h2><p>Nom et adresse de l'hébergeur : à compléter.</p><h2 style="font-size:26px;margin:32px 0 10px">Données personnelles</h2><p>Les informations du formulaire servent uniquement à répondre à votre demande. Vous pouvez demander leur accès, leur correction ou leur suppression en contactant l'établissement. Le plan Google Maps n'est chargé que si vous le demandez.</p></main></body></html>''')
    open(f'{d}/mentions-legales.html','w').write(leg)
    open(f'{d}/netlify.toml','w').write('[build]\n  publish = "."\n\n# MAQUETTE : à retirer au lancement officiel\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Robots-Tag = "noindex, nofollow"\n')
    open(f'{d}/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n')
    open(f'{d}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{url}</loc></url></urlset>\n')
    hor='\n'.join(f'- {J[i]} : '+(', '.join(f'{hh(o)} à {hh(c)}' for o,c in H[i]) or 'fermé') for i in(1,2,3,4,5,6,0)) if H else '- '+s['nohours']
    st_=lambda x:html.unescape(re.sub('<[^>]+>','',x))
    open(f'{d}/llms.txt','w').write(f'# {s["name"]}\n\n> {s["desc"]}\n\n## Coordonnées\n- Adresse : {adr}\n- Téléphone : {tel}\n- Email : {s["mail"]}\n- Zone : {s["zone"]}\n\n## Horaires\n{hor}\n\n## Questions fréquentes\n'+''.join(f'### {q}\n{st_(r)}\n\n' for q,r in s['faq']))
    pg=f'{ICI}/img/{k}-partage.jpg'
    if os.path.exists(pg): shutil.copy(pg,f'{d}/assets/img/partage.jpg')
    # contrôles de référencement
    assert len(re.findall('<h1',doc))==1,k
    t,m=len(html.unescape(s['title'])),len(s['desc'])
    print(k,'titre',t,'description',m,'h2',len(re.findall('<h2',doc)),'' if t<=62 and 110<=m<=160 else '<<< longueur')
if __name__=='__main__':
    from sites import S
    for k in sys.argv[1:] or S: build(k,S[k])
