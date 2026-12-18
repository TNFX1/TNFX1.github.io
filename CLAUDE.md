# PrivaApps site: design rules

Build: `python3 build.py` writes index.html (EN), tr.html (TR), the app pages privavault/ privablock/ privaclean/ (index.html EN, tr.html TR each), 404.html, sitemap.xml and robots.txt. It reads the latest PrivaVault/PrivaClean releases from the GitHub API, so rebuild after each release; bump `BLOCK_VER` by hand for PrivaBlock. Styles in site.css, behaviour in site.js. `_config.yml` keeps CLAUDE.md, PRODUCT.md, build.py and the tool folders off the public site.
Never push to TNFX1/TNFX1.github.io without the owner's OK. The previous dark iteration with the live 3D hedgehog is kept on the local branch `koyu-tema`.

## Look (owner-approved direction, 2026-12-18; replaces the one-navy-ground look of 2026-12-12)
- Home page order: blue hero, the PrivaApps logo exactly as img/logo.svg (no tile behind it, a navy contour so it does not melt into the blue) shown whole above the apps strip (on phones above the headline); one navy strip with the three apps (on phones a compact link list); the app spreads in the order PrivaVault, PrivaBlock, PrivaClean (text/art, art/text, text/art); the promise words; FAQ; "Install on your computer" with direct per-OS downloads; footer. Nav, hero apps, footer and download cards follow the same Vault, Block, Clean order.
- Each app has its own facet-field ground: PrivaVault #1f2f52, PrivaBlock #193288, PrivaClean #0e5852 (`field-vault/block/clean.svg`), with its emblem large and faint behind the screen (`mark()`), turning slowly as it scrolls. The screen must leave the emblem visible. Hero and promise band blue #2f5bea; FAQ and close navy #172238. Raised parts (download cards) #1d2a44. No white or light surfaces anywhere: the owner does not want white flashes while scrolling.
- Accent on navy: light blue #8aa6ff. Type: IBM Plex Sans only (brand).
- App pages (/privavault/ …, owner asked 2026-12-18 for "sitenin içinde başka bölgeler"): the app's spread with an h1 and a before/after demo, "How it works" in three steps (PrivaBlock's beside its A–F popup), that app's own questions, its own download card. Nav, hero app names and footer app links go straight to these pages, not to home anchors. Each page has its own link-preview card `img/(tr/)share-priva<app>.jpg`.
- Before/after (`data-cleaner` + toggle, wipes once by itself) only on the app pages: PrivaVault unlocked → locked, PrivaBlock a sample news page with ads and a cookie banner → clean, PrivaClean before → after. The home page shows plain screens.
- Screenshots are dark, 2x, captured headless from the apps' own UIs with mock data, and per language: `img/<file>` English, `img/tr/<file>` Turkish (`localize()` picks it and adds a content hash to each .webp). PrivaVault and PrivaClean wide shots are the same size (1400x1043); phones get the tall crops (`vault-phone`, `clean-before/after`) through `<picture>`.
- Facet fields (build.py `field()`, the logo's 60° triangle lattice) on the hero, the app grounds, the promise band and the close section; glints are quick and visible (owner found the slow ones dull).
- Promise band: blue facet field, the words as tilted white/navy label strips that drop in one by one (owner liked this from the live site).
- Motion: hero entrance, hedgehog tilts toward the pointer, app screens slide in from their side, emblems fade in and turn, download cards rise, before/after wipe. All of it off under reduced motion.
- Copy that was reviewed and kept: h1 "Herkes için kolay gizlilik." / "Easy privacy for everyone." (owner picked it 2026-12-18), nav button "İndir" (not "al"), "hesap gerektirmez", close "Bilgisayarına kur", footer "Verilerin sende kalır.", "Daha fazlası" links from the home spreads to the app pages. Download buttons go to `#get-…` cards, never straight to a GitHub releases page.
- Keep Lighthouse at 100 (99 performance on an app page is the simulated-throttle floor for its big first image).

## Never
- Gradients, glows, coloured shadows, blur/glass, dot grids, gradient text, one accented word in a headline.
- Paper/fold effects: paper textures, zigzag edges, rotated screenshot sheets, folding animations (the owner rejected the paper theme; facet fields and promise strips are the exceptions the owner asked back for).
- Alternating light and dark sections; light screenshots on the page.
- Pill badges, fake window dots, "A · B" meta strings, all-caps eyebrow labels, emoji icons, hard offset shadows.

## Loop
After every visual change, screenshot desktop (1440) and mobile (390) headless, both languages, and compare before calling it done.
