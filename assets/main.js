// Site behaviour: solid header on scroll, reveal-on-scroll, hero video, mailto contact form.
(function () {
  document.documentElement.classList.remove("no-js");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Smooth scrolling (Lenis). Native scrolling for reduced-motion visitors and on touch. */
  if (window.Lenis && !reduceMotion) {
    window.lenis = new window.Lenis({
      lerp: 0.1,               // glide strength (Lenis default)
      smoothWheel: true,       // smooth mouse wheel and trackpad
      syncTouch: false,        // touch scrolling stays native on phones
      autoRaf: true,           // Lenis runs its own animation loop
      autoResize: true,
      allowNestedScroll: true, // inner scroll boxes keep native scrolling
      anchors: true,           // #section links glide too (offset comes from CSS scroll-padding-top)
      virtualScroll: ({ event }) => !event.defaultPrevented, // skip events another handler already took
    });
  }

  /* Header turns solid once the hero is scrolled past */
  const header = document.querySelector(".site-header");
  if (header && !header.classList.contains("site-header--solid")) {
    const onScroll = () => header.classList.toggle("is-solid", window.scrollY > 40);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* Reveal-on-scroll */
  const targets = document.querySelectorAll(".reveal, .process");
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); }
      });
    }, { threshold: 0.18, rootMargin: "0px 0px -6% 0px" });
    targets.forEach((t) => io.observe(t));
  } else {
    targets.forEach((t) => t.classList.add("is-visible"));
  }

  /* Hero video: muted, looping, inline, no controls. Loads after the page has loaded
     (never delays the first paint), picks the mobile crop on narrow screens, and is
     skipped for reduced-motion / Save-Data visitors — they keep the poster image. */
  const video = document.querySelector(".hero__video");
  const conn = navigator.connection || {};
  if (video && !reduceMotion && !conn.saveData) {
    const start = () => {
      const mobile = window.matchMedia("(max-width: 860px)").matches;
      const sources = mobile
        ? [[video.dataset.mobile, "video/mp4"]]
        : [[video.dataset.webm, "video/webm"], [video.dataset.mp4, "video/mp4"]];
      sources.forEach(([src, type]) => {
        if (!src) return;
        const s = document.createElement("source");
        s.src = src; s.type = type;
        video.appendChild(s);
      });
      video.muted = true;
      video.addEventListener("playing", () => video.classList.add("is-playing"), { once: true });
      video.load();
      const p = video.play();
      if (p) p.catch(() => {});   // autoplay blocked → poster stays
    };
    if (document.readyState === "complete") start();
    else window.addEventListener("load", start, { once: true });
  }

  /* Contact form → opens the visitor's email app with the message pre-filled */
  const form = document.getElementById("contact-form");
  if (form) {
    const note = form.querySelector(".form__note");
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const name = form.elements.name.value.trim();
      const phone = form.elements.phone.value.trim();
      const message = form.elements.message.value.trim();
      if (!name || (!phone && !message)) {
        note.textContent = "נא למלא שם ואת מספר הטלפון או את תוכן הפנייה.";
        return;
      }
      const subject = `פנייה מהאתר — ${name}`;
      const details = [`שם: ${name}`, phone ? `טלפון: ${phone}` : null].filter(Boolean).join("\n");
      const body = message ? `${details}\n\n${message}` : details;
      window.location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      note.textContent = "תוכנת הדואר שלך נפתחה עם הפנייה — נותר רק לשלוח.";
    });
  }
})();
