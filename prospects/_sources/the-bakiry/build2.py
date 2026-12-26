import json,os,re
exec(open('build.py').read().split("ld=[{")[0])
DATE='2026-12-26'
trace=re.findall(r' d="([^"]+)"',open('logo.svg').read())
mot_,gat_=sorted(trace,key=len,reverse=True) if len(trace)==2 else trace
def LOGO(t): return f'''<div class="logo" role="img" aria-label="{t}"><svg class="gat" viewBox="84 282 892 463" aria-hidden="true"><path class="trait" pathLength="1" d="{gat_}"/><path class="plein" d="{gat_}"/></svg><svg class="mot-l" viewBox="84 282 892 463" aria-hidden="true"><path d="{mot_}"/></svg></div>'''
petit=lambda:f'<svg viewBox="84 470 892 275" aria-hidden="true"><path d="{mot_}"/></svg>'
TEL='<a href="tel:+33663001360">06 63 00 13 60</a>'

# ---------- données structurées
H=[{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday","Thursday","Friday"],"opens":"08:30","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday"],"opens":"09:30","closes":"19:00"}]
CARTE=[("Chocolats et thés",[("Chocolat chaud pâtissier","Nature ou viennois"),("Chocolat Dubaï","Chocolat viennois, chocolat Dubaï et morceaux de cookies"),("Thé noir, thé vert, infusions","Une sélection du Palais des Thés"),("Boissons fraîches maison","Thé pêche, citronnade à la menthe")]),
("Matcha et ube",[("Matcha des îles","Lait de coco, mangue et fruit de la passion"),("Matcha du dragon","Lait d’avoine, hibiscus et fruit du dragon"),("Matcha vanille","Sirop maison à la vanille de La Réunion"),("Matcha framboise ou mangue","Lait et purée de fruit"),("Ube latte","Ube pur, nature ou praliné")]),
("Toasts brunch",[("Avocado","Avocat citronné, crème du chef, omelette, cheddar, ciboulette"),("American","Pastrami de bœuf, omelette, cheddar, oignons caramélisés, sauce moutarde miel"),("English","Bacon de bœuf, omelette, cheddar, avocat, crème du chef"),("Nordique","Saumon fumé, omelette, cheddar, avocat, crème nordique")])]
lieu={"@type":["CafeOrCoffeeShop","Bakery"],"@id":BASE+"/#lieu","name":"The Bakiry","url":BASE+"/","description":"Salon de thé, pâtisserie artisanale et coffee shop à Montreuil, près du métro Croix de Chavaux. Pâtisseries maison, toasts brunch, matcha, café de spécialité et gâteaux sur commande.","telephone":"+33663001360","image":[BASE+"/img/partage.jpg",BASE+"/img/buches.webp",BASE+"/img/marguerites.webp"],"logo":BASE+"/logo.svg","address":{"@type":"PostalAddress","streetAddress":"49 rue Étienne Marcel","postalCode":"93100","addressLocality":"Montreuil","addressRegion":"Île-de-France","addressCountry":"FR"},"geo":{"@type":"GeoCoordinates","latitude":48.8581478,"longitude":2.43148},"hasMap":"https://www.google.com/maps?cid=10680651220258341879","areaServed":[{"@type":"City","name":"Montreuil"},{"@type":"AdministrativeArea","name":"Seine-Saint-Denis"}],"servesCuisine":["Pâtisserie","Brunch","Salon de thé","Café de spécialité"],"hasMenu":{"@id":BASE+"/#menu"},"openingHoursSpecification":H,"sameAs":["https://www.instagram.com/thebakiry/","https://www.tiktok.com/@thebakiry","https://www.google.com/maps?cid=10680651220258341879"],"amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ("Terrasse","Wifi","Jeux pour les enfants")]}
menu={"@type":"Menu","@id":BASE+"/#menu","name":"La carte de The Bakiry","inLanguage":"fr","hasMenuSection":[{"@type":"MenuSection","name":a,"hasMenuItem":[{"@type":"MenuItem","name":n,"description":d} for n,d in b]} for a,b in CARTE]}
def tete(titre,desc,url,faq,extra=(),fil=None,img='partage.jpg'):
    g=[{"@type":"WebSite","@id":BASE+"/#site","url":BASE+"/","name":"The Bakiry","inLanguage":"fr"},
       {"@type":"WebPage","@id":BASE+url,"url":BASE+url,"name":titre,"description":desc,"inLanguage":"fr","dateModified":DATE,"isPartOf":{"@id":BASE+"/#site"},"about":{"@id":BASE+"/#lieu"}},lieu,*extra,
       {"@type":"FAQPage","@id":BASE+url+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
    if fil: g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":BASE+"/"},{"@type":"ListItem","position":2,"name":fil,"item":BASE+url}]})
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow"><link rel="canonical" href="{BASE}{url}"><meta name="theme-color" content="#e6d3c4">
<meta property="og:type" content="website"><meta property="og:site_name" content="The Bakiry"><meta property="og:url" content="{BASE}{url}"><meta property="og:title" content="{titre}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{BASE}/img/{img}"><meta property="og:locale" content="fr_FR"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/gowun.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/icone.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)}</script></head>'''
NAV=[("/#buches","Bûches"),("/#carte","Carte"),("/brunch-montreuil/","Brunch"),("/gateau-sur-commande-montreuil/","Gâteaux"),("/#venir","Venir")]
def nav(cur=''): return '<nav aria-label="Principal">'+''.join(f'<a href="{u}"{" aria-current=page" if u==cur else ""}>{n}</a>' for u,n in NAV)+'</nav>'
def barre(cur=''): return f'<div class="barre"><a class="marque" href="/" aria-label="The Bakiry, accueil">{petit()}</a>{nav(cur)}<a class="btn" href="/gateau-sur-commande-montreuil/#commande">Commander</a></div><div class="pouce"><a href="tel:+33663001360">Appeler</a><a href="/gateau-sur-commande-montreuil/#commande">Commander</a><a href="https://www.google.com/maps?cid=10680651220258341879">Itinéraire</a></div>'
FAQ=lambda f,t:f'<section class="faq" id="questions"><h2>{t}</h2><div>'+''.join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in f)+'</div></section>'
PIED=f'''<footer>{LOGO("The Bakiry")}<address>49 rue Étienne Marcel, 93100 Montreuil<br>Métro Croix de Chavaux, ligne 9<br>{TEL}</address><div><a href="/brunch-montreuil/">Brunch à Montreuil</a><a href="/gateau-sur-commande-montreuil/">Gâteaux sur commande</a><a href="https://www.instagram.com/thebakiry/">Instagram</a><a href="https://www.tiktok.com/@thebakiry">TikTok</a><span class="na">Maquette de présentation par Atelier NA, site non officiel</span></div></footer>
<script src="/main.js" defer></script></body></html>'''
dl=lambda r:'<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in r)+'</dl>'
def form(h): return f'''<section class="cde" id="commande"><form class="txt" id="f"><h2>{h}</h2>
<p class="phrase">Bonjour, je voudrais un gâteau pour <select name="o" aria-label="Occasion"><option>un anniversaire</option><option>un mariage</option><option>une naissance</option><option>un diplôme</option><option>le plaisir</option></select>, pour <input name="n" type="number" min="4" max="300" value="12" aria-label="Nombre de personnes"> personnes, le <input name="d" type="date" aria-label="Date souhaitée">. <input name="i" type="text" aria-label="Votre idée" placeholder="Décor, parfum, prénom…"></p>
<button class="btn">Envoyer par SMS</button><p class="ou">Le message s’ouvre dans votre téléphone, vous le relisez avant l’envoi. Vous pouvez aussi écrire à <a href="https://www.instagram.com/thebakiry/">@thebakiry</a> ou appeler le {TEL}.</p></form>
<figure class="rv"><img loading="lazy" src="/img/marguerites.webp" width="1440" height="1796" alt="Gâteau d’anniversaire à deux étages décoré de marguerites, fait par The Bakiry à Montreuil"></figure></section>'''
def ecrire(url,html):
    h,b=html.split('</head>'); parts=re.split(r'(<script.*?</script>)',b,flags=re.S)
    b=''.join(p if p.startswith('<script') else re.sub(r' ([?!:;»])(?=[\s<]|$)','\u00a0\\1',p).replace('« ','«\u00a0') for p in parts)
    os.makedirs('site'+url,exist_ok=True); open('site'+url+'index.html','w').write(h+'</head>'+b)

# ---------- accueil
fA=[("Où se trouve The Bakiry ?","The Bakiry est au 49 rue Étienne Marcel, à Montreuil (93100), près du métro Croix de Chavaux, sur la ligne 9."),
("Quels sont les horaires de The Bakiry ?","Du mardi au vendredi de 8 h 30 à 19 h, le samedi et le dimanche de 9 h 30 à 19 h. Le salon est fermé le lundi."),
("Peut-on y travailler avec un ordinateur ?","Oui. Le salon a le wifi, et des clients y viennent régulièrement pour étudier ou télétravailler autour d’un café."),
("Y a-t-il une terrasse ?","Oui, une terrasse près des arbres, agréable quand il fait beau."),
("Peut-on venir avec des enfants ?","Oui. Des jeux sont à leur disposition dans le salon."),
("Les pâtisseries sont-elles faites maison ?","Oui. Les pâtisseries, la chantilly et le sirop de vanille sont préparés par la maison."),
("Peut-on emporter ou se faire livrer ?","Tout se prend sur place ou à emporter. Les boissons, les toasts et les cookies sont aussi livrés par Deliveroo.")]
sec=lambda i:f'<div><h3>{CARTE[i][0]}</h3>{dl(CARTE[i][1])}</div>'
acc=tete("The Bakiry, salon de thé et pâtisserie à Montreuil (93)","Salon de thé, pâtisserie et coffee shop à Montreuil, près de Croix de Chavaux : gâteaux maison, toasts brunch, matcha. Ouvert du mardi au dimanche.","/",fA,[menu])+f'''<body class="accueil">
<a class="saut" href="#carte">Aller à la carte</a>{barre()}
<header class="une">
<picture><source media="(max-width:820px)" srcset="/img/tartelette-poire-m.webp"><img src="/img/tartelette-poire-1700.webp" srcset="/img/tartelette-poire-1700.webp 1700w, /img/tartelette-poire.webp 2700w" sizes="100vw" width="2700" height="3598" fetchpriority="high" alt="Tartelette aux poires de The Bakiry, chantilly à la vanille et fleur, sur une assiette en grès"></picture>
{nav()}
<div class="nom">{LOGO("The Bakiry, depuis 2017")}<div class="bas"><h1>Salon de thé et pâtisserie à&nbsp;Montreuil</h1><a class="btn clair" href="#commande">Commander un gâteau</a></div></div>
</header>
<main>
<section class="mot"><p class="g">Une tartelette aux poires, des notes épicées, la douceur de la vanille, et une table pour la manger tranquillement.</p>
<div class="jour"><p>The Bakiry est le salon de thé de Sonia et Yoann, près de Croix de Chavaux à Montreuil. Pâtisseries maison, toasts brunch, matcha et café de spécialité, sur place ou à emporter.</p><p><b id="etat">Ouvert du mardi au dimanche</b>49 rue Étienne Marcel, Montreuil<br>{TEL}</p></div></section>

<section class="buches" id="buches">
<div class="photo"><img src="/img/buches.webp" width="1206" height="2144" alt="Les trois bûches de The Bakiry sur la table en marbre du salon, devant le mur aux branches d’olivier"></div>
<div class="recits">
<div data-x="600" data-y="1180" data-z="1" class="vu"><h2>Trois bûches pour l’hiver</h2><p>Chocolat noisette, miel agrumes ou cacahuète vanille.</p></div>
<div data-x="395" data-y="1215" data-z="1.75"><h3>Chocolat noisette</h3><ul><li>Biscuit noisette</li><li>Crémeux à la noisette</li><li>Praliné noisette</li><li>Mousse au chocolat</li></ul></div>
<div data-x="665" data-y="1340" data-z="1.75"><h3>Miel agrumes</h3><ul><li>Mousse au miel de fleurs</li><li>Crémeux agrumes</li><li>Gel citron</li><li>Ganache vanille</li></ul></div>
<div data-x="925" data-y="1510" data-z="1.75"><h3>Cacahuète vanille</h3><ul><li>Biscuit amande</li><li>Crémeux vanille</li><li>Praliné cacahuète</li><li>Caramel vanillé</li><li>Ganache cacahuète</li></ul><p><a href="tel:+33663001360">Réserver au 06 63 00 13 60</a></p></div>
</div></section>

<section class="carte" id="carte"><figure class="rv"><img loading="lazy" src="/img/chocolat.webp" width="1217" height="2160" alt="Chocolat viennois pâtissier couvert de chantilly et de cacao, sur une table en noyer"></figure>
<div class="txt"><h2>Au salon ou à&nbsp;emporter</h2><div class="plats">
{sec(0)}{sec(1)}<div><h3>{CARTE[2][0]}</h3>{dl(CARTE[2][1])}<p class="suite"><a href="/brunch-montreuil/">Le brunch en détail</a></p></div>
<div><h3>Café de spécialité</h3><p>Un café bio de la parcelle Marcala, au Honduras. La tasse est douce, avec des notes de noisette, de caramel et de chocolat noir.</p><p>Espresso, noisette, flat white, latte, cappuccino ou mocha.</p></div>
</div></div></section>

{form("Un gâteau pour une date qui compte")}

<section class="plateau"><div class="fen"><img loading="lazy" src="/img/tartelettes.webp" width="1440" height="1796" alt="Plateau de tartelettes assorties de The Bakiry"></div><p>Les tartelettes se commandent aussi au plateau, pour un mariage ou une grande tablée.</p></section>

<section class="venir" id="venir"><figure class="rv"><img loading="lazy" src="/img/carrot-cake.webp" width="574" height="766" alt="Part de carrot cake et bouquet de roses sur une table du salon"></figure>
<div class="txt"><h2>Venir au salon</h2><p class="adr">49 rue Étienne Marcel<br>93100 Montreuil</p><p>Métro Croix de Chavaux, ligne 9. Il y a une terrasse, du wifi et des jeux pour les enfants.</p>
<table class="h"><caption class="saut">Horaires</caption><tr data-j="1"><th>Lundi</th><td>Fermé</td></tr><tr data-j="2,3,4,5"><th>Mardi au vendredi</th><td>8 h 30 – 19 h</td></tr><tr data-j="6,0"><th>Samedi et dimanche</th><td>9 h 30 – 19 h</td></tr></table>
<p><a class="btn" style="margin-top:24px" href="https://www.google.com/maps?cid=10680651220258341879">Voir l’itinéraire</a></p>
<blockquote>« Le gâteau était aussi beau que délicieux, et le matcha des îles aussi. Le cadre est super cosy, on s’y sent vraiment bien. »<cite>Avis publié sur Google en octobre 2026</cite></blockquote></div></section>
{FAQ(fA,"Avant de passer")}
</main>'''+PIED
ecrire('/',acc)

# ---------- brunch
fB=[("Où bruncher à Montreuil près de Croix de Chavaux ?","The Bakiry sert des toasts brunch au 49 rue Étienne Marcel, à Montreuil, près du métro Croix de Chavaux (ligne 9), du mardi au dimanche."),
("Peut-on bruncher le dimanche ?","Oui. Le salon est ouvert le samedi et le dimanche de 9 h 30 à 19 h."),
("Que mange-t-on au brunch de The Bakiry ?","Une brioche toastée garnie d’omelette et de cheddar fondant, en quatre versions : avocat, pastrami de bœuf, bacon de bœuf ou saumon fumé. Puis une pâtisserie maison et une boisson."),
("Y a-t-il du porc dans les toasts ?","La carte annonce un pastrami de bœuf et un bacon de bœuf. Pour une allergie ou un régime précis, demandez au comptoir."),
("Faut-il réserver ?","Pour un groupe, appelez le 06 63 00 13 60 avant de venir.")]
b=tete("Brunch à Montreuil, brioche toastée et matcha | The Bakiry","Brunch à Montreuil près de Croix de Chavaux : brioche toastée à l’avocat, au pastrami ou au saumon fumé, matcha et pâtisseries maison. Ouvert le dimanche.","/brunch-montreuil/",fB,[menu],"Brunch à Montreuil")+f'''<body class="page">
<a class="saut" href="#toasts">Aller aux toasts</a>{barre("/brunch-montreuil/")}
<main>
<section class="tete sombre"><div class="txt"><div class="haut"><a class="marque" href="/" aria-label="The Bakiry, accueil">{petit()}</a>{nav("/brunch-montreuil/")}</div><h1>Le brunch à&nbsp;Montreuil, dans une brioche</h1><p>Chez The Bakiry, le toast brunch se prépare dans une grande brioche toastée, à la fois légère et gourmande. On la mange sur place, en terrasse ou à emporter, du mardi au dimanche.</p><p><b class="etat">Ouvert du mardi au dimanche</b><br>49 rue Étienne Marcel, métro Croix de Chavaux</p></div><figure class="rv"><img src="/img/brunch.webp" width="574" height="766" fetchpriority="high" alt="Toast brunch de The Bakiry : brioche toastée, avocat, omelette, crème et ciboulette"></figure></section>
<section class="toasts" id="toasts"><h2>Quatre toasts, la même brioche</h2><ol>{''.join(f"<li><h3>{n}</h3><p>{d}</p></li>" for n,d in CARTE[2][1])}</ol></section>
<section class="tete clair inv"><div class="txt"><h2>Un matcha à côté</h2><p>Le matcha des îles se boit en couches : lait de coco, purée de mangue et fruit de la passion. Le matcha vanille est sucré avec un sirop maison à la vanille de La Réunion.</p><p>Il y a aussi un café bio du Honduras, des jus, et une citronnade à la menthe maison.</p><p class="suite"><a href="/#carte">Voir toutes les boissons</a></p></div><figure class="rv"><img loading="lazy" src="/img/matcha.webp" width="574" height="766" alt="Matcha à la mangue servi en terrasse chez The Bakiry à Montreuil"></figure></section>
<section class="avis"><blockquote>« Je suis allé bruncher, le serveur m’a conseillé la brioche Avocado, super conseil, c’était vraiment très doux. »<cite>Avis publié sur Google en octobre 2026</cite></blockquote></section>
{FAQ(fB,"Le brunch en pratique")}
</main>'''+PIED
b=b.replace("Je suis allé bruncher, le serveur m’a conseillé","[…] le serveur m’a conseillé")
ecrire('/brunch-montreuil/',b)

# ---------- gâteaux
fG=[("Où commander un gâteau d’anniversaire à Montreuil ?","The Bakiry, pâtisserie au 49 rue Étienne Marcel à Montreuil, réalise des gâteaux d’anniversaire sur commande. La demande se fait par SMS ou par téléphone au 06 63 00 13 60, sur Instagram ou au comptoir."),
("Peut-on faire écrire un prénom sur le gâteau ?","Oui. Le prénom, les couleurs et le décor se choisissent avec la pâtissière."),
("Faites-vous des gâteaux de mariage ?","Oui, ainsi que des plateaux de tartelettes pour les mariages et les réceptions."),
("Quand faut-il commander ?","Dès que la date est connue, surtout pour un grand gâteau ou des fleurs modelées. La maison confirme si elle est disponible."),
("Quel est le prix d’un gâteau sur commande ?","Il dépend du nombre de parts et du décor. Donnez ces deux informations dans votre message pour recevoir un prix.")]
svc={"@type":"Service","name":"Gâteaux sur commande à Montreuil","serviceType":"Gâteau d’anniversaire, gâteau de mariage, cake design","provider":{"@id":BASE+"/#lieu"},"areaServed":{"@type":"City","name":"Montreuil"},"availableChannel":{"@type":"ServiceChannel","servicePhone":{"@type":"ContactPoint","telephone":"+33663001360"}}}
g=tete("Gâteau d’anniversaire sur commande à Montreuil | The Bakiry","Gâteaux d’anniversaire, de mariage et de naissance sur commande à Montreuil (93). Décor, prénom, fleurs modelées : envoyez votre idée par SMS à The Bakiry.","/gateau-sur-commande-montreuil/",fG,[svc],"Gâteaux sur commande",'marguerites.webp')+f'''<body class="page">
<a class="saut" href="#commande">Aller à la commande</a>{barre("/gateau-sur-commande-montreuil/")}
<main>
<section class="tete rose"><div class="txt"><div class="haut"><a class="marque" href="/" aria-label="The Bakiry, accueil">{petit()}</a>{nav("/gateau-sur-commande-montreuil/")}</div><h1>Un gâteau sur commande à&nbsp;Montreuil</h1><p>Anniversaire, mariage, naissance ou diplôme : la maison dessine le gâteau avec vous, du prénom posé sur le glaçage jusqu’aux fleurs modelées.</p><a class="btn" href="#commande">Décrire mon gâteau</a></div><figure class="rv"><img src="/img/roses.webp" width="768" height="734" fetchpriority="high" alt="Roses modelées sur un gâteau de The Bakiry"></figure></section>
{form("Dites-nous l’essentiel")}
<section class="plateau"><div class="fen"><img loading="lazy" src="/img/tartelettes.webp" width="1440" height="1796" alt="Plateau de tartelettes pour un mariage, par The Bakiry"></div><p>Pour un mariage, les tartelettes viennent au plateau, à côté du gâteau ou à sa place.</p></section>
<section class="avis"><blockquote>« Que ce soit dans la boutique à Montreuil ou encore sur le terrain lorsqu’elle doit livrer une commande […], Sonia assure ! »<cite>Avis publié sur Google en décembre 2026</cite></blockquote></section>
{FAQ(fG,"Avant de commander")}
</main>'''+PIED
ecrire('/gateau-sur-commande-montreuil/',g)

# ---------- fichiers pour les moteurs et les IA
urls=['/','/brunch-montreuil/','/gateau-sur-commande-montreuil/']
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open('site/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
open('site/llms.txt','w').write(f'# The Bakiry\n\n> Salon de thé, pâtisserie artisanale et coffee shop, 49 rue Étienne Marcel, 93100 Montreuil, près du métro Croix de Chavaux (ligne 9). Téléphone 06 63 00 13 60. Du mardi au vendredi 8 h 30 à 19 h, samedi et dimanche 9 h 30 à 19 h, fermé le lundi.\n\n## Pages\n- [Accueil et carte]({BASE}/)\n- [Brunch à Montreuil]({BASE}/brunch-montreuil/)\n- [Gâteaux sur commande]({BASE}/gateau-sur-commande-montreuil/)\n\n## Carte\n'+''.join(f'### {a}\n'+''.join(f'- {n} : {d}\n' for n,d in l) for a,l in CARTE)+'\n## Questions\n'+''.join(f'### {q}\n{a}\n\n' for q,a in fA+fB+fG))
open('site/logo.svg','w').write(open('logo.svg').read().replace('currentColor','#856c4e'))
print(re.findall(r'<title>(.*?)</title>',acc+b+g),[len(x) for x in re.findall(r'name="description" content="(.*?)"',acc+b+g)])
