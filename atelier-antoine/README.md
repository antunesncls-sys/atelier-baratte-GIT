# L'Atelier d'Antoine · proposition de site

Maquette de site pour L'Atelier d'Antoine, cordonnier bottier au 75 rue de Miromesnil (Paris 8e).
Site statique (HTML, CSS, JavaScript sans dépendance) : ouvrir `index.html`.

## Modifier le contenu
Tout le contenu (téléphone, horaires, prestations, étapes, histoire, presse, métro) est dans
`assets/js/config.js`. Les points marqués « ⚠ À VALIDER » sont à confirmer avec Antoine.

## Formulaire de devis
- Renseigner `formEndpoint` (Formspree ou équivalent) pour recevoir les demandes avec la photo jointe ;
- sinon renseigner `email` : le formulaire ouvre la messagerie du client avec la demande pré-remplie.

## Avant le lancement
- Retirer le bandeau « Maquette », la balise `robots noindex` et l'en-tête `X-Robots-Tag` de `netlify.toml`.
- Ajouter de vraies photos de l'atelier et des réalisations.
- Compléter les mentions légales.
