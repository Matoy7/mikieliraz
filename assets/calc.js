/* Net-salary calculator (wizard) — salary-calculator page only.
   Income-tax figures: Israel Tax Authority, monthly deductions booklet 2026.
   National Insurance / health rates and ceilings for 2026 for employees. */
(function () {
  const root = document.querySelector("[data-calc]");
  if (!root) return;

  const Y = {
    brackets: [[7010, 0.10], [10060, 0.14], [19000, 0.20], [25100, 0.31], [46690, 0.35], [Infinity, 0.47]],
    surtaxFrom: 60130, surtax: 0.03,
    point: 242,
    pensionCeil: 9700, pensionCreditPct: 0.07, pensionCreditRate: 0.35,
    khCeil: 15712, employerPensionCeil: 34423,
    niLow: 7703, niCeil: 51910,
    niRates: [0.0104, 0.07], healthRates: [0.0323, 0.0517],
  };

  const fmt = (n) => "₪" + Math.round(n).toLocaleString("he-IL");
  const $ = (s, el = root) => el.querySelector(s);
  const $$ = (s, el = root) => [...el.querySelectorAll(s)];
  const num = (name) => { const el = $(`[name="${name}"]`); const v = parseFloat(String(el && el.value).replace(/,/g, "")); return isFinite(v) && v > 0 ? v : 0; };
  const pick = (name) => { const el = $(`[name="${name}"]:checked`); return el ? el.value : ""; };

  function bracketTax(t) {
    let tax = 0, prev = 0, marginal = Y.brackets[0][1];
    for (const [top, rate] of Y.brackets) {
      if (t > prev) { tax += (Math.min(t, top) - prev) * rate; marginal = rate; }
      prev = top;
    }
    if (t > Y.surtaxFrom) { tax += (t - Y.surtaxFrom) * Y.surtax; marginal += Y.surtax; }
    return { tax, marginal };
  }
  const split = (base, rates) => Math.min(base, Y.niLow) * rates[0] + Math.max(0, Math.min(base, Y.niCeil) - Y.niLow) * rates[1];

  function compute() {
    const gross = pick("type") === "hourly" ? num("hourly") * num("hours") : num("monthly");
    const points = (pick("gender") === "f" ? 2.75 : 2.25) + num("extraPoints");
    const hasPension = pick("pension") === "yes", hasKh = pick("kh") === "yes", hasCar = pick("car") === "yes";
    const pEmp = hasPension ? num("pEmp") / 100 : 0, pEr = hasPension ? num("pEr") / 100 : 0, pSev = hasPension ? num("pSev") / 100 : 0;
    const kEmp = hasKh ? num("kEmp") / 100 : 0, kEr = hasKh ? num("kEr") / 100 : 0;
    const car = hasCar ? num("carValue") : 0;

    const empPension = gross * pEmp, empKh = gross * kEmp;
    const erPension = Math.min(gross, Y.employerPensionCeil) * (pEr + pSev);
    const erKhExempt = Math.min(gross, Y.khCeil) * kEr, erKhTaxed = Math.max(0, gross - Y.khCeil) * kEr;

    const taxable = gross + car + erKhTaxed;
    const { tax: taxBefore, marginal } = bracketTax(taxable);
    const pointsCredit = Math.min(points * Y.point, taxBefore);
    const pensionCreditMax = Math.min(empPension, Math.min(gross, Y.pensionCeil) * Y.pensionCreditPct) * Y.pensionCreditRate;
    const pensionCredit = Math.min(pensionCreditMax, taxBefore - pointsCredit);
    const tax = Math.max(0, taxBefore - pointsCredit - pensionCredit);

    const niBase = gross + car;
    const ni = split(niBase, Y.niRates), health = split(niBase, Y.healthRates);
    const net = gross - tax - ni - health - empPension - empKh;

    return { gross, car, net, tax, ni, health, empPension, empKh, erPension, erKhExempt, erKhTaxed, marginal, pointsCredit, pensionCredit,
      erSaving: (erPension + erKhExempt) * marginal };
  }

  /* ---- wizard ---- */
  const start = $(".calc__start"), wiz = $(".calc__wizard"), res = $(".calc__result");
  const steps = $$(".calc__step"), bar = $(".calc__progress span"), back = $(".calc__back"), next = $(".calc__next"), count = $(".calc__count");
  let i = 0;

  function syncConditional() {
    $$("[data-show-if]").forEach((el) => { const [n, v] = el.dataset.showIf.split("="); el.hidden = pick(n) !== v; });
  }
  function valid(step) {
    let ok = true;
    $$("input[required]", step).forEach((el) => { if (el.closest("[hidden]")) return; if (el.type === "radio") { if (!pick(el.name)) ok = false; } else if (!(num(el.name) > 0)) ok = false; });
    step.classList.toggle("is-invalid", !ok);
    return ok;
  }
  function show(k) {
    i = k;
    steps.forEach((s, j) => { s.hidden = j !== i; });
    bar.style.width = ((i + 1) / steps.length) * 100 + "%";
    count.textContent = `שאלה ${i + 1} מתוך ${steps.length}`;
    back.hidden = i === 0;
    next.textContent = i === steps.length - 1 ? "לתוצאה" : "המשך";
    syncConditional();
    const f = steps[i].querySelector("input:not([type=radio]):not([hidden]), input[type=radio]");
    if (f && !matchMedia("(max-width: 809px)").matches) f.focus({ preventScroll: true });
  }
  function scrollTop() { root.scrollIntoView({ behavior: "smooth", block: "start" }); }

  $(".calc__go").addEventListener("click", () => { start.hidden = true; wiz.hidden = false; res.hidden = true; show(0); scrollTop(); });
  back.addEventListener("click", () => show(Math.max(0, i - 1)));
  wiz.addEventListener("submit", (e) => {
    e.preventDefault();
    if (!valid(steps[i])) return;
    if (i < steps.length - 1) return show(i + 1);
    render(compute()); wiz.hidden = true; res.hidden = false; scrollTop();
  });
  root.addEventListener("change", (e) => {
    syncConditional();
    const step = e.target.closest(".calc__step");
    if (step) step.classList.remove("is-invalid");
    // single-choice questions advance by themselves
    if (e.target.type === "radio" && e.target.closest(".calc__step") && e.target.dataset.auto !== undefined) setTimeout(() => wiz.requestSubmit(), 180);
  });
  $(".calc__edit").addEventListener("click", () => { res.hidden = true; wiz.hidden = false; show(0); scrollTop(); });
  $(".calc__restart").addEventListener("click", () => { wiz.reset(); res.hidden = true; wiz.hidden = true; start.hidden = false; scrollTop(); });

  function render(r) {
    const set = (k, v) => { const el = $(`[data-r="${k}"]`); if (el) el.textContent = v; };
    const row = (k, on) => { const el = $(`[data-row="${k}"]`); if (el) el.hidden = !on; };
    set("net", fmt(r.net)); set("gross", fmt(r.gross));
    set("tax", fmt(r.tax)); set("ni", fmt(r.ni)); set("health", fmt(r.health));
    set("empPension", fmt(r.empPension)); set("empKh", fmt(r.empKh)); set("car", fmt(r.car));
    set("marginal", Math.round(r.marginal * 100) + "%");
    row("empPension", r.empPension > 0); row("empKh", r.empKh > 0); row("car", r.car > 0);

    set("sPoints", fmt(r.pointsCredit)); set("sPension", fmt(r.pensionCredit)); set("sEmployer", fmt(r.erSaving));
    row("sPension", r.pensionCredit > 0); row("sEmployer", r.erSaving > 0);
    set("sTotal", fmt(r.pointsCredit + r.pensionCredit + r.erSaving));
    set("saved", fmt(r.empPension + r.erPension + r.empKh + r.erKhExempt + r.erKhTaxed));
    row("saved", r.empPension + r.erPension + r.empKh + r.erKhExempt > 0);
    row("khNote", r.erKhTaxed > 0); set("khTaxed", fmt(r.erKhTaxed));

    const parts = [["net", r.net], ["tax", r.tax], ["ni", r.ni + r.health], ["pension", r.empPension], ["kh", r.empKh]];
    const total = parts.reduce((a, [, v]) => a + Math.max(0, v), 0) || 1;
    parts.forEach(([k, v]) => {
      const seg = $(`.calc__bar [data-seg="${k}"]`), leg = $(`.calc__legend [data-seg="${k}"]`);
      const pct = Math.max(0, v) / total * 100;
      seg.style.width = pct + "%"; seg.hidden = pct === 0; leg.hidden = pct === 0;
      leg.querySelector("b").textContent = Math.round(pct) + "%";
    });
  }
})();
