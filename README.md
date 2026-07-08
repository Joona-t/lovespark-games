# LoveSpark Games — Kawaii Arcade

Static landing page for the LoveSpark browser-game catalog. One `index.html`,
zero build step, zero backend.

**Live:** part of the LoveSpark suite of free, open-source, privacy-first
tools for neurodivergent coders. No ads, no data collection, always free.

## What's here

- `index.html` — the whole site: hero, kawaii "Sparky's Vanity" scene,
  vaporwave game grid, and the game cards that link out to each game's own
  Chrome Web Store listing / repo.
- `assets/` — hero art, mascot, and self-hosted webfonts.
- `assets/fonts/` — self-hosted `.woff`/`.woff2` files for Press Start 2P,
  Bebas Neue, DM Mono, and OpenDyslexic. No Google Fonts (or any other) CDN
  request is made at runtime — see BUG-001 in `BUGS_AND_ITERATIONS.md`.

## Featured games

- **Flappy Waifu** — Chrome Web Store
- **Dreamy Garden** — Chrome Web Store
- **LoveSpark Island** — Steam, coming soon

Each card links to its own repo/store listing; this page is a catalog only,
it does not embed or ship game code itself.

## Local dev

No build step. Open `index.html` directly in a browser, or serve the folder:

```bash
python3 -m http.server 8080
```

## Design constraints (LoveSpark suite rules)

- Sparky the mascot must appear somewhere in the UI (rule #3).
- `prefers-reduced-motion` guards every animation.
- OpenDyslexic is bundled locally and available via the accessibility toggle
  (rule #12 — extension/web UIs follow the design system font stack, with
  OpenDyslexic offered as the accessible alternative).
- All webfonts are self-hosted — no third-party CDN calls, consistent with
  the suite's privacy-first, zero-external-request posture.

## License

MIT — see `LICENSE`.
