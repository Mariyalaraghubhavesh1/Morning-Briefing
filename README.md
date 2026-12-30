# Morning Briefing

A Python dashboard that gathers recent headlines from public RSS feeds into a simple morning reading list.

## Features
- Fetch headlines from configurable public RSS feeds
- Display article title, publisher and source link
- Filter the displayed feed list by topic/source
- Download a timestamped Markdown digest
- Friendly feed-level error handling

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
pytest -q
```

## Notes
Headlines depend on third-party RSS availability and may change. This app does not claim to provide exhaustive or personalized news coverage.

## Screenshots
Add genuine screenshots captured from your running app to `screenshots/`.

## Deployment
A Render Blueprint is included. Review and approve deployment in your Render account before publishing.

## Stack
Python · feedparser · Streamlit · pytest

## License
MIT
