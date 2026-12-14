# אלירז ושות׳ רואי חשבון

Hebrew RTL website for the firm. Plain HTML/CSS/JS with no runtime dependencies, in an Accora-inspired editorial design.

## Structure
- `tools/build.py` generates every page (`index.html`, `year-end-2026/index.html`, `old-age-pension/index.html`, `insights/*/index.html`, `404.html`) from one template, so the header, footer and head stay identical. **Edit content there, then run `python3 tools/build.py`.**
- `assets/styles.css`: the design system (colors, type, sections, responsive, motion).
- `assets/vendor/lenis.min.js`: Lenis smooth scroll (v1.3.30, MIT). It's initialized in `main.js` and turned off for visitors who prefer reduced motion. Touch scrolling stays native, and `#anchor` links glide to the section with the header offset taken from CSS `scroll-padding-top`.
- `assets/main.js`: header on scroll, reveal animations, the hero video loader, and the contact form (opens the visitor's email app addressed to office@eliraz.co.il).
- Fonts (Google Fonts): Heebo ExtraBold 800 for primary headlines and the brand name; Assistant 600 for secondary headings; Assistant 400 for body text, subtitles and UI.
- `assets/img/`, `assets/icons/`: the logo, photos and icons from the original site (Matoy7/miki-eliraz), optimized as WebP/JPEG at 960/1600px.

## Design system (recreated from the Accora reference, mirrored for RTL)
- **Palette:** #111111 ink, #F7F2EB cream, #F1EADE sand, #FEE600 yellow accent, #575757 grey, white.
- **Type:** Heebo 800 for headlines, at 68 / 50 / 40px (h1 / h2 / h3). Assistant 600 for 28 / 22 / 18px headings, Assistant 400 for 16px body text. Breakpoints at 1199 and 809px.
- **Layout:** a 1200px container, a fixed 57px dark header with rounded bottom corners, a 600px video hero, and section rhythm taken from the reference.
- **Effects** (in `assets/main.js`):
  - Lenis smooth scroll;
  - headings reveal word by word with a blur, and blocks fade up;
  - the audience cards rise in, and the Mission sheet stays sticky while About slides over it;
  - the services panel stays sticky while scrolling advances the tabs;
  - the "why" cards stick in place and fan out with scroll, and the process ticks light up in sequence;
  - a client-type marquee and a FAQ accordion.
- **Content:** all copy is in `tools/build.py` (HERO_LIST, SERVICES, AUDIENCE, WHY, FAQ). There are no invented statistics or testimonials.
- **Landing page:** no navigation menu and no links to the guides. The only links are contact actions: "יצירת קשר" dials the office (`tel:`), the email opens the mail app (`mailto:`), and the address opens Waze. The guide pages under `insights/` are still generated but are not linked from the home page. The one exception is the translucent "המלצות סוף שנה" card beside the hero contact button, which links to the year-end page `year-end-2026/` (content in `YEAR_END` in `tools/build.py`; amounts and rates for tax year 2026 were supplied by the firm). The "ביטוח לאומי" item in the hero list and the fifth service tab link to the old-age pension guide `old-age-pension/` (content in `OAP`; text and 2026 amounts supplied by the firm, internal research notes left out).
- **Founded seal:** the yellow "נוסד 1986 · 40 שנות ניסיון" seal next to the hero experience line is an inline SVG (`SEAL` in `tools/build.py`).

## Hero video
Current clip: "A Person Writing in a Paper while Working" by RDNE Stock project on Pexels, under the Pexels License (free for commercial use): https://www.pexels.com/video/a-person-writing-in-a-paper-while-working-8124023/

Encoded with:
`MOBILE_HEIGHT=1700 FOCUS_Y=100 tools/encode-hero-video.sh <clip.mp4> 40`

The script needs ffmpeg and writes to `assets/video/`:
- `hero-1080.webm` (VP9) and `hero-1080.mp4` (H.264): desktop and tablet, 1920×1080, no audio, faststart.
- `hero-mobile.mp4`: a 720×1280 crop on the hand and pen.
- `hero-poster.jpg` and `hero-poster-mobile.jpg`: the first frames.

The loop is seamless: the last second crossfades into the opening frames.

To swap the clip, run the script on a new source, set `HERO_VIDEO = True` in `tools/build.py`, rebuild and push. On screens wider than 860px, the frame is enlarged from its right edge (`--hero-video-scale` in `assets/styles.css`) so the subject sits left of the text.

Behavior: the video is muted, loops, plays inline and has no controls. It loads after the page has loaded and fades in on its first played frame. Visitors with reduced motion or Save-Data enabled, and browsers that block autoplay, keep the poster.

## Deploy
Every push to `main` deploys to GitHub Pages through `.github/workflows/deploy.yml`. The site is served at https://eliraz.co.il/ (custom domain on GitHub Pages; the domain's mail and DNS stay at the Plesk host). Root-relative paths, such as those in `404.html`, assume the site is at the domain root. The workflow replaces `?v=dev` on CSS/JS links with the commit hash, so visitors always get the latest files.

## Inner pages
Guides: `year-end-2026/`, `old-age-pension/`, `car-benefit/` (linked from "שווי רכב"), `osek-patur-2026/` (linked from "עוסק פטור" in the hero list) and `insights/*`. Every inner page has a "חזרה לדף הראשי" link above the title and a back button next to "יצירת קשר" at the bottom; the header logo links home on every page.

## Page dates
Every page with figures shows `page_dates(published, updated)` under its title: "פורסם באתר" never changes; set "עודכן לאחרונה" to the day of any content change.

## Search engines
`tools/build.py` also writes `sitemap.xml` (every public page) and `robots.txt` (allows crawling and points to the sitemap). Add a new page to the `pages` list at the end of the build script. The `google-site-verification` meta tag in `head()` proves ownership in Google Search Console: keep it.

## Page-view statistics

Every page loads Cloudflare Web Analytics (cookie-free, no consent banner needed). The snippet is `ANALYTICS` in `tools/build.py`; view the numbers in the Cloudflare dashboard under Web Analytics → eliraz.co.il.

## קובץ ה־PDF של המלצות סוף השנה וקוד ה־QR
- **PDF:** כל 19 הנושאים בקובץ אחד, `assets/files/year-end-2026.pdf`. בכל שינוי בנושאי סוף השנה צריך לעדכן את `YEAR_END_UPDATED` ולהפיק את הקובץ מחדש:
  `python3 tools/build.py && node tools/make-year-end-pdf.js`
- **QR:** מוביל לדף הראשי (https://eliraz.co.il/), בקבצים `assets/img/qr-eliraz.svg` ו־`assets/img/qr-eliraz.png`. להפקה מחדש:
  `pip install segno && python3 tools/make-qr.py`
