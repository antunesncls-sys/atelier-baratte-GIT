/* =====================================================================
   O NACO — interactions & rendu dynamique
   Aucune dépendance. Les données viennent de assets/js/config.js
   ===================================================================== */
(() => {
  "use strict";

  const C = window.ONACO_CONFIG;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const DAYS = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"];
  const MONTHS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];
  const telHref = "tel:" + C.phone.replace(/\s/g, "");
  const telPretty = C.phone.replace("+33 ", "0");

  document.documentElement.classList.add("js");

  /* 1. Données de base ----------------------------------------------- */
  $$("[data-link]").forEach((a) => { const u = C.links[a.dataset.link]; if (u) a.href = u; });
  $$("[data-tel]").forEach((a) => { a.href = telHref; a.textContent = telPretty; });
  $$("[data-tel-icon]").forEach((a) => (a.href = telHref));
  $$("[data-address]").forEach((el) => (el.textContent = C.address));
  $$("[data-city]").forEach((el) => (el.textContent = `${C.postcode} ${C.city}`));
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
  $$("[data-formule-price]").forEach((el) => (el.textContent = el.closest(".formule") ? C.formule.price : `${C.formule.price} €`));
  $$("[data-formule-label]").forEach((el) => (el.textContent = C.formule.label));

  /* 2. Titre lettre par lettre + préchargement ---------------------- */
  let n = 0;
  $$(".split").forEach((el) => {
    const txt = el.textContent;
    el.textContent = "";
    el.setAttribute("aria-hidden", "true");
    txt.split(/(\s+)/).forEach((part) => {
      if (/^\s+$/.test(part)) { el.appendChild(document.createTextNode(" ")); return; }
      const w = document.createElement("span");
      w.className = "word";
      [...part].forEach((ch) => {
        const s = document.createElement("span");
        s.className = "ch";
        s.textContent = ch;
        s.style.transitionDelay = `${0.25 + n++ * 0.03}s`;
        w.appendChild(s);
      });
      el.appendChild(w);
    });
  });
  let ready = false;
  const setReady = () => {
    if (ready) return;
    ready = true;
    document.body.classList.add("is-ready");
    document.body.classList.remove("is-loading");
    $$(".hero .reveal").forEach((el, i) => { el.style.setProperty("--d", `${0.7 + i * 0.12}s`); el.classList.add("is-in"); });
  };
  addEventListener("load", () => setTimeout(setReady, reduceMotion ? 0 : 600));
  setTimeout(setReady, 2500);

  /* 3. Horaires & statut (heure de Paris, créneaux après minuit) ---- */
  const parisNow = () => {
    const p = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", weekday: "short", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false }).formatToParts(new Date());
    const g = (t) => p.find((x) => x.type === t).value;
    const day = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(g("weekday"));
    const min = (parseInt(g("hour"), 10) % 24) * 60 + parseInt(g("minute"), 10);
    return { day, min, sec: parseInt(g("second"), 10) };
  };
  const toMin = (t) => { const [h, m] = t.split(":").map(Number); return h * 60 + m; };
  const fmt = (t) => { const [h, m] = t.split(":").map(Number); const hh = h % 24; return hh === 0 && m === 0 ? "minuit" : `${hh}h${m ? String(m).padStart(2, "0") : ""}`; };
  const slots = (d) => C.hours[(d + 7) % 7] || [];

  const status = () => {
    const { day, min } = parisNow();
    // créneau d'hier qui déborde après minuit
    for (const [o, c] of slots(day - 1)) if (toMin(c) > 1440 && min < toMin(c) - 1440) return { open: true, label: `Ouvert · jusqu'à ${fmt(c)}` };
    for (const [o, c] of slots(day)) {
      if (min >= toMin(o) && min < toMin(c)) {
        const left = toMin(c) - min;
        return { open: true, label: left <= 45 ? `Ferme bientôt · ${fmt(c)}` : `Ouvert · jusqu'à ${fmt(c)}` };
      }
    }
    const next = slots(day).find(([o]) => toMin(o) > min);
    if (next) return { open: false, label: `Fermé · ouvre à ${fmt(next[0])}` };
    for (let k = 1; k <= 7; k++) {
      const s = slots(day + k);
      if (s.length) return { open: false, label: `Fermé · ouvre ${k === 1 ? "demain" : DAYS[(day + k) % 7]} à ${fmt(s[0][0])}` };
    }
    return { open: false, label: "Fermé" };
  };
  const paintStatus = () => {
    const st = status();
    $$("[data-status]").forEach((el) => {
      el.classList.toggle("is-open", st.open);
      el.classList.toggle("is-closed", !st.open);
      $("b", el).textContent = st.label;
    });
  };
  const hoursBody = $("[data-hours]");
  const renderHours = () => {
    const { day } = parisNow();
    hoursBody.innerHTML = [2, 3, 4, 5, 6, 0, 1].map((d) => {
      const s = slots(d);
      const txt = s.length ? s.map(([o, c]) => `<span>${fmt(o)} – ${fmt(c)}</span>`).join("") : "Fermé";
      return `<tr class="${d === day ? "is-today" : ""}"><th scope="row">${DAYS[d]}</th><td>${txt}</td></tr>`;
    }).join("");
  };
  renderHours();
  paintStatus();
  setInterval(paintStatus, 30000);

  /* 4. La carte ------------------------------------------------------- */
  const ICONS = {
    petiscos: '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="15" rx="9" ry="4"/><path d="M7 13c1-3 3-4 5-4s4 1 5 4M12 9V5"/></svg>',
    grelhados: '<svg viewBox="0 0 24 24"><path d="M3 21 21 3M7 13l4 4M9 9l6 6M13 7l4 4"/></svg>',
    peixes: '<svg viewBox="0 0 24 24"><path d="M3 12c3-4 7-6 11-6 3 0 5 2 7 6-2 4-4 6-7 6-4 0-8-2-11-6zM3 12l-1-3M3 12l-1 3"/><circle cx="16" cy="11" r="1"/></svg>',
    doces: '<svg viewBox="0 0 24 24"><path d="M4 14h16l-2 6H6zM6 14c0-4 3-7 6-7s6 3 6 7"/><circle cx="10" cy="11" r=".6"/><circle cx="14" cy="10" r=".6"/></svg>',
    bar: '<svg viewBox="0 0 24 24"><path d="M5 4h14l-7 9zM12 13v7M8 20h8M15 4l3-2"/></svg>',
  };
  const tabsEl = $("[data-tabs]");
  const panel = $("[data-menu-panel]");
  tabsEl.innerHTML = C.menu.map((c) => `<button class="tab" role="tab" data-id="${c.id}">${ICONS[c.icon] || ""}${esc(c.label)}</button>`).join("");
  const renderMenu = (id) => {
    const cat = C.menu.find((c) => c.id === id);
    $$(".tab", tabsEl).forEach((t) => t.setAttribute("aria-selected", String(t.dataset.id === id)));
    panel.innerHTML = `<p class="menu-panel__intro">${esc(cat.intro)}</p><ul class="dishes">${cat.items.map((d, i) => `
      <li class="dish" style="--i:${i}">
        <span class="dish__name">${esc(d.name)}${d.tag ? `<span class="dish__tag">${esc(d.tag)}</span>` : ""}</span>
        <span class="dish__price">${esc(d.price)}</span>
        ${d.desc ? `<span class="dish__desc">${esc(d.desc)}</span>` : ""}
      </li>`).join("")}</ul>`;
  };
  tabsEl.addEventListener("click", (e) => { const b = e.target.closest(".tab"); if (b) renderMenu(b.dataset.id); });
  renderMenu(C.menu[0].id);

  /* 5. Soirées : agenda + compte à rebours -------------------------- */
  const today = new Date(); today.setHours(0, 0, 0, 0);
  $("[data-agenda]").innerHTML = C.events
    .filter((e) => new Date(e.date + "T23:59") >= today)
    .map((e, i) => {
      const d = new Date(e.date + "T12:00");
      return `<article class="event reveal" style="--d:${i * 0.1}s">
        <div class="event__date"><b>${d.getDate()}</b><small>${MONTHS[d.getMonth()]}</small></div>
        <div><h3>${esc(e.title)}</h3><p><span class="event__time">${DAYS[d.getDay()]} · ${fmt(e.time)}</span> · ${esc(e.text)}</p></div>
      </article>`;
    }).join("") || `<article class="event"><div><h3>Bientôt</h3><p>Les prochaines soirées arrivent sur Instagram.</p></div></article>`;

  const cd = $("[data-countdown]");
  const tickCountdown = () => {
    const { day, min, sec } = parisNow();
    const lateNow = ((day === 5 || day === 6) && min >= 19 * 60) || ((day === 6 || day === 0) && min < 120);
    if (lateNow) {
      $(".countdown__label", cd).textContent = "C'est ce soir, jusqu'à 2h du matin !";
      $(".countdown__grid", cd).hidden = true;
      return;
    }
    $(".countdown__grid", cd).hidden = false;
    let k = 0;
    while (!((day + k) % 7 === 5 || (day + k) % 7 === 6) || (k === 0 && min >= 19 * 60)) k++;
    let left = (k * 1440 + 19 * 60 - min) * 60 - sec;
    const d = Math.floor(left / 86400); left -= d * 86400;
    const h = Math.floor(left / 3600); left -= h * 3600;
    const m = Math.floor(left / 60);
    $('[data-cd="d"]', cd).textContent = d;
    $('[data-cd="h"]', cd).textContent = h;
    $('[data-cd="m"]', cd).textContent = m;
    $('[data-cd="s"]', cd).textContent = left - m * 60;
  };
  tickCountdown();
  setInterval(tickCountdown, 1000);

  /* 6. Instagram : cartes vers les vraies publications ------------
     Au lancement : brancher un flux automatique (Behold.so, Elfsight…) */
  $("[data-insta]").innerHTML = C.instagramPosts.map((p, i) => `
    <a class="insta-card insta-card--${p.tone} reveal" style="--d:${i * 0.1}s" href="${p.url}" target="_blank" rel="noopener">
      <img src="assets/img/galo-creme.png" alt="" class="insta-card__galo">
      <span class="insta-card__play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span>
      <span class="insta-card__body">
        <small>${esc(p.kicker)}</small>
        <strong>${esc(p.text)}</strong>
        <span class="insta-card__link">Voir sur Instagram ↗</span>
      </span>
    </a>`).join("") + `
    <a class="insta-card insta-card--cta reveal" style="--d:.2s" href="${C.links.instagram}" target="_blank" rel="noopener">
      <span class="hand">Siga-nos !</span>
      <strong>Plats du jour, soirées et nouveautés : tout passe par Instagram.</strong>
      <span class="btn btn--cream">@onaco_restaurant</span>
    </a>`;

  /* 7. Avis ----------------------------------------------------------- */
  $("[data-reviews]").innerHTML = C.reviews.map((r) => `<blockquote class="review reveal"><p>« ${esc(r.text)} »</p><footer><span class="stars" aria-hidden="true">★★★★★</span>${esc(r.author)}</footer></blockquote>`).join("");

  /* 8. Plan à la demande --------------------------------------------- */
  $("[data-map-load]").addEventListener("click", () => {
    const map = $("[data-map]");
    const f = document.createElement("iframe");
    f.title = "Plan d'accès O Naco";
    f.loading = "lazy";
    f.src = C.links.mapsEmbed;
    $(".map__placeholder", map).remove();
    map.appendChild(f);
  });

  /* 9. Réservation : SMS ou WhatsApp pré-remplis --------------------- */
  const form = $("[data-form]");
  const msg = $(".form__msg", form);
  const hint = $("[data-day-hint]");
  const peopleOut = $("[data-people-value]");
  let people = 2;
  $$("[data-step]", form).forEach((b) => b.addEventListener("click", () => {
    people = Math.min(40, Math.max(1, people + Number(b.dataset.step)));
    peopleOut.textContent = people;
  }));
  const dateInput = $("[name=date]", form);
  dateInput.min = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  const checkDay = () => {
    hint.className = "form__hint";
    hint.textContent = "";
    if (!dateInput.value) return;
    const d = new Date(dateInput.value + "T12:00").getDay();
    if (!slots(d).length) { hint.textContent = `Attention : nous sommes fermés le ${DAYS[d]}.`; hint.classList.add("is-warn"); }
    else hint.textContent = `Le ${DAYS[d]} : ${slots(d).map(([o, c]) => `${fmt(o)} – ${fmt(c)}`).join(" et ")}.`;
  };
  dateInput.addEventListener("change", checkDay);

  let via = "sms";
  $$("[data-send]", form).forEach((b) => b.addEventListener("click", () => (via = b.dataset.send)));
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let ok = true;
    $$("[required]", form).forEach((f) => {
      const bad = !f.value.trim();
      f.closest(".field").classList.toggle("is-invalid", bad);
      if (bad) ok = false;
    });
    msg.className = "form__msg";
    if (!ok) { msg.textContent = "Merci de compléter les champs obligatoires."; msg.classList.add("is-error"); return; }
    const data = Object.fromEntries(new FormData(form));
    const d = new Date(data.date + "T12:00");
    const text = [
      "Bonjour O Naco, je souhaite réserver une table :",
      `• ${DAYS[d.getDay()]} ${d.getDate()} ${MONTHS[d.getMonth()]} · ${data.service}${data.heure ? ` vers ${data.heure.replace(":", "h")}` : ""}`,
      `• ${people} personne${people > 1 ? "s" : ""}`,
      `• Au nom de ${data.nom} (${data.telephone})`,
      data.message ? `• ${data.message}` : null,
      "Merci !",
    ].filter(Boolean).join("\n");
    const url = via === "whatsapp"
      ? `${C.links.whatsapp}?text=${encodeURIComponent(text)}`
      : `sms:${C.phone.replace(/\s/g, "")}?&body=${encodeURIComponent(text)}`;
    if (via === "whatsapp") window.open(url, "_blank", "noopener");
    else window.location.href = url;
    msg.textContent = via === "whatsapp" ? "WhatsApp s'ouvre avec votre demande pré-remplie." : "Votre application SMS s'ouvre avec votre demande pré-remplie.";
    msg.classList.add("is-ok");
  });
  $$("input, select", form).forEach((f) => f.addEventListener("input", () => f.closest(".field")?.classList.remove("is-invalid")));

  /* 10. Menu mobile ---------------------------------------------------- */
  const burger = $(".burger");
  const menu = $("#menu");
  const closeMenu = () => { document.body.classList.remove("menu-open"); burger.setAttribute("aria-expanded", "false"); menu.setAttribute("aria-hidden", "true"); };
  burger.addEventListener("click", () => {
    const open = !document.body.classList.contains("menu-open");
    document.body.classList.toggle("menu-open", open);
    burger.setAttribute("aria-expanded", String(open));
    menu.setAttribute("aria-hidden", String(!open));
  });
  $$("a", menu).forEach((a) => a.addEventListener("click", closeMenu));
  addEventListener("keydown", (e) => { if (e.key === "Escape") closeMenu(); });

  /* 11. Défilement ---------------------------------------------------- */
  const header = $(".header");
  const progress = $(".progress");
  const bar = $(".action-bar");
  const hero = $(".hero");
  const plx = $$("[data-parallax]");
  let lastY = 0, ticking = false;
  const onScroll = () => {
    const y = scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    progress.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    header.classList.toggle("is-scrolled", y > 30);
    header.classList.toggle("is-hidden", !document.body.classList.contains("menu-open") && y > lastY && y > 500);
    bar.classList.toggle("is-visible", y > hero.offsetHeight * 0.6);
    lastY = y;
    if (!reduceMotion) plx.forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > innerHeight + 200) return;
      el.style.translate = `0 ${((r.top + r.height / 2 - innerHeight / 2) * parseFloat(el.dataset.parallax)).toFixed(1)}px`;
    });
    ticking = false;
  };
  addEventListener("scroll", () => { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
  onScroll();

  const navLinks = $$(".nav a");
  const spy = new IntersectionObserver((en) => en.forEach((x) => {
    if (x.isIntersecting) navLinks.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === `#${x.target.id}`));
  }), { rootMargin: "-45% 0px -50% 0px" });
  navLinks.forEach((a) => { const s = $(a.getAttribute("href")); if (s) spy.observe(s); });

  /* 12. Apparitions ---------------------------------------------------- */
  const io = new IntersectionObserver((en) => en.forEach((x) => {
    if (x.isIntersecting) { x.target.classList.add("is-in"); io.unobserve(x.target); }
  }), { threshold: 0, rootMargin: "0px 0px -8% 0px" });
  $$(".reveal").forEach((el) => { if (!el.closest(".hero")) io.observe(el); });

  /* 13. Boutons magnétiques (souris uniquement) --------------------- */
  if (finePointer && !reduceMotion) {
    document.addEventListener("mousemove", (e) => {
      const m = e.target.closest(".magnetic");
      $$(".magnetic.is-mag").forEach((b) => { if (b !== m) { b.style.transform = ""; b.classList.remove("is-mag"); } });
      if (!m) return;
      const r = m.getBoundingClientRect();
      m.classList.add("is-mag");
      m.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * 0.18}px, ${(e.clientY - r.top - r.height / 2) * 0.28}px)`;
    });
  }
})();
