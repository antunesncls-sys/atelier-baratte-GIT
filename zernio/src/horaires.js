// Créneaux de publication (heure de Paris) : un quart d'heure avant le moment où le plus d'abonnés Instagram
// sont en ligne (analytics.getInstagramOnlineFollowers, heures Meta données en heure du Pacifique, soit +9 h
// pour Paris ; chaque jour Meta est daté de sa fin).
// Mesure du 22 décembre 2026 (28 jours, 23 nov. → 20 déc.) :
//   dim, lun, mar, mer, sam : pic 21h (140-153) → 20h45 (lundi avancé de 19h45 : le pic est passé de 20h à 21h) ·
//   ven : pic 18h (129) → 17h45 ·
//   jeu : courbe plate (115-133, pic 18h) ; on garde 12h15, les deux posts du jeudi midi (10 et 17 déc.)
//   sont les deux meilleurs en vues sur Instagram.
// Première mesure le 2 décembre (5 nov. → 2 déc.). Les stories partent 5 minutes après.
// À revoir avec ces mêmes statistiques une fois par mois.
// Index : 0 = dimanche … 6 = samedi (comme Date.getDay()).
export const CRENEAUX = ['20:45', '20:45', '20:45', '20:45', '12:15', '17:45', '20:45'];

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
