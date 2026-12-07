# אלירז מיכאל ושות׳ — משרד רואי חשבון

Static website (HTML/CSS, no build step), rebuilt from the Framer site.

- `index.html` — home page
- `insights/<slug>/index.html` — the three guide pages
- `assets/styles.css`, `assets/form.js`

Every push to `main` deploys to GitHub Pages via `.github/workflows/deploy.yml`. The workflow replaces `?v=dev` on CSS/JS links with the commit hash so browsers always load the latest files.

## Contact form
Set `FORM_ENDPOINT` in `assets/form.js` to a form backend (Formspree, Web3Forms, etc.) to start receiving submissions.
