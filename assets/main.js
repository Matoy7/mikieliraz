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
     bottom is in view, so nothing is hidden; covered cards shrink and dim a little.
     main.js only measures each card's height (--h); styles.css works out where it sticks. */
  const stack = document.querySelector(".ye-stack");
  if (stack && !reduce) {
    const cards = [...stack.querySelectorAll(".ye-section")];
    const place = () => {
      /* the sticky offset itself is computed in CSS against 100svh (the screen height with the
         browser's toolbars showing), so a card's end stays reachable when the toolbars come back */
      cards.forEach((c) => c.style.setProperty("--h", c.offsetHeight + "px"));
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

  /* Personal year-end checklist: ticks are kept on this device; "only mine" hides the rest;
     the PDF button prints the ticked items (all of them when nothing is ticked). */
  /* Year-end picks: the "רלוונטי לי" button on each topic card and the "הפק רשימה" bar share
     their ticks with the checklist page (same localStorage key, ids = topic numbers). */
  const pickKey = (name) => "eliraz-checklist-" + name;
  const readPicks = (name) => { try { return JSON.parse(localStorage.getItem(pickKey(name)) || "[]"); } catch (e) { return []; } };
  const writePicks = (name, ids) => { try { localStorage.setItem(pickKey(name), JSON.stringify(ids)); } catch (e) { /* private mode */ } };
  const pickStack = document.querySelector(".ye-stack[data-picks]");
  if (pickStack) {
    const name = pickStack.dataset.picks;
    const bar = document.querySelector(`.ye-listbar[data-picks="${name}"]`);
    const buttons = [...pickStack.querySelectorAll(".ye-pick")];
    const paint = () => {
      const ids = readPicks(name);
      buttons.forEach((b) => {
        const on = ids.includes(b.dataset.id);
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      if (bar) {
        bar.hidden = ids.length === 0;
        bar.querySelector(".ye-listbar__n").textContent = ids.length;
      }
      document.documentElement.classList.toggle("has-listbar", ids.length > 0);
    };
    buttons.forEach((b) => b.addEventListener("click", () => {
      const ids = readPicks(name);
      const i = ids.indexOf(b.dataset.id);
      if (i === -1) ids.push(b.dataset.id); else ids.splice(i, 1);
      writePicks(name, ids.sort((x, y) => x - y));
      paint();
    }));
    window.addEventListener("pageshow", paint);   // coming back from the checklist page
    paint();
  }

  const cl = document.querySelector("[data-checklist]");
  if (cl) {
    const key = pickKey(cl.dataset.checklist);
    const items = [...cl.querySelectorAll(".cl-item")];
    let saved = [];
    try { saved = JSON.parse(localStorage.getItem(key) || "[]"); } catch (e) { saved = []; }
    const save = () => {
      const on = items.filter((li) => li.querySelector("input").checked).map((li) => li.dataset.id);
      try { localStorage.setItem(key, JSON.stringify(on)); } catch (e) { /* private mode: keep working without saving */ }
      return on.length;
    };
    const update = () => {
      items.forEach((li) => li.classList.toggle("is-on", li.querySelector("input").checked));
      const n = save();
      cl.querySelectorAll(".cl-n").forEach((el) => { el.textContent = n; });
      cl.classList.toggle("has-ticks", n > 0);
    };
    items.forEach((li) => {
      const box = li.querySelector("input");
      box.checked = saved.includes(li.dataset.id);
      box.addEventListener("change", update);
    });
    cl.querySelectorAll("[data-show]").forEach((btn) => btn.addEventListener("click", () => {
      cl.querySelectorAll("[data-show]").forEach((b) => {
        b.classList.toggle("is-act", b === btn);
        b.setAttribute("aria-pressed", b === btn ? "true" : "false");
      });
      cl.classList.toggle("show-mine", btn.dataset.show === "mine");
    }));
    cl.querySelector(".cl-reset").addEventListener("click", () => {
      items.forEach((li) => { li.querySelector("input").checked = false; });
      update();
    });
    cl.querySelector(".cl-pdf").addEventListener("click", () => window.print());
    update();
    if (location.hash === "#mine") cl.querySelector('[data-show="mine"]').click();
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
