import json,os,re
BASE='https://the-bakiry-maquette.netlify.app'
logo=open('logo.svg').read(); 
L=lambda t:logo.replace('<svg ',f'<svg role="img" aria-label="{t}" ',1)
faq=[("Où se trouve The Bakiry ?","Au 49 rue Étienne Marcel, à Montreuil (93100), près du métro Croix de Chavaux, sur la ligne 9."),
("Quels sont les horaires ?","Du mardi au vendredi de 8 h 30 à 19 h, le samedi et le dimanche de 9 h 30 à 19 h. Le salon est fermé le lundi."),
("Peut-on commander un gâteau d’anniversaire ?","Oui. Les gâteaux d’anniversaire, de mariage et de naissance se font sur commande, avec un décor personnalisé. Donnez l’occasion, le nombre de personnes et la date par SMS ou par téléphone au 06 63 00 13 60."),
("Y a-t-il un brunch ?","Oui. Le toast brunch se prépare dans une brioche toastée, avec œufs en omelette et cheddar fondant : version avocat, américaine, anglaise ou nordique au saumon fumé."),
("Peut-on emporter ou se faire livrer ?","Tout se prend sur place ou à emporter. Une partie de la carte est aussi livrée par Deliveroo.")]
ld=[{"@context":"https://schema.org","@type":["CafeOrCoffeeShop","Bakery"],"name":"The Bakiry","description":"Salon de thé et pâtisserie artisanale à Montreuil : tartelettes, bûches, gâteaux sur commande, brunch, matcha et café de spécialité.","telephone":"+33663001360","image":"img/partage.jpg","address":{"@type":"PostalAddress","streetAddress":"49 rue Étienne Marcel","postalCode":"93100","addressLocality":"Montreuil","addressCountry":"FR"},"servesCuisine":["Pâtisserie","Brunch","Salon de thé"],"sameAs":["https://www.instagram.com/thebakiry/","https://www.tiktok.com/@thebakiry"],"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday","Thursday","Friday"],"opens":"08:30","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday"],"opens":"09:30","closes":"19:00"}]},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
dl=lambda r:'<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in r)+'</dl>'
html=f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Bakiry, salon de thé et pâtisserie à Montreuil (93)</title>
<meta name="description" content="Salon de thé et pâtisserie artisanale à Montreuil : tartelettes, bûches, brunch, matcha et gâteaux sur commande. 49 rue Étienne Marcel, ouvert du mardi au dimanche.">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#e6d3c4">
<meta property="og:title" content="The Bakiry, salon de thé à Montreuil"><meta property="og:description" content="Pâtisseries maison, brunch et gâteaux sur commande."><meta property="og:image" content="img/partage.jpg"><meta property="og:locale" content="fr_FR">
<link rel="preload" href="fonts/gowun.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
<a class="saut" href="#carte">Aller à la carte</a>
<header class="une">
<picture><source media="(max-width:820px)" srcset="img/tartelette-poire-m.webp"><img src="img/tartelette-poire.webp" width="2700" height="3598" fetchpriority="high" alt="Tartelette aux poires de The Bakiry, chantilly à la vanille et fleur, sur une assiette en grès"></picture>
<nav aria-label="Principal"><a href="#buches">Bûches</a><a href="#carte">Carte</a><a href="#commande">Commander</a><a href="#venir">Venir</a></nav>
<div class="nom">{L("The Bakiry, depuis 2017")}<div class="bas"><h1>Salon de thé et pâtisserie à&nbsp;Montreuil</h1><a class="btn clair" href="#commande">Commander un gâteau</a></div></div>
</header>
<main>
<section class="mot"><p class="g">Une tartelette aux poires, des notes épicées, la douceur de la vanille, et une table pour la manger tranquillement.</p>
<p class="jour"><b id="etat">Ouvert du mardi au dimanche</b>49 rue Étienne Marcel, Montreuil<br><a href="tel:+33663001360">06 63 00 13 60</a></p></section>

<section class="buches" id="buches">
<div class="photo"><img src="img/buches.webp" width="1206" height="2144" alt="Les trois bûches de The Bakiry sur la table en marbre du salon, devant le mur aux branches d’olivier"></div>
<div class="recits">
<div data-x="600" data-y="1180" data-z="1" class="vu"><h2>Trois bûches pour l’hiver</h2><p>Chocolat noisette, miel agrumes ou cacahuète vanille.</p></div>
<div data-x="395" data-y="1215" data-z="1.75"><h3>Chocolat noisette</h3><ul><li>Biscuit noisette</li><li>Crémeux à la noisette</li><li>Praliné noisette</li><li>Mousse au chocolat</li></ul></div>
<div data-x="665" data-y="1340" data-z="1.75"><h3>Miel agrumes</h3><ul><li>Mousse au miel de fleurs</li><li>Crémeux agrumes</li><li>Gel citron</li><li>Ganache vanille</li></ul></div>
<div data-x="925" data-y="1510" data-z="1.75"><h3>Cacahuète vanille</h3><ul><li>Biscuit amande</li><li>Crémeux vanille</li><li>Praliné cacahuète</li><li>Caramel vanillé</li><li>Ganache cacahuète</li></ul><p><a href="tel:+33663001360">Réserver au 06 63 00 13 60</a></p></div>
</div></section>

<section class="carte" id="carte"><figure><img loading="lazy" src="img/chocolat.webp" width="1217" height="2160" alt="Chocolat chaud pâtissier couvert de chantilly et de cacao, sur une table en noyer"></figure>
<div class="txt"><h2>Au salon ou à&nbsp;emporter</h2><div class="plats">
<div><h3>Chocolats et thés</h3>{dl([("Chocolat chaud pâtissier","Nature ou viennois"),("Chocolat Dubaï","Chocolat viennois, chocolat Dubaï et morceaux de cookies"),("Thés","Une sélection du Palais des Thés"),("Boissons fraîches maison","Thé pêche, citronnade à la menthe")])}</div>
<div><h3>Matcha</h3>{dl([("Matcha des îles","Lait de coco, mangue et fruit de la passion"),("Matcha du dragon","Lait d’avoine, hibiscus et fruit du dragon"),("Matcha vanille","Sirop maison à la vanille de La Réunion"),("Matcha framboise ou mangue","Lait et purée de fruit"),("Ube latte","Ube pur, nature ou praliné")])}</div>
<div><h3>Toasts brunch</h3>{dl([("Avocado","Avocat citronné, crème du chef, omelette, cheddar, ciboulette"),("American","Pastrami de bœuf, oignons caramélisés, sauce moutarde miel"),("English","Bacon de bœuf, avocat, crème du chef"),("Nordique","Saumon fumé, avocat, crème nordique")])}</div>
<div><h3>Café de spécialité</h3><p>Un café bio de la parcelle Marcala, au Honduras. La tasse est douce, avec des notes de noisette, de caramel et de chocolat noir.</p><p>Espresso, noisette, flat white, latte, cappuccino ou mocha.</p></div>
</div></div></section>

<section class="cde" id="commande"><form class="txt" id="f"><h2>Un gâteau pour une date qui compte</h2>
<p class="phrase">Bonjour, je voudrais un gâteau pour <select name="o" aria-label="Occasion"><option>un anniversaire</option><option>un mariage</option><option>une naissance</option><option>un diplôme</option><option>le plaisir</option></select>, pour <input name="n" type="number" min="4" max="300" value="12" aria-label="Nombre de personnes"> personnes, le <input name="d" type="date" aria-label="Date souhaitée">. <input name="i" type="text" aria-label="Votre idée" placeholder="Décor, parfum, prénom à écrire…"></p>
<button class="btn">Envoyer par SMS</button><p class="ou">Le message s’ouvre dans votre téléphone, vous le relisez avant l’envoi. Vous pouvez aussi écrire à <a href="https://www.instagram.com/thebakiry/">@thebakiry</a>.</p></form>
<figure><img loading="lazy" src="img/marguerites.webp" width="1440" height="1796" alt="Gâteau d’anniversaire à deux étages décoré de marguerites et de boules jaunes et blanches"></figure></section>

<section class="plateau"><img loading="lazy" src="img/tartelettes.webp" width="1440" height="1796" alt="Plateau de tartelettes assorties de The Bakiry"><p>Les tartelettes se commandent aussi au plateau, pour un mariage ou une grande tablée.</p></section>

<section class="venir" id="venir"><figure><img loading="lazy" src="img/tartelette-dessus.webp" width="1600" height="2133" alt="La tartelette aux poires vue de dessus"></figure>
<div class="txt"><h2>Venir au salon</h2><p class="adr">49 rue Étienne Marcel<br>93100 Montreuil</p><p>Métro Croix de Chavaux, ligne 9.</p>
<table class="h"><caption class="saut">Horaires</caption><tr data-j="1"><th>Lundi</th><td>Fermé</td></tr><tr data-j="2,3,4,5"><th>Mardi au vendredi</th><td>8 h 30 – 19 h</td></tr><tr data-j="6,0"><th>Samedi et dimanche</th><td>9 h 30 – 19 h</td></tr></table>
<p><a class="btn" style="margin-top:24px" href="https://www.google.com/maps/search/?api=1&amp;query=The+Bakiry+49+rue+Etienne+Marcel+93100+Montreuil">Voir l’itinéraire</a></p>
<blockquote>« Le gâteau était aussi beau que délicieux, et le matcha des îles aussi. Le cadre est super cosy, on s’y sent vraiment bien. »<cite>Avis publié sur Google en octobre 2026</cite></blockquote></div></section>

<section class="faq"><h2>Avant de passer</h2><div>{''.join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}</div></section>
</main>
<footer>{L("The Bakiry")}<div><a href="https://www.instagram.com/thebakiry/">Instagram</a><a href="https://www.tiktok.com/@thebakiry">TikTok</a><a href="tel:+33663001360">06 63 00 13 60</a><span class="na">Maquette de présentation par Atelier NA, site non officiel</span></div></footer>
<script src="main.js" defer></script></body></html>'''
import re
h,b=html.split('</head>')
b=re.sub(r' ([?!:;»])','\u00a0\\1',b).replace('« ','«\u00a0')
open('site/index.html','w').write(h+'</head>'+b)
mot=open('logo-mot.svg').read()
open('site/icone.svg','w').write(mot.replace('viewBox="84 470 892 275"','viewBox="70 410 410 410" style="background:#e6d3c4;color:#856c4e"'))
open('site/robots.txt','w').write('User-agent: *\nDisallow: /\n')
open('site/llms.txt','w').write('# The Bakiry\nSalon de thé et pâtisserie artisanale, 49 rue Étienne Marcel, 93100 Montreuil. Téléphone 06 63 00 13 60.\n\n'+'\n'.join(f'## {q}\n{a}\n' for q,a in faq))
