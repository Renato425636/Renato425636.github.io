# Renato425636.github.io

Personal site of Renato Assis Schiavon Parente, Senior Data Engineer. Live at https://renato425636.github.io/.

Static HTML, CSS and a small vanilla JS file. No build step, no framework, no cookies, trackers or analytics. Fonts are self-hosted.

```
index.html        page content, English and Portuguese side by side (<span lang="en"> / <span lang="pt-BR">)
styles.css        design tokens (see DESIGN.md), light and dark themes, layout
main.js           language and theme toggles, generated guilloche seals and linework
DESIGN.md         design system: tokens, components, rules
PRODUCT.md        who the site is for and the content rules
404.html          sends visitors (including the old /analytics-repo/ path) to the home page
cv-renato-parente-{en,pt}.pdf   CV downloads
scripts/shot.mjs  Playwright screenshots at 1440px and 390px, light and dark
```

Run locally: `python3 -m http.server 8000` and open http://localhost:8000.

Content rules: experience facts come only from the CV; improvement metrics are written as percentages exactly as in the CV; private repositories and employer clients are never named; no phone number anywhere.
