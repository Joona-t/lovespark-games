import re
from pathlib import Path
from urllib.parse import urlsplit
ROOT = Path(__file__).resolve().parents[1]

def test_games_entry_present():
    htmls = list(ROOT.glob("*.html"))
    assert len(htmls) > 0, "No HTML entry found"
    assert htmls[0].stat().st_size > 200


def test_showcase_screenshots():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    games = re.findall(r'<article id="([^"]+)">(.*?)</article>', html, re.S)
    assert len(games) == 7
    screenshots = set()
    for game_id, game in games:
        images = re.findall(r'<img\b[^>]*src="([^"]+)"', game)
        assert len(images) == {"steezy-skate": 4, "shinobi": 2, "steezy": 5}.get(game_id, 1)
        for src in images:
            path = urlsplit(src).path
            assert (ROOT / path).is_file()
            if path != "assets/studio/steezy-skate.jpg":
                assert f'href="{src}"' in game
            assert path not in screenshots
            screenshots.add(path)


def test_original_vanity_art_is_present():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    vanity = html.split('<div class="vanity">', 1)[1].split('</div>', 1)[0]
    for asset in ("sparky_v4.png", "waifu.png", "studio/milk.svg", "studio/nokia.svg",
                  "studio/handheld.svg", "studio/palette.svg", "studio/bow.svg"):
        assert f'src="assets/{asset}"' in vanity
        assert (ROOT / "assets" / asset).is_file()
    assert 'href="assets/waifu.png"' in vanity

def test_skate_preview():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    card = html.split('<article id="steezy-skate">', 1)[1].split('</article>', 1)[0]
    assert 'src="assets/studio/steezy-skate.jpg"' in card
    assert card.count('href="https://www.youtube.com/watch?v=wDEp-kijkvI"') == 2
    assert "https://www.youtube-nocookie.com/embed/wDEp-kijkvI?" in html
    assert "<iframe" not in card


def test_glyph_field_pauses_cleanly_when_hidden_and_ci_has_concurrency():
    import shutil
    import subprocess

    glyph_path = ROOT / "assets" / "glyph-field.js"
    glyph = glyph_path.read_text(encoding="utf-8")
    assert "function stopLoop()" in glyph
    assert "cancelAnimationFrame(raf)" in glyph
    assert "document.addEventListener('visibilitychange', onVisibilityChange);" in glyph
    assert "if (!on || document.hidden) return;" in glyph

    # Execute the real production assets/glyph-field.js under a stub DOM/canvas in Node
    # to prove hiding cancels pending rAFs and performs 0 synchronous canvas redraws.
    if shutil.which("node"):
        probe = r"""
const fs = require('node:fs');
const vm = require('node:vm');
const src = fs.readFileSync(process.argv[1], 'utf8');
let hidden = false, nextId = 1, drawCalls = 0, cancelled = 0;
const rafMap = new Map(), docListeners = {};
const ctx2d = {
  save() {}, restore() {}, clearRect() {}, fillRect() {}, fillText() {},
  drawImage() { drawCalls++; },
};
const canvas = {
  width: 0, height: 0, style: {},
  classList: { add() {}, remove() {}, contains() { return false; } },
  getContext() { return ctx2d; },
};
const sandbox = {
  performance: { now: () => 1000 },
  Math, Number, Array, Uint8Array, Float32Array, Int32Array, Object, String, Boolean, parseFloat,
  setTimeout: (fn) => { fn(); return 1; }, clearTimeout() {},
  requestAnimationFrame: (fn) => { const id = nextId++; rafMap.set(id, fn); return id; },
  cancelAnimationFrame: (id) => { if (rafMap.delete(id)) cancelled++; },
  getComputedStyle: () => ({ display: 'block', zoom: '1', getPropertyValue: () => '#5e3a24' }),
  MutationObserver: class { observe() {} },
  document: {
    get hidden() { return hidden; },
    documentElement: { clientWidth: 320, classList: { contains: () => false } },
    getElementById: (id) => (id === 'glyphField' ? canvas : null),
    createElement: () => ({ width: 0, height: 0, getContext: () => ctx2d }),
    addEventListener: (ev, fn) => { (docListeners[ev] ??= []).push(fn); },
  },
};
sandbox.window = Object.assign(sandbox, {
  devicePixelRatio: 1, innerWidth: 320, innerHeight: 240, scrollY: 0,
  matchMedia: () => ({ matches: false, addEventListener() {} }),
  addEventListener() {},
});
vm.runInNewContext(src, sandbox);
// Flush initial 2 rAFs + chunked slices so main loop is running
for (let i = 0; i < 10 && rafMap.size; i++) {
  const entries = [...rafMap.entries()]; rafMap.clear();
  for (const [, fn] of entries) fn(1000 + i * 100);
}
if (drawCalls === 0) throw new Error('expected visible initial draw calls');
if (rafMap.size === 0) throw new Error('expected active rAF loop while visible');
// Transition to hidden: must cancel pending rAF and emit 0 synchronous drawImage calls
drawCalls = 0; cancelled = 0; hidden = true;
for (const fn of docListeners.visibilitychange || []) fn();
if (drawCalls !== 0) throw new Error(`expected 0 drawImage calls on hide, got ${drawCalls}`);
if (rafMap.size !== 0) throw new Error(`expected 0 pending rAFs while hidden, got ${rafMap.size}`);
if (cancelled === 0) throw new Error('expected cancelAnimationFrame to be called on hide');
"""
        res = subprocess.run(["node", "-e", probe, str(glyph_path)], capture_output=True, text=True, check=False)
        assert res.returncode == 0, f"glyph-field runtime check failed: {res.stderr or res.stdout}"

    ci = (ROOT / ".github" / "workflows" / "poteto-ci.yml").read_text(encoding="utf-8")
    assert "concurrency:" in ci
    assert "cancel-in-progress:" in ci
    assert "timeout-minutes:" in ci
