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
