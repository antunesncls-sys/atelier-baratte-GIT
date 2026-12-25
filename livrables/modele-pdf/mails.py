import os,re,sys
from email.message import EmailMessage
from email.policy import SMTP
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
SIG="Bien cordialement,\n\nNicolas Antunes\nAtelier NA · Création de sites internet\n07 61 70 53 59 · atelier.na@outlook.fr\n"
P="1 950 €"
riz=f"""Bonjour [PRÉNOM],

J'ai eu grand plaisir à vous accompagner pour votre déclaration préalable. En travaillant sur ce dossier, je me suis dit que Riz Djondjon mériterait aussi une vitrine en ligne à la hauteur de sa cuisine et de son accueil.

Avec Atelier NA, je crée des sites internet pour les artisans, les commerçants et les restaurants. Je vous ai donc préparé une maquette, à vos couleurs et avec votre logo :
https://riz-djondjon-maquette.netlify.app

Vous trouverez aussi la présentation en PDF en pièce jointe.

Ce que ce site vous apporte :
- La réservation en un clic : votre module actuel s'ouvre directement sur le site.
- La commande en ligne : des boutons Uber Eats bien visibles, sur l'accueil comme sur la carte.
- Vos événements mis en avant : un agenda pour annoncer vos soirées et vos brunchs.
- Vos infos pratiques toujours sous la main : horaires, « Ouvert » ou « Fermé » en direct, plan d'accès, téléphone.
- Un site pensé pour le mobile, là où vos clients vous cherchent.

Ma proposition : 1 950 € au forfait.
- Le site sur mesure, avec votre carte, vos formules et vos événements.
- Les liens vers la réservation, Uber Eats, Instagram et Facebook.
- Un formulaire de contact pour les groupes, les privatisations et le traiteur.
- Le référencement local de base sur Google.
- La mise en ligne sur votre nom de domaine.
- Une séance pour vous montrer comment modifier la carte et les événements.

Le règlement se fait en deux fois : 780 € à la commande et 1 170 € à la mise en ligne. Le nom de domaine coûte environ 15 € par an.

La carte, les prix et les événements de la maquette sont des exemples : je les remplacerai par les vôtres.

Auriez-vous quinze minutes pour que je vous la montre au restaurant ? Quel moment vous arrangerait ?

"""
cdp=f"""Bonjour Monsieur Martins,

Je suis Nicolas, d'Atelier NA, un studio de création de sites internet pour les artisans, les commerçants et les restaurants.

En visitant cdp-paris.fr, j'ai relevé quelques points qui peuvent freiner vos clients :
- vos horaires d'ouverture n'y figurent pas ;
- des éléments du modèle d'origine sont restés en ligne : du faux texte latin, une adresse à New York, des menus « Shop » et « Cart » ;
- la page d'accueil est surtout en portugais, alors que beaucoup de vos clients cherchent en français.

Je me suis donc permis de vous préparer une maquette, sans engagement :
https://cdp-paris-maquette.netlify.app

Vous trouverez aussi la présentation en PDF en pièce jointe.

Ce que ce site vous apporte :
- Vos deux adresses, CDP Lazare et Churrasqueira do Povo, chacune avec son statut « Ouvert » ou « Fermé » en direct.
- Votre carte classée par onglets, avec vos prix.
- La réservation TheFork de chaque restaurant, en un clic.
- Un formulaire pour les groupes, les privatisations et les planches.
- Une version mobile pour réserver, appeler ou venir en un geste.

Ma proposition : {P} au forfait.
- Le site sur mesure pour vos deux restaurants, adapté au mobile.
- Les liens vers TheFork, Deliveroo et vos deux comptes Instagram.
- Le référencement local de base sur Google.
- La mise en ligne et les mentions légales.

Le règlement se fait en deux fois : 780 € à la commande et 1 170 € à la mise en ligne. Le nom de domaine coûte environ 15 € par an.

Dans la maquette, les horaires et certains contenus sont des exemples, à confirmer avec vous.

Je peux passer au restaurant pour vous la présenter en quinze minutes. Quel moment vous arrangerait ?

"""
naco=f"""Bonjour,

Je suis Nicolas, d'Atelier NA, un studio de création de sites internet pour les artisans, les commerçants et les restaurants.

J'ai découvert Ô Naco sur Instagram, et félicitations pour votre ouverture au Perreux. Aujourd'hui, un client qui vous cherche en dehors d'Instagram trouve difficilement votre carte, vos horaires ou un moyen de réserver.

Je me suis donc permis de vous préparer une maquette, sans engagement, avec votre logo et vos couleurs :
https://onaco-maquette.netlify.app

Vous trouverez aussi la présentation en PDF en pièce jointe.

Ce que ce site vous apporte :
- La réservation par SMS ou WhatsApp : le client remplit le formulaire et le message arrive tout prêt sur votre téléphone.
- Vos horaires en direct : « Ouvert » ou « Fermé » selon l'heure, y compris jusqu'à 2h le vendredi et le samedi.
- Votre carte en onglets, avec la formule du midi.
- Vos soirées du week-end mises en avant, avec un agenda.
- Un site pensé pour le mobile, là où vos clients vous cherchent.

Ma proposition : {P} au forfait.
- Le site sur mesure, adapté au mobile, avec votre carte et vos photos.
- Les liens vers Instagram, WhatsApp et le plan d'accès.
- Le référencement local de base, pour bien apparaître quand on cherche un restaurant portugais au Perreux.
- La mise en ligne et les mentions légales.

Le règlement se fait en deux fois : 780 € à la commande et 1 170 € à la mise en ligne. Le nom de domaine coûte environ 15 € par an.

Dans la maquette, la carte, les prix et les soirées sont des exemples : je les remplacerai par les vôtres.

Je peux passer au restaurant pour vous la montrer en quinze minutes. Quel moment vous arrangerait ?

"""
def old(f):
    t=open('Mails-Atelier-Antoine/'+f,encoding='utf-8').read()
    s,b=t.split('\n',1); s=s.replace('Objet : ','')
    b=b.strip()+'\n'
    b=b.replace("Je suis [Ton prénom], fondateur d'Atelier NA","Je suis Nicolas, d'Atelier NA").replace("j'ai été frappé par le décalage entre la qualité de votre travail et votre présence en ligne","le décalage entre la qualité de votre travail et votre présence en ligne m'a sauté aux yeux")
    b=re.sub(r"\[Ton prénom( Nom)?\]","Nicolas Antunes",b).replace('[Ton téléphone]','07 61 70 53 59 · atelier.na@outlook.fr')
    b=b.replace('1 650 €','1 950 €').replace('660 € à la commande et 990 €','780 € à la commande et 1 170 €')
    assert '[Ton' not in b
    return s,b
A='Atelier-NA-Antoine-'
mails=[("1-Riz-Djondjon","rizdjondjon@gmail.com","Une proposition de site internet pour Riz Djondjon",riz+SIG,"Proposition-site-Riz-Djondjon.pdf"),
("2-CDP-Paris","contact@cdp-paris.fr","Une proposition de nouveau site pour CDP Lazare et Churrasqueira do Povo",cdp+SIG,"Proposition-site-CDP-Paris.pdf"),
("3-O-Naco","","Une proposition de site pour Ô Naco (maquette à voir)",naco+SIG,"Proposition-site-O-Naco.pdf"),
("4-Atelier-Antoine","atelier.dantoine@gmail.com",*old(A+'1-Premier-contact.txt'),"Proposition-site-Atelier-Antoine.pdf"),
("4b-Atelier-Antoine-relance","atelier.dantoine@gmail.com",*old(A+'2-Relance.txt'),None),
("4c-Atelier-Antoine-dernier-message","atelier.dantoine@gmail.com",*old(A+'3-Dernier-message.txt'),None)]
allt="# Mails Atelier NA\n"
for n,to,s,b,att in mails:
    b=b.replace("- Des ajustements jusqu'à ce que le site vous plaise.","- Deux séries de retouches comprises.")
    if 'Ma proposition' in b:
        if 'retouches' not in b:
            b,k=re.subn(r"(Ma proposition[^\n]*\n(?:- [^\n]*\n)+)",r"\1- Deux séries de retouches comprises.\n",b,count=1); assert k
        opt="textes" if "cordonnier" in b else "carte"
        b,k=re.subn(r"(Le règlement se fait en deux fois[^\n]*\n)",r"\1\nEn option, je peux aussi m'occuper des mises à jour du site (%s, horaires, photos) pour 39 € HT par mois.\n"%opt,b,count=1); assert k
    b=re.sub(r"(1 950|780|1 170) €(?! HT)", r"\1 € HT", b)
    if att and 'en pièce jointe' not in b:
        b,k=re.subn(r'(https://\S+netlify\.app\S*\n)',r'\1\nVous trouverez aussi la présentation en PDF en pièce jointe.\n',b,count=1); assert k
    m=EmailMessage(policy=SMTP); m['Subject']=s
    if to: m['To']=to
    m['X-Unsent']='1'; m.set_content(b)
    if att: m.add_attachment(open(att,'rb').read(),maintype='application',subtype='pdf',filename=att)
    open(f'{out}/{n}.eml','wb').write(m.as_bytes())
    allt+=f"\n---\n\n## {n}\n\n**À :** {to or '[ADRESSE]'}  \n**Objet :** {s}\n\n{b}"
open(f'{out}/Tous-les-mails.md','w',encoding='utf-8').write(allt)
