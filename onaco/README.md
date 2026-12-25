# O Naco · proposition de site

Site vitrine statique (HTML, CSS et JavaScript, sans dépendance) pour **O Naco**, restaurant de spécialités portugaises au Perreux-sur-Marne.

## Ouvrir le site
Double-cliquer sur `index.html`, ou servir le dossier : `python3 -m http.server`.

## Contenu
- Accueil : titre animé, logo dans une assiette d'azulejos, statut ouvert/fermé en direct (y compris après minuit le week-end)
- La maison : le midi, le soir, tard le week-end
- La carte en onglets avec icônes (petiscos, grillades, poissons, desserts, bar) et la formule du midi
- Soirées : compte à rebours jusqu'à la prochaine soirée tardive, agenda
- Instagram : cartes vers les vraies publications, lien vers le compte
- Avis, horaires détaillés, plan Google Maps chargé à la demande
- Réservation : formulaire qui envoie la demande par **SMS ou WhatsApp** au restaurant, avec alerte si le jour choisi est fermé
- Barre d'actions mobile : Réserver, Appeler, Y aller, La carte

## Ce qui vient du vrai compte Instagram (@onaco_restaurant)
Logo, téléphone (06 58 50 70 54), horaires (mar–dim 12h–16h et 19h–minuit, ven & sam jusqu'à 2h), « avec ou sans réservation », brochette de bœuf et mojitos.

## À valider avec le restaurant (marqué « ⚠ À VALIDER » dans `assets/js/config.js`)
- **l'adresse exacte**
- la carte et tous les prix (exemples), la formule du midi
- les soirées de l'agenda
- que le numéro est bien sur WhatsApp
- des **photos** des plats et de la salle (la maquette n'en contient pas)
- les mentions légales (`mentions-legales.html`)

## Avant le lancement officiel
Retirer le bandeau « Maquette », la balise `noindex` et l'en-tête `X-Robots-Tag` de `netlify.toml`.
