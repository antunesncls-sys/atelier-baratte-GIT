/* =====================================================================
   L'ATELIER D'ANTOINE — contenu éditable
   Sources : fiche PagesJaunes (adresse, téléphone, horaires, SIRET),
   résultats de recherche sur le blog latelier-dantoine.com (histoire,
   savoir-faire, presse). Tout ce qui est marqué « ⚠ À VALIDER » est à
   confirmer avec Antoine avant la mise en ligne.
   ===================================================================== */
window.ATELIER_CONFIG = {
  name: "L'Atelier d'Antoine",
  trade: "Cordonnier · Bottier",
  address: "75 rue de Miromesnil",
  city: "75008 Paris",
  phone: "+33 1 42 93 21 29",
  // ⚠ À VALIDER : email de l'atelier
  email: "",
  // Formulaire de devis : coller ici l'URL Formspree (https://formspree.io/f/xxxx) pour recevoir les demandes et les photos
  formEndpoint: "",

  links: {
    blog: "https://www.latelier-dantoine.com/",
    // ⚠ À VALIDER : compte Instagram exact
    instagram: "https://www.instagram.com/",
    maps: "https://www.google.com/maps/search/?api=1&query=L%27Atelier+d%27Antoine+75+rue+de+Miromesnil+75008+Paris",
    mapsEmbed: "https://www.google.com/maps?q=75+rue+de+Miromesnil,+75008+Paris&output=embed",
  },

  // ⚠ À VALIDER : stations les plus proches
  metro: [
    { line: "9", color: "#b6bd00", station: "Miromesnil" },
    { line: "13", color: "#6ec4e8", station: "Miromesnil" },
    { line: "3", color: "#9a9940", station: "Europe / Villiers" },
  ],

  /* Horaires (PagesJaunes, mis à jour en décembre 2026) */
  hours: {
    0: [],
    1: [["08:30", "18:30"]],
    2: [["08:30", "18:30"]],
    3: [["08:30", "18:30"]],
    4: [["08:30", "18:30"]],
    5: [["08:30", "18:30"]],
    6: [["09:30", "13:00"]],
  },

  /* Savoir-faire. ⚠ À VALIDER : délais et tarifs (laissés « sur devis ») */
  services: [
    { id: "cousu", title: "Remontage entier cousu main", text: "La spécialité de l'atelier : la chaussure est entièrement démontée puis remontée à la main, trépointe et semelle cousues, comme à sa fabrication.", tag: "Spécialité" },
    { id: "ressemelage", title: "Ressemelage", text: "Semelles cuir ou gomme, patins, bouts ferrés : on redonne de l'assise et de la durée à vos chaussures préférées." },
    { id: "talons", title: "Talons", text: "Remplacement des talons et des bonbouts, remise en forme et rehausse, pour hommes comme pour femmes." },
    { id: "patine", title: "Patine & glaçage", text: "Patines à la main, nuances et dégradés, glaçage miroir des bouts : la finition qui fait la différence." },
    { id: "couleur", title: "Changement de couleur", text: "Teinture complète du cuir pour donner une seconde vie à une paire ou l'accorder à une tenue." },
    { id: "restauration", title: "Restauration", text: "Coutures, doublures, cuirs abîmés : les pièces les plus précieuses sont restaurées sur place, à la main, sans sous-traitance." },
  ],

  /* Les étapes du remontage cousu main */
  process: [
    { title: "Le diagnostic", text: "Antoine examine la paire avec vous, en boutique, et vous explique ce qui est possible." },
    { title: "Le démontage", text: "Semelle et trépointe usées sont décousues avec soin, la forme et la tige sont préservées." },
    { title: "La couture main", text: "Nouvelle trépointe et nouvelle semelle sont cousues à la main, point par point." },
    { title: "Les finitions", text: "Lisses, teinture des chants, cirage et glaçage : la paire repart comme neuve, ou presque." },
  ],

  /* Repères. ⚠ À VALIDER : formulations reprises du blog de l'atelier */
  story: [
    { year: "Avant 1985", text: "Apprentissage du métier en Espagne puis en Angleterre, berceau du cousu Goodyear." },
    { year: "1985", text: "Retour à Paris, où Antoine exerce son savoir-faire de cordonnier-bottier." },
    { year: "1996", text: "Reprise de l'atelier de la rue de Miromesnil, dans le 8e arrondissement." },
    { year: "2018", text: "L'atelier figure dans un guide de Paris après une visite d'Inès de la Fressange." },
  ],

  /* Presse. ⚠ À VALIDER : citations et liens exacts */
  press: ["Vogue", "GQ", "Guide d'Inès de la Fressange"],
};
