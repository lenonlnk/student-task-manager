# ADR-0006 — No front-end framework or CDN; the app works offline

**Status:** Accepted · **Date:** 2026-12-17

## Context
The final demo happens in a classroom where Wi-Fi may be unreliable (risk R7). Bootstrap or Tailwind from a CDN, or web fonts, would break the layout offline. A JS framework (React/Vue) would add a build step.

## Decision
Hand-written CSS (about 350 lines) with design tokens (CSS custom properties) and about 155 lines of vanilla JavaScript. System fonts (Segoe UI on Windows). A fixed, colour-blind-checked palette for subjects; status colours always come with a text label.

## Consequences
* ➕ Works offline, no build step, fast pages (NFR-02, NFR-05). An automated test (`test_portability.py`) fails if a template or static file loads anything from the internet.
* ➕ The full UI code is small enough to explain at the defense.
* ➖ More CSS written by hand; component reuse via Django template includes.
