# Maquettes de prospection Atelier NA

- `moteur/sites.py` : contenu et direction artistique de chaque commerce. `python3 moteur/moteur.py [slug]` génère un dossier statique par commerce.
- `pdf_data.py` : textes des PDF. `node pdf.js captures`, puis `python3 moteur/moteur.py`, `python3 pdf.py` et `node pdf.js pdf` (sorties dans `.pdf/out/`). Il faut Playwright et le module Python `qrcode`.
- Chaque dossier se publie tel quel sur le site Netlify `<slug>-maquette`.

Chaque maquette contient : titre et description Google, un seul H1, des H2 descriptifs, FAQ, données structurées (commerce, horaires, prestations, questions), Open Graph, `sitemap.xml`, `robots.txt`, `llms.txt`, polices hébergées sur place, textes alternatifs.

Au lancement officiel d'un site : retirer le bandeau « Maquette », la balise `noindex`, l'en-tête `X-Robots-Tag` de `netlify.toml`, remplacer l'adresse Netlify par le vrai domaine et compléter les mentions légales.
