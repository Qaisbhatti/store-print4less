# Print4Less

Greeting cards / print-on-demand catalogue.

## What this is

Python scraper that collects structured data from **Print4Less**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `inline_foil.py` — entry point.

Run:

```bash
python inline_foil.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `greeting_cards_data.json` — scraped output (~0.7 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
