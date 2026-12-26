import re,qrcode,qrcode.image.svg
src=open('/home/claude/repo/livrables/modele-pdf/gen.py').read();src=src[src.index("CSS='''"):]
F='/tmp/w3/site/f/'
S={'latelier-de-charlotte':dict(name='L’Atelier de Charlotte',file='L-Atelier-de-Charlotte',font='Pochoir',body='Familjen',gf='',noi=1,dark='#17120f',cream='#f6f1f0',ink='#17120f',acc='#e8852c',acc2='#d92a63',
 sub="Un site pour montrer vos réalisations, recevoir des demandes avec photos et être trouvée quand on cherche un tapissier près de Joinville.",
 title="Vos tissus, <i>vos chiffres</i>",intro="Vos chiffres au pochoir, vos couleurs, vos tissus et vos photos. Tout vient de chez vous.",
 cards=[('Un fauteuil à habiller',"Le visiteur choisit parmi six de vos tissus, la page change de couleur."),('Avant, à nu, rhabillé',"Le canapé Ploum se transforme quand on fait défiler."),('Sortis de l’atelier',"Dix réalisations, avec le tissu et la finition."),('Clous ou passepoil',"Huit couleurs de votre nuancier, à essayer sur la page."),('Une demande bien faite',"Le client coche, le SMS ou le mail s’écrit, il ajoute ses photos."),('Lisible par les IA',"Services, zone, prix et avis écrits pour Google, ChatGPT et Perplexity.")],
 sc=[('hero','Accueil','Un fauteuil <i>à habiller</i>',["Six tissus photographiés par vous","Les clous se posent un à un","Votre téléphone dès la première page"]),
 ('nu','Avant et après','Le Ploum <i>se rhabille</i>',["Vos trois photos, dans l’ordre du chantier","Avant, à nu, puis rhabillé","À refaire avec d’autres sièges"]),
 ('mur','Réalisations','Sortis <i>de l’atelier</i>',["Vos photos, en grand","Le tissu et la finition de chacun","Facile à compléter"]),
 ('avis','Avis','Cinquante-cinq <i>avis</i>',["Tous à cinq étoiles sur Google","De vraies phrases de vos clients","Le lien vers tous les avis"]),
 ('dem','Demande','Montrez <i>votre siège</i>',["Trois questions, sans compte à créer","Le message s’écrit tout seul","Il part par SMS ou par mail"]),
 ('volt','Fauteuil Voltaire','Une page <i>pour le Voltaire</i>',["Écrite pour « réfection fauteuil Voltaire »","Les étapes, le prix, les avis","Une autre page pour les canapés"])],
 mob=[('hero','Accueil'),('nu','Avant et après'),('dem','Demande')],
 need=[('Vos photos','Vos derniers sièges, avant et après, en grand format.'),('Vous à l’atelier','Un portrait et vos mains au travail.'),('Vos prix','La fourchette de 100 à 2 000 €, à confirmer.'),('Vos conditions','Rendez-vous, délais, enlèvement et livraison.'),('Nom de domaine','Une adresse à votre nom, à choisir ensemble selon ce qui est libre.'),('Mentions légales','La raison sociale et le SIRET.')])}
src=re.sub(r'<link rel=stylesheet href=.*?><style>',f'<style>@font-face{{{{font-family:Pochoir;src:url({F}pochoir.woff2)}}}}@font-face{{{{font-family:Familjen;src:url({F}familjen.woff2);font-weight:400 700}}}}',src)
src=src.replace('border-radius:14px','border-radius:0').replace("k!='riz-djondjon'","False")
src=src.replace('background:#fffdf9','background:#eeebec')
exec(src)
