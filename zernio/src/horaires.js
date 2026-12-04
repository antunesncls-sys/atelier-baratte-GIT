// Créneaux de publication (heure de Paris) : un quart d'heure avant le moment où le plus d'abonnés Instagram
// sont en ligne (analytics.getInstagramOnlineFollowers, 28 jours mesurés du 5 novembre au 2 décembre 2026,
// heures Meta données en heure du Pacifique, soit +9 h pour Paris) :
//   lun pic 20h (149) · mar, mer, sam, dim pic 21h (143-150) · jeu courbe plate, midi en tête (129),
//   et c'est aussi le meilleur engagement mesuré (getBestTimeToPost) · ven soir creux (113-122), meilleur à 18h.
// Les stories partent 5 minutes après. À revoir avec ces mêmes statistiques une fois par mois.
// Index : 0 = dimanche … 6 = samedi (comme Date.getDay()).
export const CRENEAUX = ['20:45', '19:45', '20:45', '20:45', '12:15', '17:45', '20:45'];

const offsetParis = (y, m, d) => {
  // décalage UTC de Paris ce jour-là (+01:00 l'hiver, +02:00 l'été)
  const t = new Date(Date.UTC(y, m - 1, d, 12));
  const h = Number(t.toLocaleString('en-GB', { timeZone: 'Europe/Paris', hour: '2-digit', hour12: false }));
  return `+0${h - 12}:00`;
};

// Remplace l'heure d'une date ISO par le créneau de son jour (jour pris en heure de Paris).
export function auCreneau(iso) {
  const jour = new Date(iso).toLocaleDateString('sv-SE', { timeZone: 'Europe/Paris' });
  const [y, m, d] = jour.split('-').map(Number);
  const dow = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
  return `${jour}T${CRENEAUX[dow]}:00${offsetParis(y, m, d)}`;
}
