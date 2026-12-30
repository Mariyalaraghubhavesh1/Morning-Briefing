from datetime import datetime, timezone
import feedparser

DEFAULT_FEEDS = {
    "BBC World": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "NASA": "https://www.nasa.gov/rss/dyn/breaking_news.rss",
    "The Guardian Technology": "https://www.theguardian.com/uk/technology/rss",
}

def fetch_headlines(feeds: dict[str, str] | None = None, limit: int = 8) -> list[dict[str, str]]:
    if limit < 1:
        raise ValueError("limit must be at least 1.")
    results = []
    for source, url in (feeds or DEFAULT_FEEDS).items():
        try:
            parsed = feedparser.parse(url)
            for entry in parsed.entries[:limit]:
                results.append({
                    "source": source,
                    "title": str(entry.get("title", "Untitled")),
                    "link": str(entry.get("link", "")),
                    "published": str(entry.get("published", "")),
                })
        except Exception:
            continue
    return results

def make_digest(items: list[dict[str, str]]) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [f"# Morning Briefing", "", f"Generated: {stamp}", ""]
    for item in items:
        lines.extend([f"## {item.get('title', 'Untitled')}", f"Source: {item.get('source', 'Unknown')}",
                      f"Published: {item.get('published', 'Not provided')}", f"Link: {item.get('link', '')}", ""])
    return "\n".join(lines)
