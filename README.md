# אלירז מיכאל ושות' — משרד רואי חשבון

Hebrew RTL website for the firm. Plain HTML/CSS/JS with no runtime dependencies, in an Accora-inspired editorial design.

## Structure
- `tools/build.py` generates every page (`index.html`, `insights/*/index.html`, `404.html`) from one template, so the header, footer and head stay identical. **Edit content there, then run `python3 tools/build.py`.**
- `assets/styles.css`: the design system (colors, type, sections, responsive, motion).
- `assets/vendor/lenis.min.js`: Lenis smooth scroll (v1.3.30, MIT). It's initialized in `main.js` and turned off for visitors who prefer reduced motion. Touch scrolling stays native, and `#anchor` links glide to the section with the header offset taken from CSS `scroll-padding-top`.
- `assets/main.js`: header on scroll, reveal animations, the hero video loader, and the contact form (opens the visitor's email app addressed to office@eliraz.co.il).
- Fonts (Google Fonts): Heebo ExtraBold 800 for primary headlines and the brand name; Assistant 600 for secondary headings; Assistant 400 for body text, subtitles and UI.
- `assets/img/`, `assets/icons/`: the logo, photos and icons from the original site (Matoy7/miki-eliraz), optimized as WebP/JPEG at 960/1600px.

## Design system (all values are tokens at the top of `assets/styles.css`)
- **Colors:** navy `#172B40`, champagne gold `#D6AD68` (accent only: primary CTA, rules, highlights), white, warm off-white `#F5F1E9`, warm gray `#E2DED6` (lines and borders). Muted text uses navy or white at reduced opacity, never a new color.
- **Type:** Heebo 800 for the hero, brand name and section headings (`.display`, `.h2`); Assistant 600 for secondary headings (`.h3`); Assistant 400 for body text and subtitles; Assistant 500/600 for UI.
- **Spacing:** a 4/8px scale, `--s-1` … `--s-12`. Sections share `--section` padding, and every heading block sits `--head-gap` above its content.
- **Layout:** a 1240px container on a 12-column grid with a `--grid-gap` gutter.
- **Shape:** one radius (`--radius`, 6px) for cards, images and inputs; pill buttons; one shadow (`--shadow`).
- **Components:** `.section-head` (eyebrow + heading); `.btn` (gold), `.btn--navy`, `.btn--outline`, in sizes `--sm`/`--lg`; `.icon--*` (the original site's icons, colored with currentColor).
- **Breakpoints:** 1080, 860 and 560px.

## Hero video (Envato)
1. Download the clip from Envato (the highest-quality MP4 your license allows).
2. Run `tools/encode-hero-video.sh <clip.mp4> [focus-x%] [start-sec] [duration-sec]`. Requires ffmpeg. It writes to `assets/video/`:
   - `hero-1080.mp4` (H.264) and `hero-1080.webm` (VP9): desktop and tablet, 1920×1080, no audio, faststart.
   - `hero-mobile.mp4`: a 720×1280 vertical crop centered on `focus-x%`. Point that at the hands and documents.
   - `hero-poster.jpg` and `hero-poster-mobile.jpg`: the first frames, shown instantly and as the fallback.
3. Set `HERO_VIDEO = True` in `tools/build.py`, run `python3 tools/build.py`, and push.
4. If the subject sits off-center on wide screens, adjust `--hero-focus-x` on `.hero__media` in `assets/styles.css`.

Behavior: the video is muted, loops, plays inline and has no controls. It starts loading after the page has loaded and fades in only once frames are actually playing. Visitors with reduced motion or Save-Data enabled, and browsers that block autoplay, keep the poster. Until a video is set, the hero shows the office photo.

## Deploy
Every push to `main` deploys to GitHub Pages through `.github/workflows/deploy.yml`. The workflow replaces `?v=dev` on CSS/JS links with the commit hash, so visitors always get the latest files.
