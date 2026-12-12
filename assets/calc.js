/* Net-salary calculator (wizard) — salary-calculator page only.
   Income-tax figures: Israel Tax Authority, monthly deductions booklet 2026
   (brackets, credit point, pension and study-fund ceilings, car-benefit rules,
   phone value, beneficiary settlements in settlements-2026.js).
   Credit points by child age, discharged soldiers, degrees and reserve service:
   published rules for 2026. National Insurance / health: 2026 employee rates.
   A trial calculation only — the employer computes the actual payslip by law. */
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
    car: { rate: 0.0248, priceCeil: 596860, reduce: { regular: 0, hybrid: 580, plugin: 1150, electric: 1380 } },
    phone: 115,
    donation: { rate: 0.35, minYear: 207, maxShare: 0.30 },
    // points per child by age band in the tax year: [born this year, 1-2, 3, 4-5, 6-17, 18]
    kids: { f: [2.5, 4.5, 3.5, 2.5, 2, 0.5], m: [2.5, 4.5, 3.5, 2.5, 1, 0] },
  };
  const KID_FIELDS = ["k0", "k12", "k3", "k45", "k617", "k18"];
  const SETTLE = window.SETTLEMENTS_2026 || {};

  const int = (n) => Math.round(n).toLocaleString("he-IL");
  const fmt = (n) => "₪" + int(n);
  const $ = (s, el = root) => el.querySelector(s);
  const $$ = (s, el = root) => [...el.querySelectorAll(s)];
  const num = (name) => { const el = $(`[name="${name}"]`); const v = parseFloat(String(el && el.value).replace(/,/g, "")); return isFinite(v) && v > 0 ? v : 0; };
  const pick = (name) => { const el = $(`[name="${name}"]:checked`); return el ? el.value : ""; };
  const checked = (name) => { const el = $(`[name="${name}"]`); return !!(el && el.checked); };
  const detailed = () => pick("mode") === "detailed";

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

  function reservePoints(days) {
    if (days < 30) return 0;
    if (days < 40) return 0.5;
    if (days < 50) return 0.75;
    return Math.min(4, 1 + 0.25 * Math.floor((days - 50) / 5));
  }

  function carValue() {
    const c = pick("car");
    if (c === "known") return num("carValue");
    if (c === "estimate") {
      const v = Math.min(num("carPrice"), Y.car.priceCeil) * Y.car.rate - (Y.car.reduce[pick("carType")] || 0);
      return Math.max(0, v);
    }
    return 0;
  }

  function inputs() {
    const hourly = pick("type") === "hourly";
    const g = pick("gender") === "f" ? "f" : "m";
    const d = detailed();
    const kids = KID_FIELDS.reduce((a, k, j) => a + num(k) * Y.kids[g][j], 0);
    let extra = 0;
    if (d) {
      if (checked("xSoldier")) extra += pick("soldierType") === "partial" ? 1 : 2;
      if (checked("xDegree")) extra += pick("degreeType") === "ma" ? 0.5 : 1;
      if (checked("xReserve")) extra += reservePoints(num("reserveDays"));
      if (checked("xDisabled")) extra += 2 * num("disabledKids");
      if (checked("xOther")) extra += num("otherPoints");
    }
    const settle = SETTLE[($('[name="city"]').value || "").trim()] || null;
    return {
      hourly, rate: num("hourly"), hours: num("hours"),
      gross: hourly ? num("hourly") * num("hours") : num("monthly"),
      basePoints: g === "f" ? 2.75 : 2.25, kidsPoints: kids, extraPoints: extra,
      settle,
      pension: pick("pension") === "yes", pEmp: num("pEmp") / 100, pEr: num("pEr") / 100, pSev: num("pSev") / 100,
      kh: pick("kh") === "yes", kEmp: num("kEmp") / 100, kEr: num("kEr") / 100,
      car: carValue(), carEstimated: pick("car") === "estimate",
      bonus: d && checked("xBonus") ? num("bonus") : 0,
      phone: d && checked("xPhone") ? Y.phone : 0,
      donation: d && checked("xDonation") ? num("donation") : 0,
      secondJob: d && checked("xSecond"),
    };
  }

  function compute(x) {
    const { gross, bonus, car, phone } = x;
    const empPension = x.pension ? gross * x.pEmp : 0, empKh = x.kh ? gross * x.kEmp : 0;
    const erBase = Math.min(gross, Y.employerPensionCeil);
    const erTag = x.pension ? erBase * x.pEr : 0, erSev = x.pension ? erBase * x.pSev : 0;
    const erKhExempt = x.kh ? Math.min(gross, Y.khCeil) * x.kEr : 0, erKhTaxed = x.kh ? Math.max(0, gross - Y.khCeil) * x.kEr : 0;

    const taxable = gross + bonus + car + phone + erKhTaxed;
    const { tax: taxBefore, marginal } = bracketTax(taxable);
    let left = taxBefore;
    const take = (v) => { const t = Math.max(0, Math.min(v, left)); left -= t; return t; };
    const points = x.basePoints + x.kidsPoints + x.extraPoints;
    const pointsCredit = take(points * Y.point);
    const settleCredit = take(x.settle ? x.settle[0] / 100 * Math.min(taxable, x.settle[1] / 12) : 0);
    const pensionCredit = take(Math.min(empPension, Math.min(gross, Y.pensionCeil) * Y.pensionCreditPct) * Y.pensionCreditRate);
    const donationCredit = take(x.donation * 12 >= Y.donation.minYear ? Y.donation.rate * Math.min(x.donation, Y.donation.maxShare * taxable) : 0);
    const tax = left;

    const niBase = gross + bonus + car + phone;
    const ni = split(niBase, Y.niRates), health = split(niBase, Y.healthRates);
    const net = gross + bonus - tax - ni - health - empPension - empKh;

    return { ...x, net, tax, ni, health, empPension, empKh, erTag, erSev, erKhExempt, erKhTaxed, marginal, points,
      pointsCredit, settleCredit, pensionCredit, donationCredit,
      erSaving: (erTag + erSev + erKhExempt) * marginal };
  }

  /* ---- wizard ---- */
  const start = $(".calc__start"), wiz = $(".calc__wizard"), res = $(".calc__result");
  const allSteps = $$(".calc__step"), bar = $(".calc__progress span"), back = $(".calc__back"), next = $(".calc__next"), count = $(".calc__count");
  let cur = allSteps[0];

  const stepOn = (s) => !s.dataset.stepIf || pick(s.dataset.stepIf.split("=")[0]) === s.dataset.stepIf.split("=")[1];
  const steps = () => allSteps.filter(stepOn);

  function syncConditional() {
    $$("[data-show-if]").forEach((el) => {
      const spec = el.dataset.showIf;
      el.hidden = spec.includes("=") ? pick(spec.split("=")[0]) !== spec.split("=")[1] : !checked(spec);
    });
  }
  function valid(step) {
    let ok = true;
    $$("input[required]", step).forEach((el) => {
      if (el.closest("[hidden]")) return;
      if (el.type === "radio") { if (!pick(el.name)) ok = false; }
      else if (!(num(el.name) > 0)) ok = false;
    });
    const city = $('[name="city"]', step);
    if (city && city.value.trim() && !SETTLE[city.value.trim()]) ok = false;
    step.classList.toggle("is-invalid", !ok);
    return ok;
  }
  function show(step) {
    cur = step;
    const list = steps(), k = list.indexOf(step);
    allSteps.forEach((s) => { s.hidden = s !== step; });
    bar.style.width = ((k + 1) / list.length) * 100 + "%";
    count.textContent = `שאלה ${k + 1} מתוך ${list.length}`;
    back.hidden = k === 0;
    next.textContent = k === list.length - 1 ? "לתוצאה" : "המשך";
    syncConditional();
    const f = step.querySelector("input:not([type=radio]):not([type=checkbox]), input[type=radio]");
    if (f && !matchMedia("(max-width: 809px)").matches) f.focus({ preventScroll: true });
  }
  const scrollTop = () => root.scrollIntoView({ behavior: "smooth", block: "start" });

  $(".calc__go").addEventListener("click", () => { start.hidden = true; wiz.hidden = false; res.hidden = true; show(steps()[0]); scrollTop(); });
  back.addEventListener("click", () => { const l = steps(); show(l[Math.max(0, l.indexOf(cur) - 1)]); });
  wiz.addEventListener("submit", (e) => {
    e.preventDefault();
    if (!valid(cur)) return;
    const l = steps(), k = l.indexOf(cur);
    if (k < l.length - 1) return show(l[k + 1]);
    render(); wiz.hidden = true; res.hidden = false; scrollTop();
  });
  root.addEventListener("change", (e) => {
    syncConditional();
    const step = e.target.closest(".calc__step");
    if (step) step.classList.remove("is-invalid");
    if (e.target.type === "radio" && e.target.dataset.auto !== undefined) setTimeout(() => wiz.requestSubmit(), 180);
  });
  $(".calc__edit").addEventListener("click", () => { res.hidden = true; wiz.hidden = false; show(steps()[0]); scrollTop(); });
  $(".calc__restart").addEventListener("click", () => { wiz.reset(); res.hidden = true; wiz.hidden = true; start.hidden = false; scrollTop(); });

  // city suggestions
  const dl = document.getElementById("calc-cities");
  if (dl) dl.innerHTML = Object.keys(SETTLE).sort((a, b) => a.localeCompare(b, "he")).map((n) => `<option value="${n}">`).join("");

  /* ---- result ---- */
  function render() {
    const x = inputs(), r = compute(x);
    const set = (k, v) => { $$(`[data-r="${k}"]`).forEach((el) => { el.textContent = v; }); };
    const row = (k, on) => { $$(`[data-row="${k}"]`).forEach((el) => { el.hidden = !on; }); };

    set("net", fmt(r.net)); set("gross", fmt(r.gross + r.bonus));
    set("marginal", Math.round(r.marginal * 100) + "%");

    // savings
    set("sPoints", fmt(r.pointsCredit)); set("sSettle", fmt(r.settleCredit)); set("sPension", fmt(r.pensionCredit));
    set("sDonation", fmt(r.donationCredit)); set("sEmployer", fmt(r.erSaving));
    row("sSettle", r.settleCredit > 0); row("sPension", r.pensionCredit > 0); row("sDonation", r.donationCredit > 0); row("sEmployer", r.erSaving > 0);
    set("sTotal", fmt(r.pointsCredit + r.settleCredit + r.pensionCredit + r.donationCredit + r.erSaving));
    const savedFunds = r.empPension + r.erTag + r.erSev + r.empKh + r.erKhExempt + r.erKhTaxed;
    set("saved", fmt(savedFunds)); row("saved", savedFunds > 0);
    row("khNote", r.erKhTaxed > 0); set("khTaxed", fmt(r.erKhTaxed));
    set("points", String(Math.round(r.points * 100) / 100));

    // car cost box
    row("carBox", r.car > 0);
    if (r.car > 0) {
      const noCar = compute({ ...x, car: 0 });
      const carTax = r.tax - noCar.tax, carNi = (r.ni + r.health) - (noCar.ni + noCar.health);
      set("carValue", fmt(r.car) + (x.carEstimated ? "*" : ""));
      set("carTax", fmt(carTax)); set("carNi", fmt(carNi));
      set("carCost", fmt(carTax + carNi)); set("carYear", fmt((carTax + carNi) * 12));
      row("carStar", x.carEstimated);
    }
    // bonus box
    row("bonusBox", r.bonus > 0);
    if (r.bonus > 0) {
      const noBonus = compute({ ...x, bonus: 0 });
      set("bonus", fmt(r.bonus)); set("bonusNet", fmt(r.net - noBonus.net));
    }
    row("secondJob", x.secondJob);

    // payslip
    const pay = [
      [x.hourly ? `שכר לפי שעה (${int(x.hours)} × ${int(x.rate)})` : "שכר יסוד", r.gross],
      ["בונוס / מענק", r.bonus], ["שווי רכב" + (x.carEstimated ? "*" : ""), r.car], ["שווי טלפון נייד", r.phone],
    ].filter(([, v]) => v > 0);
    const ded = [
      ["מס הכנסה", r.tax], ["ביטוח לאומי", r.ni], ["מס בריאות", r.health],
      ["פנסיה (עובד)", r.empPension], ["קרן השתלמות (עובד)", r.empKh],
      ["ניכוי שווי רכב", r.car], ["ניכוי שווי טלפון", r.phone],
    ].filter(([n, v]) => v > 0 || n === "מס הכנסה");
    const lines = (a) => a.map(([n, v]) => `<div class="slip__line"><span>${n}</span><b>${int(v)}</b></div>`).join("");
    const payTotal = pay.reduce((a, [, v]) => a + v, 0), dedTotal = ded.reduce((a, [, v]) => a + v, 0);
    $(".slip__pay").innerHTML = lines(pay) + `<div class="slip__line slip__line--total"><span>סה״כ תשלומים</span><b>${int(payTotal)}</b></div>`;
    $(".slip__ded").innerHTML = lines(ded) + `<div class="slip__line slip__line--total"><span>סה״כ ניכויים</span><b>${int(dedTotal)}</b></div>`;
    set("slipNet", int(payTotal - dedTotal));
    const er = [["פנסיה: תגמולים", r.erTag], ["פנסיה: פיצויים", r.erSev], ["קרן השתלמות", r.erKhExempt + r.erKhTaxed]].filter(([, v]) => v > 0);
    $(".slip__er").innerHTML = er.length ? er.map(([n, v]) => `<span>${n}: <b>${int(v)}</b></span>`).join("") : "<span>אין</span>";
    set("slipTaxable", int(r.gross + r.bonus + r.car + r.phone + r.erKhTaxed));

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
