# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Wedding website for Nike and William (wedding on 1 May 2027), served by GitHub Pages at the custom domain `nikeochwilliam.se` (see `CNAME`). All site content and the README are in Swedish; keep new copy in Swedish.

There is no build system, package manager, linter, or test suite. The entire site is a single static file, `index.html`, with inline CSS and JS. Deploy is just pushing to `main`. To preview locally, open `index.html` in a browser or serve the folder (e.g. `python3 -m http.server`).

## Architecture of `index.html`

- **Password gate (temporary).** The page loads showing `<main id="password-gate">`. The real site lives inside `<template id="site-content">` and is only cloned into the DOM by `unlockSite()` once the password matches `SITE_PASSWORD`. A successful unlock is remembered in `localStorage` under `UNLOCK_STORAGE_KEY` (the password itself is never stored); storage access is wrapped in try/catch so the gate still works when storage is blocked. `unlockSite()` also swaps `document.title` from "Sidan är låst" to the real title.
  - This is only a casual privacy screen, not access control: the password and all content are in the public source.
  - Changing the password does not re-lock browsers that already unlocked; change `UNLOCK_STORAGE_KEY` too to reset them.
  - When the gate is retired (per README): remove the gate `<main>` and the script, move the `<main id="wedding-content">` out of the `<template>`, and restore the page `<title>`.
- **Content edits** go inside the `<template>`, not the gate. Structure is: pinned `.site-header` (script "Nike & William" + menu button), the `#site-menu` overlay, then `<main>` with a `.hero#top` (names, date, RSVP link to Tally) and `.sections`: alternating `img.divider` and `section.section` (`h2` + `p`s). Adding a section means adding the divider, the section with an `id`, and a `.menu-item` link in `#site-menu`.
- **Menu behaviour** (`setUpMenu()`, run after unlock): opens as a 293px overlay with a dimmed backdrop, 300ms slide. On mobile it is full height at the right edge and slides in from the right. On desktop it opens over the menu button (its ✕ lands where the ☰ was) and slides down from the top. The header logo links to `#top`. It closes on ✕, Escape, a click outside, or picking an item; items jump to their section, with `scroll-margin-top` keeping the title just below the pinned header. The current section's item gets `aria-current` (bold) and updates on scroll; a clicked item stays selected until the visitor scrolls again.
- **Design source** is Figma (file "Glögg på Bergsundsgatan", desktop frame node `4426:131`, mobile frame `4426:266`, menu frames "Menu Desktop" `4431:517` and "Menu Mobile" `4431:489`). Layout values live as CSS custom properties on `:root`: mobile values by default, overridden for desktop at `min-width: 768px`.
- **Fonts/assets**: Cormorant Garamond (400/600/700) from Google Fonts; the script face is Brittany Signature, self-hosted from `assets/fonts/`. The SVGs in `assets/` (divider, `menu.svg` 24px desktop icon, `menu-small.svg` 20px mobile icon, `close.svg`) are exported from Figma.
- **Favicon**: the source is `assets/favicon.svg` (Figma favicon frame, node `4434:120`, with the lettering outlined). `tools/make_favicon.py` builds the raster versions from it: `favicon.ico` (16/32/48, at the root so `/favicon.ico` works), `assets/favicon-192.png`, and `assets/apple-touch-icon.png` (square background, since iOS turns transparency black). The script uses macOS Quick Look plus Pillow; if the design changes, replace the SVG and rerun it.
