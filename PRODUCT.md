# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS/JS on GitHub Pages (repo TNFX1/TNFX1.github.io, https://tnfx1.github.io). Two pages: `index.html` (English, default) and `tr.html` (Turkish), chosen from the browser language with a switcher in the header; the choice is remembered in localStorage.

## Users

Ordinary, non-technical people who care about their privacy, mostly arriving from the @privaapps TikTok videos (largely Turkish-speaking) and from search. They want to protect their own files and browsing without learning security jargon. Technical visitors (Linux users, GitHub) are a secondary audience.

## Product Purpose

PrivaApps is an umbrella brand for three free, open-source privacy apps by one indie developer. The site's success is a visitor downloading or installing one of the apps.

## Positioning

Three small apps that each do one privacy job and run on the user's own computer: no account, no cloud, no telemetry, free and open source.

## Capabilities and Constraints

- **PrivaVault 2.6** (MIT): offline file encryption for Linux and Windows. Files and folders go into one `.pvault` file; AES-256-GCM with a scrypt-derived key; share with a person's key instead of a password; key file option; ~4 MB download; Rust + Tauri. A forgotten password cannot be recovered.
- **PrivaClean 1.0** (MIT): finds and removes hidden data (GPS location, device, author, time) from photos, PDFs and Office files before sharing; right-click in the file manager; offline; Linux and Windows.
- **PrivaBlock 3.4** (MPL-2.0): ad and tracker blocker for Firefox (desktop and Android, on addons.mozilla.org) and Chromium browsers (on the Chrome Web Store); per-site toggle, request logger, own rules; shows which companies tried to track you.
- No Mac or phone apps (PrivaBlock works in Firefox for Android).
- Downloads come from GitHub Releases (Linux .deb/.rpm/AppImage/Arch package; Windows installer and portable).

## Brand Commitments

- Name written "PrivaApps"; winking faceted hedgehog logo (`img/logo.svg`), app emblems `img/privavault.svg`, `img/privaclean.svg`, `img/privablock.svg` (owner rejected logo redesigns: keep them as they are).
- Colours from the logo: navy #172238, blue #2f5bea; typeface IBM Plex Sans.
- Atmosphere: delegated to the designer ("sen seç").

## Evidence on Hand

- Real screenshots, captured headless from the apps' own UIs with sample data: `img/vault-wide.webp`, `img/vault-phone.webp`, `img/vault-locked.webp`, `img/clean-wide-before/after.webp`, `img/clean-before/after.webp` (phone crops), `img/privablock-popup.webp`; `img/block-before/after.webp` is a made-up sample news page with and without ads. Turkish copies in `img/tr/`.
- No testimonials, user counts, ratings, press or reviews exist: never invent them.

## Product Principles

1. Plain words first: a non-technical visitor must understand what each app does in seconds; technical detail comes second.
2. Show the real apps, never mockups of features that do not exist.
3. Every path leads to a download or store install.
4. Privacy claims stay exact and checkable (offline, no account, open source, licence).
