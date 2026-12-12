from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_games_entry_present():
    htmls = list(ROOT.glob("*.html"))
    assert len(htmls) > 0, "No HTML entry found"
    assert htmls[0].stat().st_size > 200
