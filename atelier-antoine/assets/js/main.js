/* =====================================================================
   L'ATELIER D'ANTOINE — interactions & rendu dynamique
   Aucune dépendance. Les données viennent de assets/js/config.js
   ===================================================================== */
(() => {
  "use strict";

  const C = window.ATELIER_CONFIG;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const DAYS = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"];
  const telHref = "tel:" + C.phone.replace(/\s/g, "");
  const telPretty = C.phone.replace("+33 ", "0");

  document.documentElement.classList.add("js");

  /* 1. Données de base ----------------------------------------------- */
  $$("[data-link]").forEach((a) => { const u = C.links[a.dataset.link]; if (u) a.href = u; });
  $$("[data-tel]").forEach((a) => { a.href = telHref; a.textContent = telPretty; });
  $$("[data-tel-btn], [data-tel-icon]").forEach((a) => (a.href = telHref));
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
  $("[data-press]").innerHTML = C.press.map((p) => `<span>${esc(p)}</span>`).join("");
  $("[data-metro]").innerHTML = C.metro.map((m) => `<span><b style="background:${m.color}">${esc(m.line)}</b>${esc(m.station)}</span>`).join("");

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
        s.style.transitionDelay = `${0.3 + n++ * 0.028}s`;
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
    $$(".hero .reveal").forEach((el, i) => { el.style.setProperty("--d", `${0.9 + i * 0.12}s`); el.classList.add("is-in"); });
  };
  addEventListener("load", () => setTimeout(setReady, reduceMotion ? 0 : 900));
  setTimeout(setReady, 2600);

  /* 3. Horaires & statut (heure de Paris) --------------------------- */
  const parisNow = () => {
    const p = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date());
    const g = (t) => p.find((x) => x.type === t).value;
    return { day: ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(g("weekday")), min: (parseInt(g("hour"), 10) % 24) * 60 + parseInt(g("minute"), 10) };
  };
  const toMin = (t) => { const [h, m] = t.split(":").map(Number); return h * 60 + m; };
  const fmt = (t) => { const [h, m] = t.split(":").map(Number); return `${h}h${m ? String(m).padStart(2, "0") : ""}`; };
  const slots = (d) => C.hours[(d + 7) % 7] || [];
  const status = () => {
    const { day, min } = parisNow();
    for (const [o, c] of slots(day)) {
      if (min >= toMin(o) && min < toMin(c)) return { open: true, label: toMin(c) - min <= 45 ? `Ferme bientôt · ${fmt(c)}` : `Ouvert · jusqu'à ${fmt(c)}` };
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
    $$("[data-status]").forEach((el) => { el.classList.toggle("is-open", st.open); el.classList.toggle("is-closed", !st.open); $("b", el).textContent = st.label; });
  };
  const { day: today } = parisNow();
  $("[data-hours]").innerHTML = [1, 2, 3, 4, 5, 6, 0].map((d) => {
    const s = slots(d);
    return `<tr class="${d === today ? "is-today" : ""}"><th scope="row">${DAYS[d]}</th><td>${s.length ? s.map(([o, c]) => `${fmt(o)} – ${fmt(c)}`).join(" · ") : "Fermé"}</td></tr>`;
  }).join("");
  paintStatus();
  setInterval(paintStatus, 30000);

  /* 4. Savoir-faire --------------------------------------------------- */
  const ICONS = {
    cousu: '<path d="M10 90 C30 40, 60 120, 90 60 S150 20, 190 70"/><path d="M180 20 L200 0"/>',
    ressemelage: '<path d="M20 120c0-40 40-70 90-70 30 0 50 10 70 10 30 0 40 20 40 40s-20 30-50 30c-30 0-50 10-80 10-40 0-70-10-70-20z"/>',
    talons: '<path d="M60 20h80l-10 140H70z"/><path d="M60 60h80"/>',
    patine: '<circle cx="100" cy="100" r="70"/><path d="M60 100a40 40 0 0 1 80 0"/>',
    couleur: '<path d="M100 20C70 70 50 100 50 130a50 50 0 0 0 100 0c0-30-20-60-50-110z"/>',
    restauration: '<path d="M40 160 160 40M120 40h40v40M40 120v40h40"/>',
  };
  $("[data-services]").innerHTML = C.services.map((s, i) => `
    <article class="service reveal" style="--d:${(i % 3) * 0.1}s">
      ${s.tag ? `<span class="service__tag">${esc(s.tag)}</span>` : ""}
      <span class="service__num">${String(i + 1).padStart(2, "0")}</span>
      <h3>${esc(s.title)}</h3>
      <p>${esc(s.text)}</p>
      <svg class="service__icon" viewBox="0 0 200 200" aria-hidden="true">${ICONS[s.id] || ""}</svg>
    </article>`).join("");

  /* 5. Étapes du cousu main (trait qui se remplit au défilement) ---- */
  const processEl = $("[data-process]");
  processEl.innerHTML = `<span class="process__fill" aria-hidden="true"></span>` + C.process.map((p, i) => `
    <li class="step">
      <span class="step__num">${i + 1}</span>
      <div><h3>${esc(p.title)}</h3><p>${esc(p.text)}</p></div>
    </li>`).join("");
  const fill = $(".process__fill", processEl);
  const steps = $$(".step", processEl);

  /* 6. Histoire ------------------------------------------------------- */
  $("[data-story]").innerHTML = C.story.map((m) => `<li class="moment reveal"><span class="moment__year">${esc(m.year)}</span><p>${esc(m.text)}</p></li>`).join("");

  /* 7. Plan à la demande --------------------------------------------- */
  $("[data-map-load]").addEventListener("click", () => {
    const map = $("[data-map]");
    const f = document.createElement("iframe");
    f.title = "Plan d'accès L'Atelier d'Antoine";
    f.loading = "lazy";
    f.src = C.links.mapsEmbed;
    $(".map__placeholder", map).remove();
    map.appendChild(f);
  });

  /* 8. Formulaire de devis ------------------------------------------- */
  const form = $("[data-form]");
  const msg = $(".form__msg", form);
  const chipsWrap = $("[data-chips]");
  chipsWrap.innerHTML = [...C.services.map((s) => s.title), "Autre"].map((t) => `<label class="chip"><input type="checkbox" name="prestation" value="${esc(t)}"><span>${esc(t)}</span></label>`).join("");
  const upload = $("[data-upload]");
  upload.addEventListener("change", () => { $("[data-upload-label]").textContent = upload.files[0] ? `Photo ajoutée : ${upload.files[0].name}` : "Ajouter une photo de vos chaussures"; });
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    let ok = true;
    $$("[required]", form).forEach((f) => { const bad = !f.value.trim(); f.closest(".field").classList.toggle("is-invalid", bad); if (bad) ok = false; });
    const chosen = $$("[name=prestation]:checked", form).map((c) => c.value);
    $(".chips", form).classList.toggle("is-invalid", !chosen.length);
    if (!chosen.length) ok = false;
    msg.className = "form__msg";
    if (!ok) { msg.textContent = "Merci de compléter les champs obligatoires et de choisir une prestation."; msg.classList.add("is-error"); return; }
    if (C.formEndpoint) {
      try {
        const r = await fetch(C.formEndpoint, { method: "POST", headers: { Accept: "application/json" }, body: new FormData(form) });
        if (!r.ok) throw new Error();
        form.reset();
        $("[data-upload-label]").textContent = "Ajouter une photo de vos chaussures";
        msg.textContent = "Merci ! Antoine revient vers vous très vite.";
        msg.classList.add("is-ok");
      } catch {
        msg.textContent = `L'envoi a échoué. Appelez l'atelier au ${telPretty}.`;
        msg.classList.add("is-error");
      }
      return;
    }
    if (C.email) {
      const d = Object.fromEntries(new FormData(form));
      const body = [`Nom : ${d.nom}`, `Téléphone : ${d.telephone}`, d.email && `Email : ${d.email}`, `Prestation : ${chosen.join(", ")}`, d.paire && `Paire : ${d.paire}`, "", d.message].filter((l) => l !== "" && l !== undefined && l !== false || l === "").join("\n");
      window.location.href = `mailto:${C.email}?subject=${encodeURIComponent("Demande de devis · " + d.nom)}&body=${encodeURIComponent(body)}`;
      msg.textContent = "Votre messagerie s'ouvre avec la demande pré-remplie (pensez à joindre la photo).";
      msg.classList.add("is-ok");
      return;
    }
    // Maquette : aucun envoi configuré
    msg.textContent = `Démonstration : au lancement, cette demande arrivera directement chez Antoine. En attendant : ${telPretty}.`;
    msg.classList.add("is-ok");
  });
  $$("input, textarea", form).forEach((f) => f.addEventListener("input", () => f.closest(".field")?.classList.remove("is-invalid")));
  chipsWrap.addEventListener("change", () => $(".chips", form).classList.remove("is-invalid"));

  /* 9. Menu mobile ---------------------------------------------------- */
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

  /* 10. Défilement ---------------------------------------------------- */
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
    // couture du processus
    const r = processEl.getBoundingClientRect();
    const p = Math.min(1, Math.max(0, (innerHeight * 0.6 - r.top) / r.height));
    fill.style.height = `${p * (r.height - 20)}px`;
    steps.forEach((s) => s.classList.toggle("is-in", s.getBoundingClientRect().top < innerHeight * 0.6));
    if (!reduceMotion) plx.forEach((el) => {
      const b = el.getBoundingClientRect();
      if (b.bottom < -200 || b.top > innerHeight + 200) return;
      el.style.translate = `0 ${((b.top + b.height / 2 - innerHeight / 2) * parseFloat(el.dataset.parallax)).toFixed(1)}px`;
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

  /* 11. Apparitions + compteurs -------------------------------------- */
  const count = (el) => {
    const end = parseInt(el.dataset.count, 10), suf = el.dataset.suffix || "";
    if (reduceMotion || end === 0) return;
    const start = end > 1000 ? end - 40 : 0, t0 = performance.now(), dur = 1500;
    const step = (t) => { const k = Math.min((t - t0) / dur, 1); el.textContent = Math.round(start + (end - start) * (1 - Math.pow(1 - k, 3))) + suf; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver((en) => en.forEach((x) => {
    if (!x.isIntersecting) return;
    x.target.classList.add("is-in");
    $$("[data-count]", x.target).forEach(count);
    io.unobserve(x.target);
  }), { threshold: 0, rootMargin: "0px 0px -8% 0px" });
  $$(".reveal").forEach((el) => { if (!el.closest(".hero")) io.observe(el); });

  /* 12. Boutons magnétiques ------------------------------------------ */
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
