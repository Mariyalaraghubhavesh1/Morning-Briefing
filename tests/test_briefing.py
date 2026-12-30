import pytest
from briefing import fetch_headlines, make_digest

def test_fetch_uses_feedparser(monkeypatch):
    class Parsed:
        entries = [{"title": "Test headline", "link": "https://example.com", "published": "Today"}]
    monkeypatch.setattr("briefing.feedparser.parse", lambda url: Parsed())
    items = fetch_headlines({"Example": "https://example.com"}, limit=1)
    assert items[0]["title"] == "Test headline"
    assert items[0]["source"] == "Example"

def test_limit_must_be_positive():
    with pytest.raises(ValueError):
        fetch_headlines({}, limit=0)

def test_digest_contains_headline():
    digest = make_digest([{"title": "A headline", "source": "Example", "link": "https://example.com"}])
    assert "A headline" in digest
    assert "https://example.com" in digest
