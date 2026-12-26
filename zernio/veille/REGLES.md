# Veille d'actualité quotidienne (depuis le 26/12/2026)

Chaque matin, une veille de l'actualité en France qui touche un propriétaire avec un projet : urbanisme et permis de
construire, logement, rénovation et aides (MaPrimeRénov', DPE), fiscalité des travaux (taxe d'aménagement), règles
de construction, Île-de-France (PLU, Grand Paris). S'il y a une information solide, elle devient le post « ACTU » du jour.

## Règles

1. **Une actu par jour au plus.** Rien de solide : pas de post, on le note dans `journal.json`.
2. **Vérification.** Le fait est confirmé par au moins deux sources indépendantes, dont une officielle ou institutionnelle :
   Journal officiel / Légifrance (numéro et date du texte), service-public, ministère, Anah, ANIL, vie-publique,
   Banque des Territoires (Localtis), notaires. Légifrance refuse la lecture automatique (403) : on cite le numéro,
   la date du texte et l'article, lus dans les sources qui le reprennent mot pour mot.
3. **Jamais** un projet de loi ou une annonce présentés comme une règle en vigueur ; jamais de chiffre quand les sources
   divergent ; pas de politique, pas d'opinion, pas de fait divers, pas de promesse.
4. **La source est écrite** sur la dernière image et dans la légende (texte, numéro, date).
5. **Format.** Carrousel clair (`make-editorial.cjs`), `"label": "ACTU"`, 3 à 5 images : ce qui change, pour qui et quand,
   ce qu'il faut préparer. Ici l'information est donnée (ce n'est pas un teaser) ; appel : « Écrivez « ACTU » en DM »
   (« en commentaire » sur TikTok). Le mot ACTU est dans les réponses automatiques.
6. **Fichiers.** `visuels/editorial/actu-MM-JJ-sujet.json`, `posts/actu-MM-JJ-sujet.json` avec `"heureFixe": true`,
   `"noSeo": true` (ligne mot-clé et 5 hashtags écrits dans la légende), `_sources`, musique TikTok par `nextMusic`.
7. **Heure.** 18 h 30, sauf le jeudi 20 h 30 et le vendredi 12 h 30 (pour ne pas tomber sur le post ou la vidéo du jour).
8. **Journal.** `journal.json` : chaque sujet vu, son état (`publié`, `à vérifier`, `écarté`), ses sources. Un sujet publié
   n'est pas repris.
