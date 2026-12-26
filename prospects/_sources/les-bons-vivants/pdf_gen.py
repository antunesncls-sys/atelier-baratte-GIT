import re,qrcode,qrcode.image.svg
src=open('/home/claude/repo/livrables/modele-pdf/gen.py').read();src=src[src.index("CSS='''"):]
F='/tmp/w2/site/fonts/'
S={'les-bons-vivants':dict(name='Les Bons Vivants',file='Les-Bons-Vivants',font='Rufina',body='Urban',gf='',noi=1,dark='#0c0a09',cream='#f2e6cf',ink='#1c110c',acc='#f0cc72',acc2='#8a431c',
 sub="Un site pour montrer votre carte à jour, faire sonner le téléphone et être trouvé quand on cherche un restaurant ou un bar à vins à Saint-Maur.",
 title="Votre maison, <i>le soir</i>",intro="Le dessin de votre façade, votre logo, vos photos et votre ardoise. Tout vient de chez vous.",
 cards=[('La façade s’allume',"Votre dessin se trace à l’écran, puis les fenêtres et l’enseigne s’éclairent."),('Le rideau s’ouvre',"Vos rideaux rouille s’écartent sur la table dressée."),('Votre carte complète',"Entrées, plats et desserts de votre ardoise, lisibles sur téléphone."),('Les vins par format',"Au verre, en 50 cl ou en bouteille : les prix suivent le choix."),('Appel en un geste',"Le bouton de réservation reste visible sur téléphone."),('Lisible par les IA',"Adresse, horaires, carte et vins écrits pour Google, ChatGPT et Perplexity.")],
 sc=[('hero','Accueil','Votre façade <i>s’allume</i>',["Votre dessin, tracé en direct","Ouvert ou fermé, selon l’heure","Réserver dès la première page"]),
 ('salle','La salle','Le rideau <i>s’ouvre</i>',["Vos rideaux, votre table, vos verres","Vos mots de bienvenue","D’autres photos à ajouter avec vous"]),
 ('carte','La carte','Une carte <i>qui se déplie</i>',["Tous les plats de votre ardoise","Prix de novembre, à vérifier avec vous","Facile à mettre à jour"]),
 ('vins','Les vins','Au verre <i>ou en bouteille</i>',["Le verre, la carafe ou la bouteille se remplit","Seuls les vins servis à ce format restent","Rouges et bulles à compléter"]),
 ('bar','Bar à vins','Une page <i>pour les vins</i>',["Écrite pour « bar à vins Saint-Maur »","Prix au verre et à la bouteille","Quoi manger avec un verre"]),
 ('venir','Venir','Avenue du Bac, <i>à l’angle</i>',["Horaires, avec le jour en cours","Itinéraire en un clic","Une page pour privatiser la salle"])],
 mob=[('hero','Accueil'),('carte','La carte'),('vins','Les vins')],
 need=[('La carte','Les plats et les prix du moment, midi compris.'),('Les vins',"Les rouges, les bulles et les prix au verre."),('Vos photos',"La salle, les assiettes et l’équipe, en grand format."),('Vos infos',"L’heure de fin le vendredi soir, la terrasse, les conditions de privatisation."),('Nom de domaine','Une adresse à votre nom, à choisir ensemble selon ce qui est libre.'),('Mentions légales','La raison sociale et le SIRET.')])}
src=re.sub(r'<link rel=stylesheet href=.*?><style>',f'<style>@font-face{{{{font-family:Rufina;src:url({F}rufina.woff2)}}}}@font-face{{{{font-family:Urban;src:url({F}urbanist.woff2);font-weight:300 800}}}}',src)
src=src.replace('border-radius:14px','border-radius:0').replace('.btn{{','.btn{{').replace("k!='riz-djondjon'","False")
src=src.replace('background:#fffdf9','background:#f3ebdb')
exec(src)
