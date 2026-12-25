# CDP Paris · proposition de refonte du site

Site vitrine statique (HTML, CSS et JavaScript, sans dépendance) pour les deux restaurants portugais d'Alfredo Martins :
**CDP Lazare** (43 rue Saint-Lazare, Paris 9e) et **Churrasqueira do Povo** (7 rue Curton, Clichy).

## Ouvrir le site
Double-cliquer sur `index.html`, ou servir le dossier : `python3 -m http.server`.

## Ce que contient la maquette
- Accueil immersif : titre animé lettre par lettre, photos en arches, azulejos dessinés en SVG, statut ouvert/fermé en direct pour chaque adresse
- La maison : Alfredo Martins, valeurs, chiffres clés
- Nos adresses : deux fiches complètes (réserver, appeler, itinéraire, Instagram, métro)
- La carte : onglets Petiscos, Poissons, Viandes, Desserts, Enfants, avec les prix du site actuel
- L'huile d'olive Quinta dos Talhos (vente à emporter)
- Rendez-vous : suggestions du jour, afterwork, planches pour évènements, privatisation
- Instagram (les deux comptes), avis clients, horaires et plan Google Maps chargé à la demande
- Réservation : les widgets TheFork des deux restaurants, dans une fenêtre avec choix de l'adresse
- Formulaire groupes / privatisation / planches (Formspree ou mailto)
- Barre d'actions mobile : Réserver, Appeler, Y aller, Livraison (Deliveroo)
- SEO : balises meta, Open Graph, données structurées Restaurant pour les deux adresses

## Personnaliser
Tout le contenu modifiable est dans `assets/js/config.js` : adresses, téléphones, horaires, carte, rendez-vous, avis, liens.

À valider avec le restaurant avant la mise en ligne (marqué « ⚠ À VALIDER ») :
- les **horaires** (absents du site actuel, ceux de la maquette sont des exemples)
- le lien direct **Deliveroo**
- les rendez-vous (afterwork, etc.) et les avis
- les mentions légales (`mentions-legales.html`)
- l'URL Formspree du formulaire (`formEndpoint`)

## Avant le lancement officiel
Retirer le bandeau « Maquette », la balise `<meta name="robots" content="noindex, nofollow">` et l'en-tête `X-Robots-Tag` de `netlify.toml`.
