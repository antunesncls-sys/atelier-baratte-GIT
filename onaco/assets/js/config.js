/* =====================================================================
   O NACO — contenu éditable
   Infos réelles reprises du profil Instagram @onaco_restaurant :
   téléphone, horaires, ville, « avec ou sans réservation ».
   Tout ce qui est marqué « ⚠ À VALIDER » est un exemple à confirmer.
   ===================================================================== */
window.ONACO_CONFIG = {
  name: "O Naco",
  tagline: "Spécialités portugaises",
  city: "Le Perreux-sur-Marne",
  // ⚠ À VALIDER : adresse exacte (absente de l'Instagram)
  address: "Adresse à préciser",
  postcode: "94170",
  phone: "+33 6 58 50 70 54",
  // ⚠ À VALIDER : email de contact
  email: "",

  links: {
    instagram: "https://www.instagram.com/onaco_restaurant/",
    whatsapp: "https://wa.me/33658507054",
    maps: "https://www.google.com/maps/search/?api=1&query=O+Naco+restaurant+Le+Perreux-sur-Marne",
    mapsEmbed: "https://www.google.com/maps?q=O+Naco+restaurant+Le+Perreux-sur-Marne&output=embed",
    // ⚠ À VALIDER : lien direct de la fiche Google pour laisser un avis
    avisGoogle: "https://www.google.com/maps/search/?api=1&query=O+Naco+restaurant+Le+Perreux-sur-Marne",
  },

  /* Horaires (Instagram) : mar–dim 12h–16h et 19h–minuit, ven & sam jusqu'à 2h.
     Une heure au-delà de 24:00 veut dire « après minuit » (26:00 = 2h du matin). */
  hours: {
    0: [["12:00", "16:00"], ["19:00", "24:00"]],
    1: [],
    2: [["12:00", "16:00"], ["19:00", "24:00"]],
    3: [["12:00", "16:00"], ["19:00", "24:00"]],
    4: [["12:00", "16:00"], ["19:00", "24:00"]],
    5: [["12:00", "16:00"], ["19:00", "26:00"]],
    6: [["12:00", "16:00"], ["19:00", "26:00"]],
  },

  /* ⚠ À VALIDER : formule du midi */
  formule: { price: "19", label: "Entrée · plat · dessert", note: "Le midi, du mardi au vendredi" },

  /* La carte. ⚠ À VALIDER : seuls la brochette de bœuf et les mojitos sont cités sur Instagram ;
     les autres plats et tous les prix sont des exemples. */
  menu: [
    {
      id: "petiscos", label: "Petiscos", icon: "petiscos",
      intro: "À partager, avec un verre, pour commencer.",
      items: [
        { name: "Chouriço assado", desc: "Chorizo flambé à table", price: "9" },
        { name: "Pastéis de bacalhau", desc: "Beignets de morue, la douzaine à partager : 14 €", price: "8" },
        { name: "Polvo à galega", desc: "Poulpe, paprika, huile d'olive", price: "13" },
        { name: "Amêijoas à Bulhão Pato", desc: "Palourdes, ail, coriandre", price: "13" },
        { name: "Tábua mista", desc: "Planche charcuterie et fromages portugais", price: "18", tag: "À partager" },
      ],
    },
    {
      id: "grelhados", label: "Grillades", icon: "grelhados",
      intro: "La braise, le sel, et c'est tout. Servies avec frites maison, riz ou salade.",
      items: [
        { name: "Naco na pedra", desc: "Le « naco » : pièce de bœuf à saisir soi-même sur pierre chaude", price: "24", tag: "La maison" },
        { name: "Espetada de vaca", desc: "Brochette de bœuf grillée", price: "19", tag: "Vu sur Insta" },
        { name: "Picanha", desc: "Grillée au gros sel", price: "21" },
        { name: "Bitoque", desc: "Steak, œuf à cheval, frites", price: "16" },
        { name: "Frango no churrasco", desc: "Demi-poulet grillé, piri-piri en option", price: "15" },
      ],
    },
    {
      id: "peixes", label: "Poissons", icon: "peixes",
      intro: "La morue en vedette, comme au pays.",
      items: [
        { name: "Bacalhau à Brás", desc: "Morue effilochée, pommes paille, œuf, olives", price: "19" },
        { name: "Bacalhau à lagareiro", desc: "Morue rôtie, huile d'olive, pommes de terre écrasées", price: "24" },
        { name: "Sardinhas assadas", desc: "Sardines grillées, salade de poivrons", price: "17" },
        { name: "Arroz de marisco", desc: "Riz aux fruits de mer, pour deux : 46 €", price: "24" },
      ],
    },
    {
      id: "doces", label: "Desserts", icon: "doces",
      intro: "Le moment le plus important.",
      items: [
        { name: "Pastel de nata", desc: "Tiède, cannelle et sucre glace", price: "3", tag: "Culte" },
        { name: "Baba de camelo", desc: "Mousse au lait concentré caramélisé", price: "7" },
        { name: "Arroz doce", desc: "Riz au lait à la cannelle", price: "7" },
        { name: "Bolo de bolacha", desc: "Gâteau aux biscuits et café", price: "7" },
      ],
    },
    {
      id: "bar", label: "Bar", icon: "bar",
      intro: "Cocktails, vinho verde et ginjinha, jusqu'à 2h le week-end.",
      items: [
        { name: "Mojito classique", desc: "Rhum, menthe fraîche, citron vert", price: "10", tag: "Vu sur Insta" },
        { name: "Mojito fruits rouges", desc: "La version gourmande", price: "11", tag: "Vu sur Insta" },
        { name: "Vinho verde", desc: "Le verre · la bouteille : 26 €", price: "6" },
        { name: "Sangria maison", desc: "Le pichet d'un litre", price: "24" },
        { name: "Ginjinha", desc: "Liqueur de griotte de Lisbonne", price: "5" },
        { name: "Super Bock / Sagres", desc: "Bière portugaise 33 cl", price: "5" },
      ],
    },
  ],

  /* Agenda. ⚠ À VALIDER : exemples de soirées */
  events: [
    { date: "2027-01-08", time: "21:00", title: "Soirée fado", text: "Voix et guitare portugaise, dîner aux chandelles." },
    { date: "2027-01-16", time: "20:00", title: "Noite dos petiscos", text: "Tapas à volonté et vinho verde jusqu'à 2h." },
    { date: "2027-01-24", time: "12:00", title: "Almoço de domingo", text: "Le grand déjeuner du dimanche, en famille." },
  ],

  /* Avis. Le premier est repris d'une publication Instagram ; ⚠ À VALIDER */
  reviews: [
    { text: "Une très belle découverte ! On s'est vraiment régalés : mojito classique et mojito aux fruits rouges pour commencer, puis une délicieuse brochette de bœuf.", author: "Vu sur Instagram" },
  ],

  /* Publications Instagram intégrées (permaliens réels) */
  instagramPosts: [
    { url: "https://www.instagram.com/reel/DhDc6fuoOI1/", kicker: "Reel · décembre", text: "« Une très belle découverte ✨ On s'est vraiment régalés ! » Mojitos, brochette de bœuf…", tone: "terra" },
    { url: "https://www.instagram.com/reel/Df2cWhOMriR/", kicker: "Reel · novembre", text: "Ça y est, le compte à rebours est lancé… O NACO se prépare à vous accueillir ! 🥂", tone: "night" },
  ],
};
