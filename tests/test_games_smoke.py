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
    games = re.findall(r"<article\b[^>]*>(.*?)</article>", html, re.S)
    assert len(games) == 6
    screenshots = set()
    for game in games:
        images = re.findall(r'<img\b[^>]*src="([^"]+)"', game)
        assert len(images) == 1
        src = images[0]
        assert (ROOT / urlsplit(src).path).is_file()
        assert f'href="{src}"' in game
        screenshots.add(src)
    assert len(screenshots) == len(games)


def test_original_vanity_art_is_present():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    vanity = html.split('<div class="vanity">', 1)[1].split('</div>', 1)[0]
    for asset in ("sparky_v4.png", "waifu.png", "studio/milk.svg", "studio/nokia.svg",
                  "studio/handheld.svg", "studio/palette.svg", "studio/bow.svg"):
        assert f'src="assets/{asset}"' in vanity
        assert (ROOT / "assets" / asset).is_file()
    assert 'href="assets/waifu.png"' in vanity
