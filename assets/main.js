// Interactions recreated from the reference: Lenis smooth scroll, word blur-in headings,
// fade-up blocks, rising cards, scroll-driven service tabs, fanning "why" cards,
// FAQ accordion, process ticks, hero video.
(function () {
  const root = document.documentElement;
  root.classList.remove("no-js");
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Smooth scroll (Lenis) */
  let lenis = null;
  if (window.Lenis && !reduce) {
    lenis = new window.Lenis({
      lerp: 0.1, smoothWheel: true, syncTouch: false, autoRaf: true, autoResize: true,
      allowNestedScroll: true, anchors: { offset: -70 },
      virtualScroll: ({ event }) => !event.defaultPrevented,
    });
    window.lenis = lenis;
  }

  /* Split headings into words (keeps inner elements such as highlighted words) */
  document.querySelectorAll(".split").forEach((el) => {
    let i = 0;
    const wrap = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            const w = document.createElement("span");
            w.className = "w"; w.style.setProperty("--i", i++); w.textContent = part;
            frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== "BR") { wrap(n); }
      });
    };
    wrap(el);
  });

  /* Reveal on view */
  const reveal = document.querySelectorAll(".split, .fade-up, .rise, [data-ticks]");
  if ("IntersectionObserver" in window && !reduce) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); } });
    }, { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });
    reveal.forEach((el) => io.observe(el));
  } else reveal.forEach((el) => el.classList.add("is-visible"));

  /* Process ticks: light the step markers one by one */
  document.querySelectorAll("[data-ticks]").forEach((box) => {
    const ticks = [...box.querySelectorAll("i")];
    const marks = (box.dataset.ticks || "").split(",").map(Number);
    const run = () => marks.forEach((m, k) => setTimeout(() => ticks[m] && ticks[m].classList.add("on"), 250 + k * 350));
    if (reduce) { marks.forEach((m) => ticks[m] && ticks[m].classList.add("on")); return; }
    const io = new IntersectionObserver((es) => { if (es[0].isIntersecting) { run(); io.disconnect(); } }, { threshold: 0.4 });
    io.observe(box);
  });

  /* Services: sticky panel, tab follows scroll progress; clicking a tab scrolls to it */
  const track = document.querySelector(".services__track");
  if (track) {
    const tabs = [...track.querySelectorAll(".tabs button")];
    const panels = [...track.querySelectorAll(".panel")];
    const n = panels.length;
    let current = -1;
    const show = (k) => {
      if (k === current) return; current = k;
      tabs.forEach((t, j) => t.setAttribute("aria-selected", j === k));
      panels.forEach((p, j) => p.classList.toggle("is-active", j === k));
    };
    const desktop = () => window.matchMedia("(min-width: 810px)").matches;
    const onScroll = () => {
      if (!desktop()) return;
      const r = track.getBoundingClientRect();
      const range = track.offsetHeight - 440;
      const p = Math.min(Math.max((64 - r.top) / range, 0), 0.999);
      show(Math.floor(p * n));
    };
    tabs.forEach((t, k) => t.addEventListener("click", () => {
      const range = track.offsetHeight - 440;
      const y = track.getBoundingClientRect().top + window.scrollY - 64 + (range * (k + 0.5)) / n;
      lenis ? lenis.scrollTo(y) : window.scrollTo({ top: y, behavior: "smooth" });
      show(k);
    }));
    show(0);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Why-choose cards: horizontal fan grows with scroll (reference: ±56px → ±158px per step) */
  const why = document.querySelector(".why");
  if (why && !reduce) {
    const onScroll = () => {
      const r = why.getBoundingClientRect();
      const p = Math.min(Math.max((window.innerHeight - r.top) / (r.height + window.innerHeight), 0), 1);
      why.style.setProperty("--fan", (40 + 120 * p).toFixed(1) + "px");
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Year-end topics: stacked cards. A card taller than the screen sticks only once its
     bottom is in view, so nothing is hidden; covered cards shrink and dim a little. */
  const stack = document.querySelector(".ye-stack");
  if (stack && !reduce) {
    const cards = [...stack.querySelectorAll(".ye-section")];
    const place = () => {
      const header = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--header-h")) || 57;
      const step = parseFloat(getComputedStyle(stack).getPropertyValue("--step")) || 12;
      cards.forEach((c, i) => {
        const base = header + 24 + i * step;
        c.style.setProperty("--stick", Math.min(base, window.innerHeight - c.offsetHeight - 16) + "px");
      });
      onScroll();
    };
    const onScroll = () => {
      cards.forEach((c, i) => {
        const next = cards[i + 1];
        if (!next) return;
        const dist = next.getBoundingClientRect().top - c.getBoundingClientRect().top;
        const p = Math.min(Math.max(1 - dist / (window.innerHeight * 0.8), 0), 1);
        c.style.setProperty("--sc", (1 - 0.05 * p).toFixed(4));
        c.style.setProperty("--dim", (0.18 * p).toFixed(3));
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", place);
    if ("ResizeObserver" in window) new ResizeObserver(place).observe(stack);
    place();
  }

  /* FAQ accordion */
  document.querySelectorAll(".faq__item").forEach((item) => {
    const q = item.querySelector(".faq__q");
    q.addEventListener("click", () => {
      const open = !item.classList.contains("is-open");
      item.parentElement.querySelectorAll(".faq__item.is-open").forEach((o) => { o.classList.remove("is-open"); o.querySelector(".faq__q").setAttribute("aria-expanded", "false"); });
      item.classList.toggle("is-open", open); q.setAttribute("aria-expanded", open);
    });
  });

  /* Hero video: after load, mobile crop on narrow screens; poster otherwise */
  const video = document.querySelector(".hero__video");
  const conn = navigator.connection || {};
  if (video && !reduce && !conn.saveData) {
    const start = () => {
      const mobile = window.matchMedia("(max-width: 809px)").matches;
      const sources = mobile ? [[video.dataset.mobile, "video/mp4"]] : [[video.dataset.webm, "video/webm"], [video.dataset.mp4, "video/mp4"]];
      sources.forEach(([src, type]) => { if (!src) return; const s = document.createElement("source"); s.src = src; s.type = type; video.appendChild(s); });
      video.muted = true;
      video.addEventListener("playing", () => video.classList.add("is-playing"), { once: true });
      video.load();
      const pr = video.play(); if (pr) pr.catch(() => {});
    };
    if (document.readyState === "complete") start(); else window.addEventListener("load", start, { once: true });
  }
})();
