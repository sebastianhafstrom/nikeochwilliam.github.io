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
- **Content edits** go inside the `<template>`, not the gate. Structure is: sticky header (script "Nike & William" + hamburger that toggles an anchor nav, wired up in `setUpMenu()` after unlock), a `.hero` (names, date, RSVP link to Tally), then `.sections`: alternating `img.divider` and `section.section` (`h2` + `p`s). Adding a section means adding the divider, the section with an `id`, and a link in `#site-nav`.
- **Design source** is Figma (file "Glögg på Bergsundsgatan", desktop frame node `4426:131`, mobile frame `4426:266`). Layout values live as CSS custom properties on `:root`: mobile values by default, overridden for desktop at `min-width: 768px`.
- **Fonts/assets**: Cormorant Garamond (400/600/700) from Google Fonts; the script face is Brittany Signature, self-hosted from `assets/fonts/`. Menu icon and divider SVGs are in `assets/`, exported from Figma.
