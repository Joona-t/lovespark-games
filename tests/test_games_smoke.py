import re
from pathlib import Path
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
        assert (ROOT / src).is_file()
        assert f'href="{src}"' in game
        screenshots.add(src)
    assert len(screenshots) == len(games)
