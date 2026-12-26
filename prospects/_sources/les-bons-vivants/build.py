import json,os,html,re
B='https://les-bons-vivants-maquette.netlify.app'
OUT='site'
TEL='01 41 95 81 55';TL='+33141958155'
MAP='https://www.google.com/maps?cid=15914837942118151120'
LOGO=open('logo.svg').read().replace('<svg','<svg class="lbv" role="img" aria-label="LBV, Les Bons Vivants"')
e=lambda s:html.escape(s,quote=True)
eu=lambda p:(f'{p:.2f}'.replace('.',',') if p%1 else str(int(p)))
ENT=[("Œufs mayonnaise",7),("Pâté en croûte Richelieu",8),("Foie gras au piment d’Espelette",15),("Saumon gravlax, agrumes et aneth",9.5),("Filets de harengs marinés",7.5),("Poêlée de champignons, œuf poché",8.5),("Ravioles gratinées au parmesan",8.5),("Camembert rôti, seul ou à partager",15),("Plateau de charcuterie corse",26.5)]
PLA=[("Noix d’entrecôte","accompagnement et sauce au choix",34),("Côte de bœuf, environ 1 kg","accompagnement et sauce au choix","90 €/kg"),("Tigre qui pleure","accompagnement au choix",26),("Burger LBV","bœuf ou poulet, frites",21),("Saucisse au couteau","purée et son jus",17.9),("Magret de canard","gratin dauphinois, poêlée de champignons, sauce au poivre",32),("Andouillette 5A","purée, sauce moutarde",29),("Saint-Jacques poêlées","écrasé de pommes de terre aux herbes, fondue de poireaux, beurre blanc à la ciboulette",39),("Souris d’agneau confite","purée et son jus",32),("Tartare de bœuf charolais au couteau","frites",21),("Salade César","",18)]
DES=[("Tarte Tatin, crème d’Isigny",8),("Crème brûlée à la vanille",8),("Brioche égarée, caramel beurre salé",9),("Nage d’agrumes et son sorbet citron",7),("Profiteroles, sauce chocolat",9),("Brownie new-yorkais",9),("Riz au lait vanille, caramel beurre salé",7),("Coupe Fontainebleau aux fruits rouges",6),("Coupe Chartreuse",12),("Coupe ardéchoise aux marrons",10),("Café ou thé gourmand","9,50 / 11")]
# nom, appellation, millésime, 14, 50, 75
VIN=[("Loire",[("Domaine Roc de l’Abbaye","Chenin, IGP Val de Loire","2024",6.5,15,30),("Domaine Fournier","Sancerre « Les Belles Vignes »","2025",None,None,45),("Domaine de la Taille aux Loups","Montlouis-sur-Loire « Remus »","2025",None,None,55)]),
("Bourgogne et chardonnay",[("Ropiteau Frères","Chardonnay, Vin de France","2024",6.5,15,31),("JC Perraud","Saint-Véran, bio","2024",None,None,42),("Mosnier","Chablis","2025",None,None,45)])]
FAQ=[("Où se trouve le restaurant Les Bons Vivants ?","Au 23 avenue du Bac, à l’angle de la rue Étienne Marcel, à Saint-Maur-des-Fossés (94210), dans le quartier de La Varenne Saint-Hilaire. La gare la plus proche est La Varenne – Chennevières, sur le RER A."),
("Quels sont les horaires ?","Le restaurant est ouvert le midi du lundi au samedi, de 12 h à 15 h, et le soir du mercredi au samedi, à partir de 19 h. Il est fermé le dimanche."),
("Comment réserver une table ?",f"Par téléphone au {TEL}. La salle n’est pas immense : mieux vaut réserver, surtout le soir et le week-end."),
("Que mange-t-on chez Les Bons Vivants ?","Une cuisine française généreuse : œufs mayonnaise, pâté en croûte, côte de bœuf à partager, tigre qui pleure, souris d’agneau confite, profiteroles."),
("Peut-on boire un verre de vin sans commander une bouteille ?","Oui. Sur la carte des vins, des blancs sont servis au verre de 14 cl, en 50 cl ou en bouteille."),
("Peut-on privatiser le restaurant ?",f"Oui. Les demandes de privatisation se font par téléphone au {TEL}.")]
FV=[("Où trouver un bar à vins à Saint-Maur-des-Fossés ?","Les Bons Vivants est un restaurant et bar à vins situé 23 avenue du Bac, à Saint-Maur-des-Fossés, dans le quartier de La Varenne Saint-Hilaire."),
("Quel est le prix d’un verre de vin blanc ?","Le chenin du Domaine Roc de l’Abbaye et le chardonnay de Ropiteau Frères sont à 6,50 € le verre de 14 cl."),
("Quels vins blancs trouve-t-on à la carte ?","Des blancs de Loire (chenin, sancerre, montlouis-sur-loire) et de Bourgogne (saint-véran, chablis), avec aussi un chardonnay en Vin de France."),
("Que manger avec un verre ?","Un plateau de charcuterie corse, un camembert rôti à partager ou un pâté en croûte Richelieu, par exemple.")]
FP=[("Peut-on privatiser un restaurant à Saint-Maur-des-Fossés ?",f"Oui, Les Bons Vivants, 23 avenue du Bac, accepte les privatisations. La demande se fait par téléphone au {TEL}."),
("Quels jours peut-on demander ?","Le restaurant reçoit le midi du lundi au samedi et le soir du mercredi au samedi. Pour une autre date, posez la question par téléphone."),
("Quel est le prix d’une privatisation ?","Il dépend de la date, du nombre d’invités et du menu. La maison donne un prix après un premier échange."),
("Que faut-il préparer avant d’appeler ?","La date, l’heure, le nombre de personnes, le type d’événement et les éventuelles allergies.")]
li=lambda L:''.join(f'<li><span>{e(n)}</span><b>{p if isinstance(p,str) else eu(p)}</b></li>' for n,p in L)
lp=''.join(f'<li><span>{e(n)}{"<i>"+e(d)+"</i>" if d else ""}</span><b>{p if isinstance(p,str) else eu(p)}</b></li>' for n,d,p in PLA)
faq=lambda F:'<div class="faq">'+''.join(f'<details name="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in F)+'</div>'
def vins():
    o=''
    for r,L in VIN:
        o+=f'<h3>{e(r)}</h3><ul>'
        for n,a,m,p1,p2,p3 in L:
            d=''.join(f' data-{k}="{eu(p)}"' for k,p in(('v',p1),('c',p2),('b',p3)) if p)
            o+=f'<li{d}><span>{e(a)}<i>{e(n)}, {m}</i></span><b>{eu(p1 or p3)}</b></li>'
        o+='</ul>'
    return o
def tablev():
    o='<div class="tab"><table><caption>Prix en euros, relevés sur la carte des vins de la maison</caption><thead><tr><th scope="col">Vin blanc</th><th scope="col">14 cl</th><th scope="col">50 cl</th><th scope="col">75 cl</th></tr></thead><tbody>'
    for r,L in VIN:
        for n,a,m,*p in L: o+=f'<tr><th scope="row">{e(a)}<i>{e(n)}, {m}</i></th>'+''.join(f'<td>{eu(x) if x else "·"}</td>' for x in p)+'</tr>'
    return o+'</tbody></table></div>'
def items(L): 
    r=[]
    for t in L:
        n,p=t[0],t[-1];d=t[1] if len(t)==3 else ''
        m={"@type":"MenuItem","name":n}
        if d:m["description"]=d
        if not isinstance(p,str):m["offers"]={"@type":"Offer","price":f'{p:.2f}',"priceCurrency":"EUR"}
        r.append(m)
    return r
J=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
O=lambda d,o,c=None:{"@type":"OpeningHoursSpecification","dayOfWeek":d,"opens":o,**({"closes":c} if c else {})}
LIEU={"@type":["Restaurant","BarOrPub"],"@id":B+"/#lieu","name":"Les Bons Vivants","alternateName":"LBV","url":B+"/","description":"Restaurant et bar à vins à Saint-Maur-des-Fossés, dans le quartier de La Varenne Saint-Hilaire. Cuisine française généreuse, viandes à partager et vins au verre.","telephone":TL,"image":[B+"/i/partage.jpg",B+"/i/table.webp",B+"/i/foie-gras.webp"],"logo":B+"/logo.svg","address":{"@type":"PostalAddress","streetAddress":"23 avenue du Bac","postalCode":"94210","addressLocality":"Saint-Maur-des-Fossés","addressRegion":"Île-de-France","addressCountry":"FR"},"geo":{"@type":"GeoCoordinates","latitude":48.7968876,"longitude":2.5057492},"hasMap":MAP,"areaServed":[{"@type":"City","name":"Saint-Maur-des-Fossés"},{"@type":"AdministrativeArea","name":"Val-de-Marne"}],"servesCuisine":["Française","Bistrot"],"priceRange":"€€","acceptsReservations":True,"hasMenu":{"@id":B+"/#menu"},"openingHoursSpecification":[O(J,"12:00","15:00"),O(["Wednesday","Thursday"],"19:00","23:00"),O(["Friday"],"19:00"),O(["Saturday"],"19:00","00:00")],"sameAs":["https://www.instagram.com/lesbonsvivants___/",MAP]}
MENU={"@type":"Menu","@id":B+"/#menu","name":"La carte des Bons Vivants","inLanguage":"fr","hasMenuSection":[{"@type":"MenuSection","name":n,"hasMenuItem":items(L)} for n,L in(("Entrées",ENT),("Plats",PLA),("Desserts",DES))]+[{"@type":"MenuSection","name":"Vins blancs","hasMenuItem":[{"@type":"MenuItem","name":f'{a}, {n}, {m}',"offers":{"@type":"Offer","price":f'{p3:.2f}',"priceCurrency":"EUR","description":"Bouteille de 75 cl"}} for r,L in VIN for n,a,m,p1,p2,p3 in L]}]}
def ld(u,t,d,F,home,nom=None):
    g=[{"@type":"WebSite","@id":B+"/#site","url":B+"/","name":"Les Bons Vivants","inLanguage":"fr"},{"@type":"WebPage","@id":B+u,"url":B+u,"name":t,"description":d,"inLanguage":"fr","dateModified":"2026-12-26","isPartOf":{"@id":B+"/#site"},"about":{"@id":B+"/#lieu"}},LIEU]
    if home:g.append(MENU)
    else:g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":B+"/"},{"@type":"ListItem","position":2,"name":nom,"item":B+u}]})
    g.append({"@type":"FAQPage","@id":B+u+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in F]})
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
def page(u,t,d,F,body,home=False,nom=None):
    assert len(t)<=62 and len(d)<=160,(len(t),len(d),u)
    s=f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(d)}">
<meta name="robots" content="noindex,nofollow"><link rel="canonical" href="{B+u}"><meta name="theme-color" content="#0c0a09">
<meta property="og:type" content="website"><meta property="og:site_name" content="Les Bons Vivants"><meta property="og:url" content="{B+u}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:image" content="{B}/i/partage.jpg"><meta property="og:locale" content="fr_FR"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/rufina.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/icone.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld(u,t,d,F,home,nom)}</script></head>
<body class="{'home' if home else 'in'}"><a class="skip" href="#main">Aller au contenu</a>
<header class="bar"><a href="/" aria-label="Les Bons Vivants, accueil">{LOGO}</a>
<nav aria-label="Principal"><a href="/#carte">La carte</a><a href="/bar-a-vins-saint-maur/">Les vins</a><a href="/privatisation-restaurant-saint-maur/">Privatiser</a><a href="/#venir">Venir</a></nav>
<a class="tel" href="tel:{TL}"><span>Réserver</span> {TEL}</a></header>
<main id="main">{body}</main>
<footer><div class="ft"><a href="/" aria-label="Accueil">{LOGO}</a><p>Les Bons Vivants<br>Restaurant et bar à vins<br>23 avenue du Bac<br>94210 Saint-Maur-des-Fossés</p><p><a href="tel:{TL}">{TEL}</a><br><a href="https://www.instagram.com/lesbonsvivants___/" rel="noopener">Instagram</a><br><a href="{MAP}" rel="noopener">Itinéraire</a></p><p><a href="/#carte">La carte</a><br><a href="/bar-a-vins-saint-maur/">Bar à vins à Saint-Maur</a><br><a href="/privatisation-restaurant-saint-maur/">Privatiser le restaurant</a></p></div>
<p class="maq">Maquette de présentation par Atelier NA, site non officiel. Photos, dessin et logo : Les Bons Vivants. L’abus d’alcool est dangereux pour la santé, à consommer avec modération.</p></footer>
<a class="pouce" href="tel:{TL}">Réserver une table<b>{TEL}</b></a>
<script src="/main.js" defer></script></body></html>'''
    p=OUT+u;os.makedirs(p,exist_ok=True);open(p+'index.html','w').write(s)
zig='M-60 380'+''.join(f'L{1140 if i%2==0 else -60} {380+i*62}' for i in range(25))
FAC=f'''<svg class="fac" viewBox="0 340 1080 1420" aria-hidden="true"><defs>
<linearGradient id="lu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd58c"/><stop offset=".55" stop-color="#e08a3a"/><stop offset="1" stop-color="#8f3f12"/></linearGradient>
<radialGradient id="so"><stop offset="0" stop-color="#e08a3a" stop-opacity=".55"/><stop offset="1" stop-color="#e08a3a" stop-opacity="0"/></radialGradient>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset=".84" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="fh"><stop stop-color="#000"/><stop offset=".2" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="bas"><rect y="340" width="1080" height="1420" fill="url(#fd)"/><rect y="340" width="1080" height="1420" fill="url(#fh)"/></mask>
<mask id="tr" maskUnits="userSpaceOnUse" x="0" y="340" width="1080" height="1420"><path class="hach" pathLength="1" d="{zig}" fill="none" stroke="#fff" stroke-width="104"/></mask></defs>
<g mask="url(#bas)"><path class="sil" d="M0 940L60 830L125 690L212 520L235 490L585 490L672 560L672 520L745 520L748 660L832 752L872 745L876 812L935 860L1080 785V1760H0Z"/>
<g class="lum"><path d="M32 1222L188 1146V1492L32 1424Z"/><path d="M275 1160H366V1506H275Z"/><path d="M387 1160H477V1506H387Z"/><path d="M290 1112H476V1138H290Z"/><path d="M503 1184H541V1500H503Z"/><path d="M814 1216H850V1368H814Z"/></g><g class="lum l2"><path d="M318 684H498V848H318Z"/><path d="M806 888L848 918V1012L806 992Z"/></g>
<ellipse class="lum l3" cx="350" cy="1590" rx="520" ry="120"/>
<g mask="url(#tr)"><image href="/i/facade.webp" y="340" width="1080" height="1420"/></g><image class="ens" href="/i/enseigne.webp" y="340" width="1080" height="1420"/></g></svg>'''
home=f'''
<section class="nuit"><h1><span class="nom" aria-hidden="true"><span>Les Bons</span> <span>Vivants</span></span><span class="vh">Les Bons Vivants, </span><span class="quoi">Restaurant et bar à vins<br>à Saint-Maur-des-Fossés</span></h1>
{FAC}
<div class="g"><p class="etat" data-etat>Midi du lundi au samedi<br>Soir du mercredi au samedi</p></div>
<div class="d"><a class="bt" href="tel:{TL}">Réserver au {TEL}</a><a class="ln" href="#carte">Lire la carte</a></div></section>
<section class="salle" aria-label="La salle"><div class="st"><picture><source media="(max-width:700px)" srcset="/i/table-m.webp"><img src="/i/table.webp" width="2000" height="1587" alt="La carte des vins posée sur une table en bois, avec des verres et un moulin à poivre, chez Les Bons Vivants" loading="lazy"></picture>
<div class="rid rg"></div><div class="rid rd"></div><p class="mot">Un lieu où l’on prend le temps<br>de se retrouver.</p><p class="mot2">Une cuisine généreuse, de bons vins et, surtout, le bonheur de vous recevoir.</p></div></section>
<section class="carte" id="carte"><div class="pap"><header><h2>La carte</h2><p>Fait maison et avec amour</p></header>
<div class="vol v1"><h3>Entrées</h3><ul>{li(ENT)}</ul></div>
<div class="vol v2"><h3>Plats</h3><ul>{lp}</ul><p class="acc"><b>Accompagnements</b> frites, purée, gratin dauphinois, légumes, salade<br><b>Sauces</b> poivre, moutarde, roquefort</p></div>
<div class="vol v3"><h3>Desserts</h3><ul>{li(DES)}</ul></div>
<p class="nt">Prix en euros, relevés sur l’ardoise de novembre 2026. La carte peut changer, le plat du jour s’annonce en salle.</p></div></section>
<section class="vins" id="vins"><div class="vt"><h2>Au verre,<br>ou la bouteille entière</h2><p>La maison est aussi un bar à vins. Choisissez le format, la carte des blancs suit.</p>
<div class="fmt" role="group" aria-label="Format">
<button type="button" data-f="v" aria-pressed="true"><svg viewBox="0 0 120 230" aria-hidden="true"><clipPath id="c1"><path d="M38 14L20 84C20 116 42 128 60 134C78 128 100 116 100 84L82 14Z"/></clipPath><g clip-path="url(#c1)"><rect class="vin" y="78" width="120" height="60"/></g><path d="M38 14L20 84C20 116 42 128 60 134C78 128 100 116 100 84L82 14ZM60 134V214M30 218C40 212 80 212 90 218"/></svg><span>14 cl</span></button>
<button type="button" data-f="c" aria-pressed="false"><svg viewBox="0 0 120 230" aria-hidden="true"><clipPath id="c2"><path d="M46 40V92C46 116 18 130 18 176C18 204 30 218 44 218H76C90 218 102 204 102 176C102 130 74 116 74 92V40Z"/></clipPath><g clip-path="url(#c2)"><rect class="vin" y="104" width="120" height="120"/></g><path d="M42 40H78M46 40V92C46 116 18 130 18 176C18 204 30 218 44 218H76C90 218 102 204 102 176C102 130 74 116 74 92V40"/></svg><span>50 cl</span></button>
<button type="button" data-f="b" aria-pressed="false"><svg viewBox="0 0 120 230" aria-hidden="true"><clipPath id="c3"><path d="M50 12V72C50 88 30 92 30 116V212Q30 218 36 218H84Q90 218 90 212V116C90 92 70 88 70 72V12Z"/></clipPath><g clip-path="url(#c3)"><rect class="vin" y="56" width="120" height="170"/></g><path d="M48 26H72M50 12H70M50 12V72C50 88 30 92 30 116V212Q30 218 36 218H84Q90 218 90 212V116C90 92 70 88 70 72V12"/></svg><span>75 cl</span></button></div>
<a class="ln" href="/bar-a-vins-saint-maur/">Voir les vins et leurs prix</a></div>
<div class="vl" aria-live="polite">{vins()}</div></section>
<section class="fetes"><div class="fg"><figure class="rv"><img src="/i/foie-gras.webp" width="1088" height="595" alt="Foie gras maison des Bons Vivants, servi avec du pain toasté et un chutney" loading="lazy"></figure><div><h2>Le foie gras de la maison, chez vous</h2><p>Au piment d’Espelette et à l’Armagnac, préparé par le chef. À emporter pour les fêtes, 150 € le kilo, sur commande au restaurant ou par téléphone.</p><a class="ln" href="tel:{TL}">Commander au {TEL}</a></div></div>
<aside class="rev" data-fin="2027-01-01T04:00:00+01:00"><h2>Jeudi 31 décembre,<br>le réveillon</h2><p>Ambiance speakeasy, DJ et une bouteille de champagne pour deux.</p><ol><li>Cappuccino de champignons<i>copeaux de foie gras</i></li><li>Carpaccio de Saint-Jacques<i>fruits de la passion</i></li><li>Filet de bœuf aux morilles<i>écrasé de pommes de terre aux brisures de truffe</i></li><li>Moelleux au chocolat à la clémentine corse<i>ou profiteroles, glace vanille</i></li></ol><p class="px">110 € par personne</p><a class="bt" href="tel:{TL}">Réserver sa table</a></aside></section>
<section class="avis"><h2 class="vh">Ce qu’en disent les clients</h2><blockquote class="a1"><p>Le gratin dauphinois maison est une tuerie.</p><cite>Franck A., novembre 2026</cite></blockquote><blockquote class="a2"><p>La cuisine est excellente, avec uniquement des produits frais, et la carte des vins est très belle.</p><cite>Raphaël R., décembre 2026</cite></blockquote><blockquote class="a3"><p>Adresse au top, 4 passages et un sans-faute !</p><cite>Maud P., décembre 2026</cite></blockquote><p class="nt"><a href="{MAP}" rel="noopener">4,9 sur 5 pour 280 avis Google</a>, relevés le 26 décembre 2026</p></section>
<section class="venir" id="venir"><figure><img src="/i/enseigne-rue.webp" width="1800" height="733" alt="L’enseigne dorée Les Bons Vivants, restaurant et bar à vins, à l’angle de la rue Étienne Marcel" loading="lazy"></figure>
<div class="vg"><div><h2>À l’angle de l’avenue du Bac et de la rue Étienne Marcel</h2><p>23 avenue du Bac, 94210 Saint-Maur-des-Fossés, quartier de La Varenne Saint-Hilaire. RER A, gare de La Varenne – Chennevières.</p><a class="bt" href="{MAP}" rel="noopener">Ouvrir l’itinéraire</a></div>
<table class="hr"><caption>Horaires</caption><tbody><tr data-j="1"><th scope="row">Lundi</th><td>12 h à 15 h</td><td></td></tr><tr data-j="2"><th scope="row">Mardi</th><td>12 h à 15 h</td><td></td></tr><tr data-j="3"><th scope="row">Mercredi</th><td>12 h à 15 h</td><td>19 h à 23 h</td></tr><tr data-j="4"><th scope="row">Jeudi</th><td>12 h à 15 h</td><td>19 h à 23 h</td></tr><tr data-j="5"><th scope="row">Vendredi</th><td>12 h à 15 h</td><td>dès 19 h</td></tr><tr data-j="6"><th scope="row">Samedi</th><td>12 h à 15 h</td><td>19 h à minuit</td></tr><tr data-j="0"><th scope="row">Dimanche</th><td>fermé</td><td></td></tr></tbody></table></div></section>
<section class="priv"><h2>Toute la salle<br>pour vous</h2><p>Anniversaire, repas d’équipe, baptême : le restaurant se privatise. Un appel suffit pour vérifier une date.</p><a class="ln" href="/privatisation-restaurant-saint-maur/">Préparer sa demande</a></section>
<section class="qs"><h2>Avant de venir</h2>{faq(FAQ)}</section>'''
page('/','Les Bons Vivants, restaurant et bar à vins à Saint-Maur (94)','Restaurant et bar à vins à Saint-Maur-des-Fossés, quartier La Varenne : côte de bœuf, tigre qui pleure, vins au verre. Réservation au 01 41 95 81 55.',FAQ,home,True)
page('/bar-a-vins-saint-maur/','Bar à vins à Saint-Maur-des-Fossés | Les Bons Vivants','Bar à vins à Saint-Maur-des-Fossés, La Varenne : blancs de Loire et de Bourgogne au verre dès 6,50 €, planche corse, camembert rôti. 23 avenue du Bac.',FV,f'''
<section class="tete"><h1>Un bar à vins<br>avenue du Bac,<br>à Saint-Maur</h1><p>On vient pour dîner, ou seulement pour un verre et une planche. Les blancs commencent à 6,50 € les 14 cl.</p></section>
<figure class="large rv"><img src="/i/carte-vins.webp" width="1400" height="753" alt="La carte des vins des Bons Vivants, page des blancs"></figure>
<section class="bloc"><h2>Les vins blancs</h2>{tablev()}<p class="nt">Extrait de la carte, qui compte aussi d’autres blancs de Bourgogne, dont un pouilly-fuissé. La sélection change avec les arrivages.</p></section>
<section class="bloc"><h2>Avec le verre</h2><ul class="duo"><li><span>Plateau de charcuterie corse</span><b>26,50</b></li><li><span>Camembert rôti, seul ou à partager</span><b>15</b></li><li><span>Pâté en croûte Richelieu</span><b>8</b></li><li><span>Foie gras au piment d’Espelette</span><b>15</b></li></ul><a class="ln" href="/#carte">Lire toute la carte</a></section>
<section class="bloc"><h2>Venir boire un verre</h2><p>Les Bons Vivants, 23 avenue du Bac, 94210 Saint-Maur-des-Fossés. Le soir du mercredi au samedi à partir de 19 h, et le midi du lundi au samedi de 12 h à 15 h.</p><a class="bt" href="tel:{TL}">Réserver au {TEL}</a></section>
<section class="qs"><h2>Questions sur les vins</h2>{faq(FV)}</section>''',nom='Bar à vins')
page('/privatisation-restaurant-saint-maur/','Privatiser un restaurant à Saint-Maur | Les Bons Vivants','Privatisation d’un restaurant à Saint-Maur-des-Fossés (94) pour un anniversaire, un repas d’équipe ou une fête de famille. Demande au 01 41 95 81 55.',FP,f'''
<section class="tete"><h1>Privatiser<br>le restaurant,<br>à Saint-Maur</h1><p>Un anniversaire, un repas d’équipe, une fête de famille : la maison ferme ses portes aux autres et les ouvre à vos invités.</p></section>
<figure class="large rv"><img src="/i/enseigne-rue.webp" width="1800" height="733" alt="L’enseigne du restaurant Les Bons Vivants à Saint-Maur-des-Fossés"></figure>
<section class="bloc"><h2>Ce qu’il faut dire au téléphone</h2><ul class="duo"><li><span>La date et l’heure, avec une date de repli si possible</span></li><li><span>Le nombre d’invités, enfants compris</span></li><li><span>Un repas assis ou un moment autour du vin</span></li><li><span>Les allergies et les régimes</span></li></ul><a class="bt" href="tel:{TL}">Appeler le {TEL}</a></section>
<section class="bloc"><h2>À table</h2><p>La cuisine est française et généreuse : charcuterie corse et camembert rôti à partager, côte de bœuf, souris d’agneau confite, profiteroles. Le menu de votre soirée se décide avec la maison.</p><a class="ln" href="/#carte">Lire la carte</a></section>
<section class="qs"><h2>Questions sur la privatisation</h2>{faq(FP)}</section>''',nom='Privatisation')
open(OUT+'/logo.svg','w').write(open('logo.svg').read().replace('currentColor','#f2e6cf'))
open(OUT+'/icone.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#000"/><svg x="9" y="23" width="46" height="18" viewBox="42 76 1158 448" fill="#f2e6cf">'+re.sub(r'</?svg[^>]*>','',open('logo.svg').read())+'</svg></svg>')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap.xml\n')
U=['/','/bar-a-vins-saint-maur/','/privatisation-restaurant-saint-maur/']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{B+u}</loc><lastmod>2026-12-26</lastmod></url>\n' for u in U)+'</urlset>\n')
open(OUT+'/netlify.toml','w').write('[build]\n  publish = "."\n\n# MAQUETTE : à retirer au lancement officiel\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Robots-Tag = "noindex, nofollow"\n')
pr=lambda p:p if isinstance(p,str) else eu(p)+' €'
L=f'# Les Bons Vivants\n\n> Restaurant et bar à vins, 23 avenue du Bac, 94210 Saint-Maur-des-Fossés (La Varenne Saint-Hilaire), RER A La Varenne – Chennevières. Réservation et privatisation : {TEL}. Midi du lundi au samedi de 12 h à 15 h, soir du mercredi au samedi à partir de 19 h, fermé le dimanche.\n\n## Pages\n- [Accueil et carte]({B}/)\n- [Bar à vins à Saint-Maur]({B}{U[1]})\n- [Privatisation]({B}{U[2]})\n\n## Carte (prix de novembre 2026)\n'
for n,S in(('Entrées',ENT),('Plats',PLA),('Desserts',DES)): L+=f'### {n}\n'+''.join(f'- {t[0]}{" ("+t[1]+")" if len(t)==3 and t[1] else ""} : {pr(t[-1])}\n' for t in S)
L+='### Vins blancs (bouteille de 75 cl)\n'+''.join(f'- {a}, {n}, {m} : {eu(p3)} €\n' for r,V in VIN for n,a,m,p1,p2,p3 in V)+'\n## Questions\n'+''.join(f'### {q}\n{a}\n\n' for q,a in FAQ+FV+FP)
open(OUT+'/llms.txt','w').write(L)
