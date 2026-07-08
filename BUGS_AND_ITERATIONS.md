# Bugs & Iterations

## BUG-001 — 2026-07-08: Self-host Google Fonts, remove CDN dependency

**Problem:** `index.html` loaded Press Start 2P, Bebas Neue, and DM Mono
from `fonts.googleapis.com`/`fonts.gstatic.com` via a `<link>` tag, in
violation of the suite's privacy-first, zero-external-request posture (every
page view leaked visitor IP/UA to Google before the page could even render
its own fonts). Flagged in the fleet P2 governance/font audit
(meta_implementation.md, "self-host the 3 fonts via the existing
`@font-face` pattern and remove the CDN link").
**Root cause:** The hero was originally scaffolded with the standard Google
Fonts CSS2 `<link>` snippet and never migrated to the local `@font-face`
pattern already used elsewhere on the same page for OpenDyslexic (rule #12).
**Fix:** Downloaded the exact weight/style/subset files the page actually
uses (Press Start 2P 400, Bebas Neue 400, DM Mono 300/400 normal + 300
italic, each in `latin` + `latin-ext` subsets) from `fonts.gstatic.com`
once, checked them into `assets/fonts/` as `.woff2`, and replaced the CDN
`<link>` with local `@font-face` rules following the same pattern already
established in `lovespark-shared-lib/lovespark-fonts.css`. Verified via a
local `python3 -m http.server` that every referenced font path 200s and
grepped `index.html` to confirm zero remaining `fonts.googleapis`/
`fonts.gstatic` references.
**Files:** `index.html`, `assets/fonts/bebas-neue-400-latin.woff2`,
`assets/fonts/bebas-neue-400-latin-ext.woff2`,
`assets/fonts/dm-mono-300-italic-latin.woff2`,
`assets/fonts/dm-mono-300-italic-latin-ext.woff2`,
`assets/fonts/dm-mono-300-latin.woff2`,
`assets/fonts/dm-mono-300-latin-ext.woff2`,
`assets/fonts/dm-mono-400-latin.woff2`,
`assets/fonts/dm-mono-400-latin-ext.woff2`,
`assets/fonts/press-start-2p-400-latin.woff2`,
`assets/fonts/press-start-2p-400-latin-ext.woff2`, `README.md` (new)
**Commit:** (this one)

---

## 2026-05-13: Sparky's Vanity kawaii hero (hybrid w/ dark grid)

**Problem:** Arcade page was 100% dark vaporwave; user wanted a kawaii pastel aesthetic combining three reference images (Y2K Nokia "NEW MESSAGE", mirror + lipgloss, kawaii desk with milk carton + Game Boy + sparkles). The page also violated LoveSpark rule #3 (no Sparky on it) and rule #12 (no OpenDyslexic loaded).

**Root cause:** Original hero was designed before the kawaii direction was set, and the two rule violations had quietly accumulated.

**Fix:** Replaced only the hero section with a light pastel "Sparky's Vanity" scene — Sparky front and center, mirror behind cycling featured games via `aria-live`, Nokia phone screen pixel-typing each game name, Game Boy + milk carton + heart-shaped makeup palette as desk props, sparkles + hearts scattered. The dark vaporwave game grid below the fold is preserved; a gradient strip bridges the two worlds.

Build approach honours rule #10 (no paid LLM API, no AI image gen): every prop is hand-built as inline SVG + CSS, Sparky is the canonical `sparky_v4.png`, OpenDyslexic shipped as ~246 KB WOFF.

A11y: decorative SVGs `aria-hidden`; mirror is a labelled `role="region"` with `aria-live="polite"`; vanity props are real `<a>`/`<button>` elements with `aria-label`s and `:focus-visible` outlines; all new animations gated by `prefers-reduced-motion`; hero text contrast WCAG AA on `--kw-bg` (#F1E8FB).

**Files:** `index.html`, `assets/sparky_v4.png`, `assets/fonts/OpenDyslexic-{Regular,Bold}.woff`, this file
**Commit:** (this one)

---

## 2026-03-06: Upgrade planets to psychedelic trance animations (WIP ring fix)

**Problem:** Original orb-style hero planets felt static and lacked vaporwave drama.
**Details:** Full hue-rotate cycling (360°), pulsing box-shadow aura glows, neon band accents, chromatic Saturn ring, faster surface drift. Fixed overflow and transform conflicts. Ring positioning still needs tuning — will fix in next pass.
**Files:** index.html
**Commit:** 8b3de86

<!-- Format:
## YYYY-MM-DD: Short Title

**Problem:** What went wrong or needed changing
**Root cause:** Why it happened
**Fix:** What was done to resolve it
-->
