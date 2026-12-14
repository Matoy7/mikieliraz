/* Turns tools/print/year-end-2026.html (written by build.py) into the downloadable
   assets/files/year-end-2026.pdf. Run after changing the year-end topics:
     python3 tools/build.py && node tools/make-year-end-pdf.js
   Needs Playwright with Chromium. */
const { chromium } = require("playwright");
const path = require("path");
const { pathToFileURL } = require("url");

const ROOT = path.resolve(__dirname, "..");
const SRC = path.join(ROOT, "tools/print/year-end-2026.html");
const OUT = path.join(ROOT, "assets/files/year-end-2026.pdf");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(pathToFileURL(SRC).href, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: "print" });
  await page.pdf({
    path: OUT,
    format: "A4",
    printBackground: true,
    preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: "<span></span>",
    footerTemplate:
      '<div dir="rtl" style="width:100%;font-size:9px;color:#777;padding:0 14mm;display:flex;justify-content:space-between;font-family:Arial,sans-serif">' +
      '<span>אלירז ושות׳ רואי חשבון · 04-8732323 · eliraz.co.il</span>' +
      '<span>עמוד <span class="pageNumber"></span> מתוך <span class="totalPages"></span></span></div>',
  });
  await browser.close();
  console.log("wrote", path.relative(ROOT, OUT));
})();
