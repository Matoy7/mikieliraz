# אלירז מיכאל ושות׳ — משרד רואי חשבון

Static website (HTML/CSS, no build step), rebuilt from the Framer site.

- `index.html` — home page
- `insights/<slug>/index.html` — the three guide pages
- `assets/styles.css`, `assets/form.js`

Every push to `main` deploys to GitHub Pages via `.github/workflows/deploy.yml`.

## Contact form
Set `FORM_ENDPOINT` in `assets/form.js` to a form backend (Formspree, Web3Forms, etc.) to start receiving submissions.
