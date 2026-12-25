import qrcode,qrcode.image.svg,html,re
S={}
S['riz-djondjon']=dict(name='Riz Djondjon',file='Riz-Djondjon',font='Gloock',body='Manrope',gf='family=Gloock&family=Manrope:wght@400;500;600;700',dark='#0f1a14',cream='#f6efe1',ink='#18201b',acc='#e8cd8a',acc2='#85651c',
 sub="Un site immersif pour donner envie de venir rue Saint-Denis, de réserver une table et de commander en ligne.",
 title="Un site qui donne <i>faim</i>",intro="Une ambiance « jungle de nuit » inspirée du papier peint du restaurant, aux couleurs de votre logo.",
 cards=[('Réserver en un clic',"Votre module de réservation s'ouvre directement sur le site."),('Uber Eats bien visible',"Un bouton pour commander, sur l'accueil comme sur la carte."),('Ouvert en direct',"Le site affiche « Ouvert » ou « Fermé » selon l'heure."),('Agenda des événements',"Soirées et brunchs, avec calendrier et compte à rebours."),('Instagram intégré',"Vos publications ont leur place sur le site."),('Pensé pour le mobile',"Appeler, réserver, commander ou venir en un geste.")],
 sc=[('hero','Accueil','Une entrée <i>immersive</i>',["Votre logo en grand, sur vos plats","Réserver et Uber Eats dès l'ouverture","« Ouvert » ou « Fermé » en temps réel"]),
 ('maison','La maison','Votre <i>histoire</i>',["Le riz djondjon raconté simplement","Vos chiffres clés animés","Terrasse, accueil, fait maison"]),
 ('carte','La carte','Carte et <i>formules</i>',["Plats, accompagnements, douceurs, boissons","Des onglets faciles à parcourir","Prix d'exemple, à remplacer par les vôtres"]),
 ('evenements','Événements','Konpa, brunch <i>et traditions</i>',["Le prochain événement avec compte à rebours","Un calendrier mensuel cliquable","Une fiche pour chaque soirée"]),
 ('infos','Nous trouver','Venir <i>facilement</i>',["Horaires, avec le jour en cours mis en avant","Métros à proximité","Plan et itinéraire"]),
 ('contact','Contact','Groupes et <i>privatisations</i>',["Un formulaire selon la demande","Privatisation, traiteur, groupe","Téléphone, email et réseaux réunis"])],
 mob=[('hero','Accueil'),('carte','La carte'),('evenements','Événements')],
 need=[('La carte','Vos plats, desserts et boissons, avec les prix.'),('Uber Eats','Le lien de votre fiche restaurant.'),('Événements','Vos prochaines dates : soirées, brunchs, fêtes.'),('Photos','Vos plats, la salle et les soirées.'),('Instagram','Votre accord pour relier le compte @rizdjondjon.'),('Mentions légales','Le nom du gérant et le SIRET.')])
S['cdp-paris']=dict(name='CDP Paris',file='CDP-Paris',font='Fraunces',body='Instrument Sans',gf='family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=Instrument+Sans:wght@400;500;600;700',dark='#15110e',cream='#f4ecdf',ink='#1c1612',acc='#dcbc78',acc2='#1d4f91',
 sub="Un seul site pour CDP Lazare et Churrasqueira do Povo, pour donner envie de réserver, de commander et de venir.",
 title="Deux adresses, <i>un seul site</i>",intro="Charbon, bleu azulejo et l'or de votre logo, pour retrouver l'ambiance de vos deux restaurants.",
 cards=[('Réserver en un clic',"La réservation TheFork de chaque restaurant, sans chercher."),('Vos deux adresses',"Une fiche complète pour Lazare et une pour Clichy."),('Ouvert en direct',"Chaque adresse affiche « Ouvert » ou « Fermé » selon l'heure."),('Votre carte complète',"Classée par onglets, avec les prix de votre site actuel."),('Groupes et planches',"Un formulaire pour les privatisations et les évènements."),('Pensé pour le mobile',"Réserver, appeler, venir ou commander en un geste.")],
 sc=[('hero','Accueil','Une entrée <i>immersive</i>',["Vos photos encadrées en arches portugaises","Réserver une table dès l'ouverture","Le statut de vos deux adresses en direct"]),
 ('adresses','Nos adresses','Lazare <i>et Clichy</i>',["Une fiche par restaurant","Réserver, appeler, itinéraire","Métro et compte Instagram de chaque adresse"]),
 ('carte','La carte','La carte, <i>à partager</i>',["Petiscos, poissons, viandes, desserts, enfants","Les prix repris de votre site actuel","Vins et boissons à portée de clic"]),
 ('moments','Rendez-vous','Des moments <i>à vivre</i>',["Suggestions du jour et afterwork","Planches pour vos évènements","Privatisation des salles"]),
 ('infos','Horaires et accès','Venir <i>facilement</i>',["Les horaires de chaque restaurant","Le jour en cours mis en avant","Horaires d'exemple, à confirmer avec vous"]),
 ('contact','Contact','Groupes et <i>privatisations</i>',["Un formulaire avec le choix de l'adresse","Date, nombre de personnes, objet","Téléphones et email réunis"])],
 mob=[('hero','Accueil'),('adresses','Nos adresses'),('carte','La carte')],
 need=[('Les horaires','Les horaires exacts de vos deux restaurants.'),('La carte','Vos dernières cartes et vos prix à jour.'),('Deliveroo','Le lien direct de votre page.'),('Photos','Vos plats, les salles et l\'équipe.'),('Rendez-vous','Vos afterworks, planches et offres de groupe.'),('Mentions légales','La raison sociale et le SIRET.')])
S['onaco']=dict(name='Ô Naco',file='O-Naco',font='Young Serif',body='Outfit',gf='family=Young+Serif&family=Outfit:wght@400;500;600;700',dark='#241e1b',cream='#efe6da',ink='#3f3531',acc='#e9bb63',acc2='#c4572e',noi=1,
 sub="Un site chaleureux pour faire connaître votre table portugaise au Perreux et recevoir des réservations.",
 title="Le Portugal, <i>au Perreux</i>",intro="Votre logo, vos couleurs et un bleu azulejo, pour prolonger l'ambiance de votre Instagram.",
 cards=[('Réserver par message',"La demande arrive toute prête par SMS ou WhatsApp."),('Votre carte en ligne',"Petiscos, grillades, poissons, desserts et bar."),('Ouvert en direct',"« Ouvert » ou « Fermé » selon l'heure, même jusqu'à 2h."),('Vos soirées',"Un agenda et un compte à rebours pour le week-end."),('Instagram mis en avant',"Un lien direct vers vos publications."),('Pensé pour le mobile',"Réserver, appeler ou venir en un geste.")],
 sc=[('hero','Accueil','Une entrée <i>chaleureuse</i>',["Votre logo dans une assiette d'azulejos","Réserver une table dès l'ouverture","« Ouvert » ou « Fermé » en temps réel"]),
 ('casa','La maison','Votre <i>histoire</i>',["L'esprit de la maison en quelques mots","Le midi, le soir et le week-end","Des textes à adapter avec vous"]),
 ('carte','La carte','À la carte, <i>simplement</i>',["Cinq onglets faciles à parcourir","La formule du midi mise en avant","Plats et prix d'exemple, à remplacer"]),
 ('nuits','Soirées','Le week-end <i>jusqu\'à 2h</i>',["Un compte à rebours avant la soirée","Un agenda de vos événements","Dates d'exemple, à remplacer"]),
 ('infos','Horaires et accès','Venir <i>facilement</i>',["Vos horaires repris d'Instagram","Le jour en cours mis en avant","Plan et itinéraire"]),
 ('reserver','Réservation','Une table <i>en un message</i>',["Date, service et nombre de personnes","Envoi par SMS ou WhatsApp","Rien à installer pour vous"])],
 mob=[('hero','Accueil'),('carte','La carte'),('reserver','Réservation')],
 need=[('L\'adresse','L\'adresse exacte du restaurant.'),('La carte','Vos plats, boissons et prix, et la formule du midi.'),('Soirées','Vos prochaines dates.'),('Photos','Vos plats, la salle et la devanture.'),('WhatsApp','La confirmation du numéro pour les réservations.'),('Mentions légales','Le nom du gérant et le SIRET.')])
S['atelier-antoine']=dict(name="L'Atelier d'Antoine",file='Atelier-Antoine',font='Bodoni Moda',body='Work Sans',gf='family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..700&family=Work+Sans:wght@400;500;600;700',dark='#1f140e',cream='#f3ebe0',ink='#22160f',acc='#c9a45c',acc2='#9c5528',
 sub="Un site élégant pour montrer votre savoir-faire et recevoir des demandes de devis avec photo.",
 title="Un site <i>cousu main</i>",intro="Cuir sombre, cognac et laiton, avec une couture en pointillés comme fil rouge.",
 cards=[('Devis avec photo',"Le client photographie sa paire et décrit son besoin."),('Votre savoir-faire',"Vos prestations expliquées simplement."),('Ouvert en direct',"Le site affiche « Ouvert » ou « Fermé » selon l'heure."),('Le cousu main',"Votre spécialité expliquée en quatre étapes."),('Votre histoire',"De l'Espagne à l'Angleterre, puis Miromesnil."),('Pensé pour le mobile',"Appeler, demander un devis ou venir en un geste.")],
 sc=[('hero','Accueil','Une entrée <i>élégante</i>',["Votre spécialité dès la première ligne","Demander un devis ou appeler","« Ouvert » ou « Fermé » en temps réel"]),
 ('savoirfaire','Savoir-faire','Vos <i>prestations</i>',["Six prestations présentées clairement","Le cousu main mis en avant","Textes à valider avec vous"]),
 ('cousumain','Le cousu main','Votre <i>spécialité</i>',["Le remontage expliqué en quatre étapes","Un travail rare, facile à comprendre","De quoi justifier la valeur de l'ouvrage"]),
 ('histoire','L\'histoire','Votre <i>parcours</i>',["Une frise de vos grandes étapes","La pièce du Guinness exposée en boutique","Dates à confirmer avec vous"]),
 ('infos','Horaires et accès','Venir <i>facilement</i>',["Vos horaires, jour en cours mis en avant","Plan et itinéraire","Un bouton pour vous appeler"]),
 ('devis','Devis','Une paire <i>à sauver ?</i>',["Le client choisit la prestation","Il ajoute une photo de ses chaussures","La demande arrive dans votre boîte mail"])],
 mob=[('hero','Accueil'),('savoirfaire','Savoir-faire'),('devis','Devis')],
 need=[('Vos prestations','La liste à jour, avec vos tarifs si vous le souhaitez.'),('Votre email','L\'adresse qui recevra les demandes de devis.'),('Votre histoire','Vos dates et vos articles de presse, à confirmer.'),('Photos','L\'atelier, vos chaussures restaurées et vous.'),('Instagram','Le lien exact de votre compte.'),('Mentions légales','La raison sociale et le SIRET.')])
CSS='''@page{size:1600px 900px;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:"%(body)s",sans-serif;-webkit-print-color-adjust:exact}
.p{width:1600px;height:900px;position:relative;overflow:hidden;page-break-after:always;padding:0 90px;display:flex;align-items:center;gap:70px;background:%(cream)s;color:%(ink)s}.p:last-child{page-break-after:auto}
.d{background:%(dark)s;color:%(cream)s}h1,h2{font-family:"%(font)s",serif;font-weight:400;line-height:1.08}h2{font-size:58px}i{color:%(acc2)s;%(ist)s}.d i{color:%(acc)s}
.k{font-size:17px;font-weight:700;color:%(acc2)s;margin-bottom:22px}.d .k{color:%(acc)s}.l{width:400px;flex:none}ul{list-style:none;margin-top:32px}li{font-size:21px;line-height:1.42;margin-bottom:15px;padding-left:26px;position:relative}li:before{content:"";position:absolute;left:0;top:11px;width:9px;height:9px;border-radius:50%%;background:%(acc)s}
.s{flex:1;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px rgba(128,110,90,.35)}.s img{display:block;width:100%%}
.f{position:absolute;left:90px;right:90px;bottom:34px;display:flex;justify-content:space-between;font-size:16px}.f a{color:inherit;font-weight:600}
.g{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.c{background:#fffdf9;border-radius:14px;padding:28px 26px;min-height:196px}.c b{display:block;font-family:"%(font)s",serif;font-weight:400;font-size:27px;line-height:1.15;margin-bottom:12px}.c span{font-size:19px;line-height:1.42}
.in{font-size:22px;line-height:1.45;margin-top:26px}
.btn{display:inline-block;background:%(acc)s;color:%(dark)s;text-decoration:none;font-weight:700;font-size:24px;padding:20px 32px;border-radius:12px}
.cov h1{font-size:%(h1)s;margin-bottom:26px}.cov .l{width:570px}.cov .in{margin:0 0 38px;font-size:24px}.url{display:block;margin-top:18px;font-size:19px;color:inherit}
.m{flex:1;display:flex;gap:28px;justify-content:center}.m div{width:270px;text-align:center;font-weight:600;font-size:18px}.m img{width:270px;border-radius:26px;display:block;margin-bottom:16px;box-shadow:0 0 0 5px #0008,0 0 0 6px #fff3}
.sig{display:flex;gap:24px;align-items:center;margin-top:54px;font-size:19px;line-height:1.5}.sig img{width:104px;border-radius:24px}.sig b{font-size:24px}.sig a{color:inherit}.sig>div{border-left:4px solid %(acc)s;padding-left:24px}
.qr{width:400px;flex:none;background:#fff;color:#1a1a1a;border-radius:18px;padding:30px;text-align:center;font-size:20px;font-weight:600}.qr svg{width:340px;height:340px;display:block;margin-bottom:14px}'''
T=str.maketrans({"'":"’"})
for k,s in S.items():
 s['ist']='font-style:normal' if s.get('noi') or k=='riz-djondjon' else 'font-style:italic'
 s['h1']='84px' if len(s['name'])<14 else '72px'
 U=f'https://{k}-maquette.netlify.app'; short=U[8:]; n=[1]
 for q in('sub','title','intro','name'): s[q]=s[q].translate(T)
 def foot():
  n[0]+=1; return f'<div class=f><span>Atelier NA · Proposition pour {s["name"]}</span><a href="{U}">{short}</a><span>{n[0]}</span></div>'
 o=[f'<div class="p d cov"><div class=l><div class=k>Proposition de site internet</div><h1>{s["name"]}</h1><p class=in>{s["sub"]}</p><a class=btn href="{U}">Voir la démo en ligne</a><a class=url href="{U}">{short}</a></div><div class=s><img src="shots/{k}-d-hero.jpg"></div></div>']
 grid=lambda c:'<div class=g>'+''.join(f'<div class=c><b>{a}</b><span>{b}</span></div>' for a,b in c).translate(T)+'</div>'
 o.append(f'<div class=p><div class=l><div class=k>Le projet</div><h2>{s["title"]}</h2><p class=in>{s["intro"]}</p></div>{grid(s["cards"])}{foot()}</div>')
 for j,(a,b,c,d) in enumerate(s['sc']):
  li=''.join(f'<li>{x}</li>' for x in d).translate(T)
  o.append(f'<div class="p{" d" if j%2==0 else ""}"><div class=l><div class=k>{b.translate(T)}</div><h2>{c.translate(T)}</h2><ul>{li}</ul></div><div class=s><img src="shots/{k}-d-{a}.jpg"></div>{foot()}</div>')
 ph=''.join(f'<div><img src="shots/{k}-m-{a}.jpg">{b}</div>' for a,b in s['mob'])
 o.append(f'<div class="p d"><div class=l><div class=k>Sur téléphone</div><h2>Parfait sur <i>mobile</i></h2><ul><li>Là où vos clients vous cherchent</li><li>Une barre d’actions toujours visible</li><li>Des boutons faciles à toucher</li></ul></div><div class=m>{ph}</div>{foot()}</div>')
 o.append(f'<div class=p><div class=l><div class=k>Prochaines étapes</div><h2>Ce dont nous avons <i>besoin</i></h2><p class=in>Pour remplacer les contenus d’exemple de la maquette par vos vraies informations.</p></div>{grid(s["need"])}{foot()}</div>')
 q=qrcode.QRCode(border=1,box_size=10);q.add_data(U);svg=q.make_image(image_factory=qrcode.image.svg.SvgPathImage).to_string().decode()
 o.append(f'<div class="p d"><div class=l style="width:auto;flex:1"><div class=k>La démo</div><h2 style="font-size:76px">Essayez le site <i>maintenant</i></h2><p class=in style="margin-bottom:36px">La maquette est en ligne. Ouvrez-la sur votre téléphone ou votre ordinateur.</p><a class=btn href="{U}">{short}</a><div class=sig><img src="logo.png"><div><b>Nicolas Antunes</b><br>Fondateur d’Atelier NA<br><a href="tel:+33761705359">07 61 70 53 59</a> · <a href="mailto:atelier.na@outlook.fr">atelier.na@outlook.fr</a><br><a href="https://www.atelier-na.fr/">atelier-na.fr</a></div></div></div><div class=qr>{svg}Scannez pour ouvrir la démo</div>{foot()}</div>')
 o=[re.sub(r'« ([^»]*?) »','«\u00a0\\1\u00a0»',x).replace(' ?','\u00a0?').replace('<i>à ','<i>à\u00a0').replace(' :','\u00a0:') for x in o]
 open(f'{k}.html','w').write(f'<!DOCTYPE html><html lang=fr><meta charset=utf-8><title>Proposition de site · {s["name"]}</title><link rel=stylesheet href="https://fonts.googleapis.com/css2?{s["gf"].replace("&","&amp;")}&amp;display=swap"><style>{CSS%s}</style>'+''.join(o))
 open('names.txt','a' if k!='riz-djondjon' else 'w').write(f'{k} {s["file"]}\n')
