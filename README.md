# Morning Briefing

[![Tests](https://github.com/Mariyalaraghubhavesh1/Morning-Briefing/actions/workflows/tests.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Morning-Briefing/actions/workflows/tests.yml) · [Live app](https://morning-briefing-d4el.onrender.com) · [MIT License](LICENSE)

A Python dashboard that gathers recent headlines from public RSS feeds into a simple morning reading list.

## Features
- Fetch headlines from configurable public RSS feeds
- Display article title, publisher, and source link
- Filter the displayed feed list by topic or source
- Download a timestamped Markdown digest
- Handle feed-level errors gracefully

## Live demo

**[Open Morning Briefing](https://morning-briefing-d4el.onrender.com)**

The public demo runs on Render's free instance and may take a short time to wake after inactivity. Headlines depend on third-party RSS feed availability.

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
python -m pytest -q
```

## Screenshots
See [screenshots/README.md](screenshots/README.md) for guidance on adding genuine captures from the running app.

## Stack
Python · feedparser · Streamlit · pytest

## License
Distributed under the [MIT License](LICENSE).
