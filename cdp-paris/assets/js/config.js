/* =====================================================================
   CDP PARIS — contenu éditable
   Tout ce qui change souvent (adresses, horaires, carte, liens) est ici.
   Les éléments marqués « ⚠ À VALIDER » sont des exemples à confirmer
   avec le restaurant avant la mise en ligne.
   ===================================================================== */
window.CDP_CONFIG = {
  brand: "CDP Paris",
  chef: "Alfredo Martins",
  email: "contact@cdp-paris.fr",

  /* Formulaire de contact : coller ici l'URL Formspree (https://formspree.io/f/xxxx).
     Laissé vide, le formulaire ouvre la messagerie du visiteur (mailto). */
  formEndpoint: "",

  links: {
    instagramLazare: "https://www.instagram.com/cdp.paris/",
    instagramClichy: "https://www.instagram.com/cdp.paris.clichy/",
    facebookLazare: "https://www.facebook.com/cdpparis",
    facebookClichy: "https://www.facebook.com/Churrasqueira-do-Povo-699855916717508/",
    twitter: "https://twitter.com/cdp_paris",
    // ⚠ À VALIDER : lien direct de la page Deliveroo du restaurant
    deliveroo: "https://deliveroo.fr/fr/restaurants/paris?query=CDP",
    vins: "https://cdp-paris.fr/nossa-carta-dos-vinhos-em-nossos-restaurantes-portugueses-cdp",
    boissons: "https://cdp-paris.fr/nossa-carta-das-bebidas-agua-cocktail-aguardente-beirao-gin-rhum",
  },

  /* Les deux restaurants. Les widgets TheFork sont ceux du site actuel. */
  venues: [
    {
      id: "lazare",
      name: "CDP Lazare",
      sub: "Paris 9e",
      address: "43 rue Saint-Lazare",
      city: "75009 Paris",
      phone: "+33 1 48 74 32 94",
      metro: [
        { line: "12", color: "#007852", station: "Trinité – d'Estienne d'Orves" },
        { line: "12", color: "#007852", station: "Notre-Dame-de-Lorette" },
      ],
      reservation: "https://widget.thefork.com/fr/5df96b60-fb91-489a-874f-3f49aab90dd0",
      instagram: "https://www.instagram.com/cdp.paris/",
      facebook: "https://www.facebook.com/cdpparis",
      maps: "https://www.google.com/maps/search/?api=1&query=CDP+43+rue+Saint-Lazare+75009+Paris",
      embed: "https://www.google.com/maps?q=43+rue+Saint-Lazare,+75009+Paris&output=embed",
      mood: "Le comptoir du 9e : petiscos, planches et vins du Portugal entre deux rendez-vous.",
      // ⚠ À VALIDER : horaires absents du site actuel (exemple)
      hours: {
        0: [],
        1: [["12:00", "14:30"], ["19:00", "22:30"]],
        2: [["12:00", "14:30"], ["19:00", "22:30"]],
        3: [["12:00", "14:30"], ["19:00", "22:30"]],
        4: [["12:00", "14:30"], ["19:00", "22:30"]],
        5: [["12:00", "14:30"], ["19:00", "23:00"]],
        6: [["19:00", "23:00"]],
      },
    },
    {
      id: "clichy",
      name: "Churrasqueira do Povo",
      sub: "Clichy",
      address: "7 rue Curton",
      city: "92110 Clichy",
      phone: "+33 1 47 56 13 03",
      metro: [
        { line: "13", color: "#6ec4e8", station: "Porte de Clichy" },
        { line: "C", color: "#f3d311", station: "RER C · Porte de Clichy", rer: true },
        { line: "13", color: "#6ec4e8", station: "Mairie de Clichy" },
      ],
      reservation: "https://widget.thefork.com/fr/bb9b2f1a-b210-4803-b4c8-a0e1364c2f8f",
      instagram: "https://www.instagram.com/cdp.paris.clichy/",
      facebook: "https://www.facebook.com/Churrasqueira-do-Povo-699855916717508/",
      maps: "https://www.google.com/maps/search/?api=1&query=Churrasqueira+do+Povo+7+rue+Curton+92110+Clichy",
      embed: "https://www.google.com/maps?q=7+rue+Curton,+92110+Clichy&output=embed",
      mood: "La churrasqueira : braises, frango do campo, picanha et grandes tablées.",
      // ⚠ À VALIDER : horaires absents du site actuel (exemple)
      hours: {
        0: [["12:00", "15:00"]],
        1: [],
        2: [["12:00", "14:30"], ["19:00", "22:30"]],
        3: [["12:00", "14:30"], ["19:00", "22:30"]],
        4: [["12:00", "14:30"], ["19:00", "22:30"]],
        5: [["12:00", "14:30"], ["19:00", "23:00"]],
        6: [["12:00", "15:00"], ["19:00", "23:00"]],
      },
    },
  ],

  /* La carte : intitulés et prix repris du site actuel (page « Nosso menu »). */
  menu: [
    {
      id: "petiscos",
      label: "Petiscos",
      intro: "Les tapas à la portugaise, à partager à l'apéritif ou en entrée.",
      items: [
        { name: "Amêijoas à Bulhão Pato", desc: "Palourdes, ail, coriandre, huile d'olive", price: "12,00", tag: "Signature" },
        { name: "Polvo salteado", desc: "Poulpe sauté", price: "12,00" },
        { name: "Chouriço assado", desc: "Chorizo grillé · flambé à l'aguardente : 10,50 €", price: "8,00" },
        { name: "Moelas à portuguesa", desc: "Gésiers mijotés à la portugaise", price: "8,50" },
        { name: "Gambas à moda do chef", desc: "Gambas façon chef", price: "12,50" },
        { name: "Rissóis", desc: "Cochon de lait, viande ou morue 8,00 € · crevette 8,50 € · le mix de 4 : 10,00 €", price: "8,00" },
        { name: "Seleção de charcutaria", desc: "Pour une personne · à partager : 17,00 €", price: "12,50" },
        { name: "Grande seleção charcutaria e queijos", desc: "La grande planche à partager", price: "22,00", tag: "À partager" },
        { name: "Pata Negra Bellota", desc: "~40 g · avec légumes et fromage de brebis (~80 g) : 25,00 €", price: "14,00" },
        { name: "Salada da casa", desc: "La salade de la maison", price: "14,00" },
      ],
    },
    {
      id: "peixes",
      label: "Poissons",
      intro: "La morue sous toutes ses formes, le poulpe et les gambas.",
      items: [
        { name: "Bacalhau à Brás", desc: "Morue effilochée, pommes paille, œuf, olives", price: "23,00", tag: "Incontournable" },
        { name: "Bacalhau à lagareiro", desc: "Morue grillée, huile d'olive, batata a murro", price: "29,00" },
        { name: "Bacalhau frito à moda do chef", desc: "Morue frite façon chef", price: "29,00" },
        { name: "Espetada de polvo", desc: "Brochette de poulpe grillée, chouriço, batata a murro", price: "25,00" },
        { name: "Feijoada de polvo", desc: "Poulpe mijoté aux haricots, riz", price: "18,50" },
        { name: "Gambas à moda do chef", desc: "Riz et légumes", price: "25,00" },
      ],
    },
    {
      id: "carnes",
      label: "Viandes",
      intro: "Origine France et UE, grillées à la braise. Accompagnement au choix : riz, frites, légumes grillés ou sautés, salade.",
      items: [
        { name: "Frango do campo de churrasco", desc: "Poulet fermier à la braise", price: "14,50", tag: "Churrasqueira" },
        { name: "Grelhada mista", desc: "Poulet, poitrine, travers", price: "15,50" },
        { name: "Picanha", desc: "La pièce reine du churrasco", price: "19,50" },
        { name: "Bife à portuguesa", desc: "~300 g, presunto, œuf à cheval", price: "25,00" },
        { name: "Acém redondo grelhado", desc: "Pièce de bœuf grillée", price: "27,00" },
        { name: "Costela de vaca", desc: "Côte de bœuf", price: "32,00" },
        { name: "Pluma de porco ibérico", desc: "Pluma de porc ibérique", price: "32,00" },
        { name: "Entrecosto grelhado", desc: "Travers de porc grillés", price: "15,50" },
      ],
    },
    {
      id: "sobremesas",
      label: "Desserts",
      intro: "Pour finir en douceur, avec un café ou un verre de porto.",
      items: [
        { name: "Pastel de nata", desc: "L'unité · les deux : 6,50 €", price: "3,50", tag: "Culte" },
        { name: "Doce de bolacha", desc: "Le dessert aux biscuits", price: "8,00" },
        { name: "Mousse de chocolate", desc: "", price: "7,50" },
        { name: "Tiramisu speculoos", desc: "Au beurre de speculoos", price: "7,50" },
        { name: "Crème brûlée", desc: "", price: "7,50" },
        { name: "Creme caramelo e coco", desc: "Crème caramel coco", price: "7,50" },
        { name: "Crumble de maçã", desc: "Crumble aux pommes", price: "8,50" },
        { name: "Café gourmet", desc: "", price: "9,50" },
      ],
    },
    {
      id: "criancas",
      label: "Enfants",
      intro: "Pour les moins de 10 ans.",
      items: [
        { name: "Menu criança", desc: "Steak haché à cheval ou poulet fermier grillé", price: "10,00" },
      ],
    },
  ],

  /* Rendez-vous. ⚠ À VALIDER avec le restaurant */
  moments: [
    { kicker: "Tous les jours", title: "Sugestões do dia", text: "Les suggestions du jour, à l'ardoise de chaque adresse.", cta: "Appeler", action: "call" },
    { kicker: "Après le bureau", title: "Afterwork", text: "Planches, petiscos et gin tonic à partager après le bureau.", cta: "Réserver", action: "reserve" },
    { kicker: "Sur commande", title: "Planches pour vos évènements", text: "Charcuterie et fromages du Portugal, pour tous vos évènements.", cta: "Demander un devis", action: "contact" },
    { kicker: "Groupes", title: "Privatisation", text: "Anniversaires, repas d'équipe, grandes tablées : on s'occupe de tout.", cta: "Nous écrire", action: "contact" },
  ],

  /* Avis repris du site actuel (traduits du portugais). ⚠ À VALIDER */
  reviews: [
    { text: "Vraiment très bonne cuisine lors de mes deux visites, aucune déception. La qualité et le goût sont au rendez-vous, et les prix sont excellents.", author: "Richard H." },
    { text: "De parfaites suggestions de vin rouge pour accompagner les plats.", author: "Client" },
    { text: "Entrez-y les yeux fermés !", author: "Vincent T." },
  ],
};
