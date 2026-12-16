# Bugs & Iterations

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

## ITER (2026-12-05): Language Worlds section, ported from lovespark.love
Joona: "port the screenshots ... and the descriptions ... and the panels that we have of lovespark.love and put it into the games category ... they're not really games. They're more so like immersive world experiences ... I don't want cheap dopamine tricks ... get the basics and get the foundation right, and then maybe explore adding interactive AI models later on". New `#worlds` section above the Arcade: a short intro in his framing, then the four Kotoba world panels (Kotoba Village, LoveSpark Seoul, Ciyu, Morro das Palavras) copied from lovespark.love's Sneak Peeks with their story, captions and alt text word for word, restyled as `details.world` dropdowns in this page's neon look; 22 screenshots in `assets/worlds/`. Nav gets a Worlds link; the pause notice now says the arcade is paused and the focus is the worlds below.
Checks: `scripts/check_page_layout.py` added (copied from Joona-t.github.io, opens every <details> so the panels are measured opened). Before: 0 problems on the old page, which only passed by chance: the first run of the new page failed on the hero's floating emoji particles landing on the subtitle. Root cause: the particle layer was not marked decorative (screen readers also read it); `aria-hidden="true"` added. After: 7 widths, 0 problems. Proven on a planted overflowing line: 6 problems at 390 px. All 22 images verified loaded at 390 and 1280 px, the panels looked at opened on desktop and phone.

## 2026-12-15 · Steezy Skate gameplay preview
Steezy Skate now has its own Works in progress entry. A local cover links to the video without JavaScript and opens the privacy-enhanced YouTube player on activation. Updated the six-entry smoke test to cover the seventh entry and check the video ID. Four tests passed and the layout check found no problems at seven widths. Verified keyboard and mouse playback in Chrome.

## 2026-12-16 · Steezy Skate city screenshots
Added three gameplay frames beneath The Null Path preview. Each opens in the existing image viewer. Verified the keyboard player and all three enlarged images at 390 and 1280 px. Four tests passed and the seven-width layout check found no problems.
