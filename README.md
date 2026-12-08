# אלירז מיכאל ושות' — משרד רואי חשבון

Hebrew RTL website for the firm. Plain HTML/CSS/JS with no runtime dependencies, in an Accora-inspired editorial design.

## Structure
- `tools/build.py` generates every page (`index.html`, `insights/*/index.html`, `404.html`) from one template, so the header, footer and head stay identical. **Edit content there, then run `python3 tools/build.py`.**
- `assets/styles.css`: the design system (colors, type, sections, responsive, motion).
- `assets/main.js`: header on scroll, reveal animations, the hero video loader, and the contact form (opens the visitor's email app addressed to office@eliraz.co.il).
- Fonts (Google Fonts): Heebo ExtraBold 800 for primary headlines and the brand name; Assistant 600 for secondary headings; Assistant 400 for body text, subtitles and UI.
- `assets/img/`, `assets/icons/`: the logo, photos and icons from the original site (Matoy7/miki-eliraz), optimized as WebP/JPEG at 960/1600px.

## Hero video
1. Add an MP4 (H.264, ~10–15s loop, ≤ 4 MB, 1920×1080) at `assets/video/hero.mp4`.
2. Set `HERO_VIDEO = "assets/video/hero.mp4"` in `tools/build.py` and rebuild.

Until a video is set, the hero shows the office photo. The video is skipped for visitors with reduced-motion or Save-Data enabled.

## Deploy
Every push to `main` deploys to GitHub Pages through `.github/workflows/deploy.yml`. The workflow replaces `?v=dev` on CSS/JS links with the commit hash, so visitors always get the latest files.
