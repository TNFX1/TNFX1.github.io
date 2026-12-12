# PrivaApps site: design rules

Build: `python3 build.py` writes index.html (EN) and tr.html (TR) from build.py (it reads the latest PrivaVault/PrivaClean release assets from the GitHub API, so rebuild after each release). Styles in site.css, behaviour in site.js.
Never push to TNFX1/TNFX1.github.io without the owner's OK. The previous dark iteration with the live 3D hedgehog is kept on the local branch `koyu-tema`.

## Look (owner-approved direction, 2026-12-12)
- Layout of the live site: blue hero with the big hedgehog shown whole, nose included, above the apps strip (on phones it sits above the headline), one navy strip with the three apps, the three app spreads, the promise words, FAQ, "Install on your computer" with direct per-OS downloads, footer.
- Grounds: blue #2f5bea for the hero and the promise band, otherwise ONE navy #172238 ground to the end; sections part by hairlines (#2c3b5a). Raised parts (download cards) use #1d2a44. No white or light surfaces anywhere: the owner does not want white flashes while scrolling.
- Accent on navy: light blue #8aa6ff. Type: IBM Plex Sans only (brand).
- Screenshots are dark and per language: `img/<file>` is English, `img/tr/<file>` Turkish (build.py `localize()` picks it). The PrivaClean before/after pair is captured from the app's own UI in dark theme with mock data (same 1280x800 size for both).
- Facet fields (build.py `field()`, the logo's 60° triangle lattice) on the hero, the promise band and the close section; a few facets glint slowly.
- Promise band: blue facet field, the words as tilted white/navy label strips that drop in one by one (owner liked this from the live site).
- Motion the owner asked for (2026-12-12, "sıkıcı, animasyon olsun"): hero entrance, hedgehog tilts toward the pointer, app screens slide in from their side, download cards rise, PrivaClean wipe demo. All of it off under reduced motion.
- Copy that was reviewed and kept: TR h1 "Üç küçük gizlilik uygulaması. Verilerin sende kalır.", nav button "İndir" (not "al"), "hesap gerektirmez", close "Bilgisayarına kur", footer "Verilerin sende kalır.". Download buttons go to `#get-vault` / `#get-clean`, never straight to a GitHub releases page.

## Never
- Gradients, glows, coloured shadows, blur/glass, dot grids, gradient text, one accented word in a headline.
- Paper/fold effects: paper textures, zigzag edges, rotated screenshot sheets, folding animations (the owner rejected the paper theme; facet fields and promise strips are the exceptions the owner asked back for).
- Alternating light and dark sections; light screenshots on the page.
- Pill badges, fake window dots, "A · B" meta strings, all-caps eyebrow labels, emoji icons, hard offset shadows.

## Loop
After every visual change, screenshot desktop (1440) and mobile (390) headless, both languages, and compare before calling it done.
