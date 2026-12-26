import re,qrcode,qrcode.image.svg
src=open('/home/claude/repo/livrables/modele-pdf/gen.py').read();src=src[src.index("CSS='''"):]
F='/tmp/w/site/fonts/'
S={'the-bakiry':dict(name='The Bakiry',file='The-Bakiry',font='Gowun',body='Hanken',gf='',noi=1,dark='#26120d',cream='#fcf8f4',ink='#26120d',acc='#e6d3c4',acc2='#6e5039',
 sub="Un site pour montrer vos pâtisseries en grand, faire venir du monde rue Étienne Marcel et recevoir des commandes de gâteaux.",
 title="Vos gâteaux <i>d’abord</i>",intro="Votre logo redessiné, vos photos Instagram et les couleurs de votre maison. Rien d’autre à l’écran.",
 cards=[('Commande par SMS',"Le client complète une phrase, le message arrive sur votre téléphone."),('Vos bûches de près',"La photo s'approche de chacune et ses couches apparaissent."),('Votre carte',"Boissons, toasts et pâtisseries, sans PDF à télécharger."),('Une page brunch',"« Brunch Montreuil » est cherché environ 590 fois par mois sur Google."),('Une page gâteaux',"Anniversaire, mariage, naissance : tout pour vous confier une date."),('Lisible par les IA',"Adresse, horaires et carte écrits pour Google, ChatGPT et Perplexity.")],
 sc=[('hero','Accueil','Votre logo <i>et vos gâteaux</i>',["Votre logo se dessine à l'ouverture","Une vraie photo de votre tartelette","Commander un gâteau dès la première page"]),
 ('buches','La saison','Trois bûches, <i>une par une</i>',["La photo s'approche quand on descend","Biscuit, crémeux et praliné apparaissent","À remplacer à chaque saison"]),
 ('carte','La carte','Au salon <i>ou à emporter</i>',["Chocolats, matcha, toasts et café","Compositions reprises de votre carte","Prix à ajouter avec vous"]),
 ('brunch','Brunch','Une page <i>pour le brunch</i>',["Vos quatre toasts briochés","Horaires du jour affichés","Les questions que posent vos clients"]),
 ('gateau','Commandes','Un gâteau <i>en un message</i>',["Occasion, nombre de parts et date","Envoi par SMS, relu par le client","Rien à installer pour vous"]),
 ('venir','Le salon','Venir <i>facilement</i>',["Horaires, avec le jour en cours","Itinéraire depuis Croix de Chavaux","Un vrai avis de vos clients"])],
 mob=[('hero','Accueil'),('buches','Les bûches'),('gateau','Commander')],
 need=[('La carte','Vos boissons, toasts et pâtisseries, avec les prix du salon.'),('Vos photos',"Les originaux de vos plus beaux gâteaux et du salon."),('Les commandes','Le délai à prévoir et le numéro qui reçoit les SMS.'),('Vos infos',"Terrasse, wifi, livraison : à confirmer avec vous."),('Nom de domaine','L’adresse du site, par exemple thebakiry.fr si elle est libre.'),('Mentions légales','La raison sociale et le SIRET.')])}
src=re.sub(r'<link rel=stylesheet href=.*?><style>',f'<style>@font-face{{{{font-family:Gowun;src:url({F}gowun.woff2)}}}}@font-face{{{{font-family:Hanken;src:url({F}hanken.woff2);font-weight:300 800}}}}',src)
src=src.replace('border-radius:14px','border-radius:0').replace('.btn{{','.btn{{').replace("k!='riz-djondjon'","False")
src=src.replace('background:#fffdf9','background:#f4e8de')
exec(src)
