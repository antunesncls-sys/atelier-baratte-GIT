/* =====================================================================
   CDP PARIS — interactions & rendu dynamique
   Aucune dépendance. Les données viennent de assets/js/config.js
   ===================================================================== */
(() => {
  "use strict";

  const C = window.CDP_CONFIG;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const DAYS = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"];
  const venueById = (id) => C.venues.find((v) => v.id === id) || C.venues[0];
  const tel = (p) => "tel:" + p.replace(/\s/g, "");
  const prettyPhone = (p) => p.replace("+33 ", "0");

  document.documentElement.classList.add("js");

  /* 1. Liens issus de la config ------------------------------------- */
  $$("[data-link]").forEach((a) => {
    const url = C.links[a.dataset.link];
    if (url) a.href = url;
  });
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  /* 2. Titre lettre par lettre + préchargement ---------------------- */
  let charIndex = 0;
  $$(".split").forEach((el) => {
    const txt = el.textContent;
    el.textContent = "";
    el.setAttribute("aria-hidden", "true");
    [...txt].forEach((ch) => {
      const s = document.createElement("span");
      s.className = "ch";
      s.textContent = ch;
      s.style.transitionDelay = `${0.3 + charIndex++ * 0.028}s`;
      el.appendChild(s);
    });
  });

  let ready = false;
  const setReady = () => {
    if (ready) return;
    ready = true;
    document.body.classList.add("is-ready");
    document.body.classList.remove("is-loading");
    $$(".hero .reveal").forEach((el, i) => {
      el.style.setProperty("--d", `${0.8 + i * 0.12}s`);
      el.classList.add("is-in");
    });
  };
  window.addEventListener("load", () => setTimeout(setReady, reduceMotion ? 0 : 700));
  setTimeout(setReady, 2600);

  /* 3. Statut ouvert / fermé (heure de Paris) ----------------------- */
  const parisNow = () => {
    const parts = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date());
    const get = (t) => parts.find((p) => p.type === t).value;
    const day = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(get("weekday"));
    return { day, min: (parseInt(get("hour"), 10) % 24) * 60 + parseInt(get("minute"), 10) };
  };
  const toMin = (hhmm) => { const [h, m] = hhmm.split(":").map(Number); return h * 60 + m; };
  const fmt = (hhmm) => hhmm.replace(":", "h").replace("h00", "h");

  const venueStatus = (v) => {
    const { day, min } = parisNow();
    const today = v.hours[day] || [];
    for (const [o, c] of today) {
      if (min >= toMin(o) && min < toMin(c)) {
        const left = toMin(c) - min;
        return { open: true, label: left <= 45 ? `Ferme bientôt · ${fmt(c)}` : `Ouvert · jusqu'à ${fmt(c)}` };
      }
    }
    const next = today.find(([o]) => toMin(o) > min);
    if (next) return { open: false, label: `Fermé · ouvre à ${fmt(next[0])}` };
    for (let k = 1; k <= 7; k++) {
      const d = (day + k) % 7;
      if ((v.hours[d] || []).length) return { open: false, label: `Fermé · ouvre ${k === 1 ? "demain" : DAYS[d]} ${fmt(v.hours[d][0][0])}` };
    }
    return { open: false, label: "Fermé" };
  };

  const paintStatus = () => {
    $$("[data-status]").forEach((el) => {
      const st = venueStatus(venueById(el.dataset.status));
      el.classList.toggle("is-open", st.open);
      el.classList.toggle("is-closed", !st.open);
      $("b", el).textContent = st.label;
      el.setAttribute("title", st.label);
    });
  };

  /* 4. Cartes des adresses ------------------------------------------ */
  const metroHTML = (v) => `<div class="metro">${v.metro.map((m) => `<span><b class="${m.rer ? "rer" : ""}" style="background:${m.color}">${esc(m.line)}</b>${esc(m.station)}</span>`).join("")}</div>`;
  const venuesEl = $("[data-venues]");
  const photos = { lazare: "salle-lazare", clichy: "planche-iberique" };
  venuesEl.innerHTML = C.venues.map((v, i) => `
    <article class="venue reveal" style="--d:${i * 0.12}s">
      <div class="venue__media">
        <picture><source srcset="assets/img/${photos[v.id]}.webp" type="image/webp"><img src="assets/img/${photos[v.id]}.jpg" alt="" loading="lazy" width="800" height="600"></picture>
        <span class="venue__badge status" data-status="${v.id}"><i></i><b>…</b></span>
        <h3 class="venue__name">${esc(v.name)}<small>${esc(v.sub)}</small></h3>
      </div>
      <div class="venue__body">
        <p class="venue__mood">${esc(v.mood)}</p>
        <dl class="venue__meta">
          <div><dt>Adresse</dt><dd><a href="${v.maps}" target="_blank" rel="noopener">${esc(v.address)}<br>${esc(v.city)}</a></dd></div>
          <div><dt>Téléphone</dt><dd><a href="${tel(v.phone)}">${esc(prettyPhone(v.phone))}</a></dd></div>
          <div style="grid-column:1/-1"><dt>Accès</dt><dd>${metroHTML(v)}</dd></div>
        </dl>
        <div class="venue__actions">
          <button class="btn btn--gold magnetic" data-reserve="${v.id}">Réserver</button>
          <a class="btn btn--ghost" href="${tel(v.phone)}">Appeler</a>
          <a class="btn btn--ghost" href="${v.maps}" target="_blank" rel="noopener">Itinéraire</a>
          <a class="btn btn--ghost" href="${v.instagram}" target="_blank" rel="noopener" aria-label="Instagram ${esc(v.name)}">Instagram</a>
        </div>
      </div>
    </article>`).join("");

  /* 5. La carte (onglets) ------------------------------------------- */
  const tabsEl = $("[data-tabs]");
  const panel = $("[data-menu-panel]");
  const renderMenu = (id) => {
    const cat = C.menu.find((c) => c.id === id);
    $$(".tab", tabsEl).forEach((t) => t.setAttribute("aria-selected", String(t.dataset.id === id)));
    panel.innerHTML = `
      <p class="menu-panel__intro">${esc(cat.intro)}</p>
      <ul class="dishes">${cat.items.map((d, i) => `
        <li class="dish" style="--i:${i}">
          <span class="dish__name">${esc(d.name)}${d.tag ? `<span class="dish__tag">${esc(d.tag)}</span>` : ""}</span>
          <span class="dish__price">${esc(d.price)}<small> €</small></span>
          ${d.desc ? `<span class="dish__desc">${esc(d.desc)}</span>` : ""}
        </li>`).join("")}
      </ul>`;
  };
  tabsEl.innerHTML = C.menu.map((c) => `<button class="tab" role="tab" data-id="${c.id}">${esc(c.label)}</button>`).join("");
  tabsEl.addEventListener("click", (e) => {
    const b = e.target.closest(".tab");
    if (b) renderMenu(b.dataset.id);
  });
  renderMenu(C.menu[0].id);

  /* 6. Rendez-vous --------------------------------------------------- */
  $("[data-moments]").innerHTML = C.moments.map((m, i) => `
    <article class="moment reveal" style="--d:${i * 0.1}s">
      <span class="moment__num">0${i + 1}</span>
      <span class="moment__kicker">${esc(m.kicker)}</span>
      <h3>${esc(m.title)}</h3>
      <p>${esc(m.text)}</p>
      <button class="btn btn--line btn--sm" data-moment="${m.action}">${esc(m.cta)}</button>
    </article>`).join("");
  $$("[data-moment]").forEach((b) => b.addEventListener("click", () => {
    const a = b.dataset.moment;
    if (a === "reserve") openReserve();
    else if (a === "call") openChoose("call");
    else {
      const sel = $("[name=objet]");
      if (sel) sel.value = b.closest(".moment").querySelector("h3").textContent.includes("Planches") ? "Planches pour un évènement" : "Privatisation / groupe";
      $("#contact").scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" });
    }
  }));

  /* 7. Avis ---------------------------------------------------------- */
  const revEl = $("[data-reviews]");
  const dotsEl = $("[data-review-dots]");
  revEl.innerHTML = C.reviews.map((r, i) => `<blockquote class="review${i === 0 ? " is-active" : ""}"><p>${esc(r.text)}</p><footer><span class="stars" aria-hidden="true">★★★★★</span>${esc(r.author)}</footer></blockquote>`).join("");
  dotsEl.innerHTML = C.reviews.map((_, i) => `<button aria-label="Avis ${i + 1}" ${i === 0 ? 'aria-current="true"' : ""}></button>`).join("");
  let rev = 0;
  const showReview = (n) => {
    rev = (n + C.reviews.length) % C.reviews.length;
    $$(".review", revEl).forEach((r, i) => r.classList.toggle("is-active", i === rev));
    $$("button", dotsEl).forEach((d, i) => (i === rev ? d.setAttribute("aria-current", "true") : d.removeAttribute("aria-current")));
  };
  $$("button", dotsEl).forEach((d, i) => d.addEventListener("click", () => { showReview(i); restartReviews(); }));
  let revTimer;
  const restartReviews = () => { clearInterval(revTimer); if (!reduceMotion) revTimer = setInterval(() => showReview(rev + 1), 6000); };
  restartReviews();

  /* 8. Horaires & plan ----------------------------------------------- */
  const switchEl = $("[data-infos-switch]");
  const card = $("[data-infos-card]");
  const map = $("[data-map]");
  let infosVenue = C.venues[0].id;
  let mapLoaded = false;
  const hoursRows = (v) => {
    const { day } = parisNow();
    return [1, 2, 3, 4, 5, 6, 0].map((d) => {
      const slots = v.hours[d] || [];
      const txt = slots.length ? slots.map(([o, c]) => `<span>${fmt(o)} – ${fmt(c)}</span>`).join("") : "Fermé";
      return `<tr class="${d === day ? "is-today" : ""}"><th scope="row">${DAYS[d]}</th><td>${txt}</td></tr>`;
    }).join("");
  };
  const renderInfos = (id) => {
    infosVenue = id;
    const v = venueById(id);
    $$("button", switchEl).forEach((b) => b.setAttribute("aria-selected", String(b.dataset.id === id)));
    card.innerHTML = `
      <h3>${esc(v.name)}</h3>
      <p class="infos__addr">${esc(v.address)}, ${esc(v.city)}</p>
      <span class="status" data-status="${v.id}"><i></i><b>…</b></span>
      <table class="hours"><tbody>${hoursRows(v)}</tbody></table>
      ${metroHTML(v)}
      <div class="infos__actions">
        <a class="btn btn--dark" href="${v.maps}" target="_blank" rel="noopener">Itinéraire</a>
        <a class="btn btn--line" style="--fg:var(--ink);--bd:rgba(28,22,18,.2)" href="${tel(v.phone)}">${esc(prettyPhone(v.phone))}</a>
      </div>`;
    paintStatus();
    if (mapLoaded) loadMap();
  };
  const loadMap = () => {
    mapLoaded = true;
    let f = $("iframe", map);
    if (!f) {
      f = document.createElement("iframe");
      f.loading = "lazy";
      f.referrerPolicy = "no-referrer-when-downgrade";
      map.appendChild(f);
      $(".map__placeholder", map).remove();
    }
    const v = venueById(infosVenue);
    f.title = `Plan d'accès : ${v.name}`;
    f.src = v.embed;
  };
  switchEl.innerHTML = C.venues.map((v) => `<button role="tab" data-id="${v.id}">${esc(v.name)}</button>`).join("");
  switchEl.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) renderInfos(b.dataset.id); });
  $("[data-map-load]").addEventListener("click", loadMap);
  renderInfos(infosVenue);

  paintStatus();
  setInterval(paintStatus, 60000);

  /* 9. Réservation (TheFork) ---------------------------------------- */
  const modalR = $("#modal-reserve");
  const rTabs = $("[data-reserve-tabs]");
  const frame = $("[data-reserve-frame]");
  rTabs.innerHTML = C.venues.map((v) => `<button role="tab" data-id="${v.id}">${esc(v.name)}<small>${esc(v.sub)}</small></button>`).join("");
  const selectReserve = (id) => {
    const v = venueById(id);
    $$("button", rTabs).forEach((b) => b.setAttribute("aria-selected", String(b.dataset.id === v.id)));
    if (frame.dataset.src !== v.reservation) { frame.src = v.reservation; frame.dataset.src = v.reservation; }
    $("[data-reserve-phone]").innerHTML = `<a href="${tel(v.phone)}">${esc(prettyPhone(v.phone))}</a>`;
  };
  rTabs.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) selectReserve(b.dataset.id); });
  const openReserve = (id) => {
    selectReserve(id || C.venues[0].id);
    closeMenu();
    modalR.showModal();
  };
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-reserve]");
    if (b) { e.preventDefault(); openReserve(b.dataset.reserve); }
  });

  /* 10. Choix d'adresse (appeler / y aller) ------------------------- */
  const modalC = $("#modal-choose");
  const openChoose = (mode) => {
    $("#choose-title").textContent = mode === "call" ? "Quelle adresse appeler ?" : "Quelle adresse ?";
    $("[data-choose-list]").innerHTML = C.venues.map((v) => mode === "call"
      ? `<a href="${tel(v.phone)}"><span><strong>${esc(v.name)}</strong><small>${esc(v.sub)}</small></span><em>${esc(prettyPhone(v.phone))}</em></a>`
      : `<a href="${v.maps}" target="_blank" rel="noopener"><span><strong>${esc(v.name)}</strong><small>${esc(v.address)}, ${esc(v.city)}</small></span><em>Itinéraire ↗</em></a>`).join("");
    modalC.showModal();
  };
  $$("[data-choose]").forEach((b) => b.addEventListener("click", () => openChoose(b.dataset.choose)));

  $$(".modal").forEach((m) => {
    m.addEventListener("click", (e) => { if (e.target === m || e.target.closest("[data-close]")) m.close(); });
  });

  /* 11. Menu mobile -------------------------------------------------- */
  const burger = $(".burger");
  const menu = $("#menu");
  const closeMenu = () => {
    document.body.classList.remove("menu-open");
    burger.setAttribute("aria-expanded", "false");
    menu.setAttribute("aria-hidden", "true");
  };
  burger.addEventListener("click", () => {
    const open = !document.body.classList.contains("menu-open");
    document.body.classList.toggle("menu-open", open);
    burger.setAttribute("aria-expanded", String(open));
    menu.setAttribute("aria-hidden", String(!open));
  });
  $$("a", menu).forEach((a) => a.addEventListener("click", closeMenu));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeMenu(); });

  /* 12. Formulaire ---------------------------------------------------- */
  const form = $("[data-form]");
  const msg = $(".form__msg", form);
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    let ok = true;
    $$("[required]", form).forEach((f) => {
      const bad = f.type === "checkbox" ? !f.checked : !f.value.trim() || (f.type === "email" && !/^\S+@\S+\.\S+$/.test(f.value));
      (f.closest(".field") || f.closest(".check")).classList.toggle("is-invalid", bad);
      if (bad) ok = false;
    });
    msg.className = "form__msg";
    if (!ok) { msg.textContent = "Merci de compléter les champs obligatoires."; msg.classList.add("is-error"); return; }
    const data = Object.fromEntries(new FormData(form));
    if (C.formEndpoint) {
      try {
        const r = await fetch(C.formEndpoint, { method: "POST", headers: { Accept: "application/json" }, body: new FormData(form) });
        if (!r.ok) throw new Error();
        form.reset();
        msg.textContent = "Merci ! Votre demande est bien envoyée, l'équipe vous répond très vite.";
        msg.classList.add("is-ok");
      } catch {
        msg.textContent = `Oups, l'envoi a échoué. Écrivez-nous à ${C.email}.`;
        msg.classList.add("is-error");
      }
      return;
    }
    const opt = (label, v) => (v ? `${label} : ${v}` : null);
    const body = [
      `Nom : ${data.nom}`, opt("Téléphone", data.telephone), `Email : ${data.email}`,
      `Adresse : ${data.restaurant}`, opt("Date", data.date), opt("Personnes", data.personnes), "", data.message,
    ].filter((l) => l !== null).join("\n");
    window.location.href = `mailto:${C.email}?subject=${encodeURIComponent(`${data.objet} · ${data.nom}`)}&body=${encodeURIComponent(body)}`;
    msg.textContent = "Votre messagerie s'ouvre avec la demande pré-remplie.";
    msg.classList.add("is-ok");
  });
  $$("input, textarea", form).forEach((f) => f.addEventListener("input", () => (f.closest(".field") || f.closest(".check")).classList.remove("is-invalid")));

  /* 13. Défilement : en-tête, progression, barre mobile, parallax --- */
  const header = $(".header");
  const progress = $(".progress");
  const actionBar = $(".action-bar");
  const hero = $(".hero");
  const plx = $$("[data-parallax]");
  let lastY = 0, ticking = false;
  const onScroll = () => {
    const y = window.scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    progress.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    header.classList.toggle("is-scrolled", y > 40);
    header.classList.toggle("is-hidden", !document.body.classList.contains("menu-open") && y > lastY && y > 500);
    actionBar.classList.toggle("is-visible", y > hero.offsetHeight * 0.6);
    lastY = y;
    if (!reduceMotion) {
      plx.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -200 || r.top > innerHeight + 200) return;
        const delta = (r.top + r.height / 2 - innerHeight / 2) * parseFloat(el.dataset.parallax);
        el.style.translate = `0 ${delta.toFixed(1)}px`;
      });
    }
    ticking = false;
  };
  addEventListener("scroll", () => { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
  onScroll();

  /* 14. Navigation active ------------------------------------------- */
  const navLinks = $$(".nav a");
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (en.isIntersecting) navLinks.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === `#${en.target.id}`));
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  navLinks.forEach((a) => { const s = $(a.getAttribute("href")); if (s) spy.observe(s); });

  /* 15. Apparitions + compteurs ------------------------------------- */
  const animateCount = (el) => {
    const end = parseInt(el.dataset.count, 10);
    const pre = el.dataset.prefix || "", suf = el.dataset.suffix || "";
    if (reduceMotion) return;
    const t0 = performance.now(), dur = 1400;
    const step = (t) => {
      const p = Math.min((t - t0) / dur, 1);
      el.textContent = pre + Math.round(end * (1 - Math.pow(1 - p, 3))) + suf;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      en.target.classList.add("is-in");
      $$("[data-count]", en.target).forEach(animateCount);
      io.unobserve(en.target);
    });
  }, { threshold: 0, rootMargin: "0px 0px -8% 0px" });
  $$(".reveal").forEach((el) => { if (!el.closest(".hero")) io.observe(el); });

  /* 16. Curseur + boutons magnétiques (souris uniquement) ----------- */
  if (finePointer && !reduceMotion) {
    const cur = $(".cursor");
    let cx = 0, cy = 0, tx = 0, ty = 0;
    addEventListener("mousemove", (e) => { tx = e.clientX; ty = e.clientY; cur.classList.add("is-on"); });
    document.addEventListener("mouseleave", () => cur.classList.remove("is-on"));
    const loop = () => { cx += (tx - cx) * 0.2; cy += (ty - cy) * 0.2; cur.style.transform = `translate(${cx}px, ${cy}px)`; requestAnimationFrame(loop); };
    loop();
    document.addEventListener("mouseover", (e) => cur.classList.toggle("is-hover", !!e.target.closest("a, button, .tab, input, select, textarea")));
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
