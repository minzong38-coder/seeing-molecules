# Seeing Molecules Simulations

Interactive simulations for the YouTube channel 看見分子 Seeing Molecules (@SeeingMolecules).
Home / 目錄頁: https://minzong38-coder.github.io/seeing-molecules/

Anyone can open these pages without logging in. 任何人不需登入即可開啟。

## Layout
- `index.html` : the hub (目錄頁). Simulations are listed in the `SIMS` array; categories in `CATS`.
- `<slug>/index.html` : one simulation per folder. Public URL = `https://minzong38-coder.github.io/seeing-molecules/<slug>/`
- `URLS.tsv` : slug, public URL, old claude.ai artifact URL.
- `VIDEOS.tsv` : slug and the public YouTube video its header button opens. Pages not listed link to the channel.

## Rules (do not break)
1. A slug is permanent once its URL is in a YouTube description. Never rename or delete a folder; update the file in place.
2. Slugs: lowercase English words joined by hyphens, describing the topic (e.g. `ion-trap`, `beer-lambert`). No numbers like 互動45, no Chinese.
3. Each page must be a single self-contained HTML file (inline CSS/JS; external Google Fonts or CDN is fine). No claude.ai-only APIs (`window.claude`, artifact storage).
4. Link back to the hub with the full URL `https://minzong38-coder.github.io/seeing-molecules/`, not a claude.ai link.
5. Bilingual pages: `#zh` / `#en` in the URL selects the language.

## How to publish a new simulation
1. Write the page as `<slug>/index.html`. If it starts as a fragment (no `<html>`), wrap it:
   `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body> ... </body></html>`
2. Add one object to `SIMS` in `index.html`: `{ cat:"ms", group:"ion", url:A+"<slug>/", added:"YYYY-MM", bi:true, en:{...}, zh:{...} }`.
   Add a new category/group to `CATS` if needed.
3. Add a line to `URLS.tsv`.
4. Run `python3 tools/watch_button.py` to add the header video button. When a video goes public, add it to `VIDEOS.tsv` and run it again.
5. Run `node tools/build_static_list.mjs` to refresh the plain link list in `index.html` and `sitemap.xml`.
6. Commit and push to `main`. GitHub Pages redeploys in about one minute.
7. Open the new URL in a private window to confirm it loads without login, then put that URL in the upload text (上傳文字.txt).
