# Web Scraper Project

A Python-based web scraping project for extracting data from websites.

## Features

- Configurable scraping targets
- Data export to JSON/CSV formats
- Rate limiting and retry logic
- Error handling and logging

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your scraping targets in `config/config.json`

3. Run the scraper:
```bash
python src/scraper.py
```

## Project Structure

```
.
├── src/           # Source code
├── data/          # Scraped data output
├── config/        # Configuration files
├── requirements.txt
└── README.md
```

## Configuration

Edit `config/config.json` to set:
- Target URLs
- Scraping intervals
- Output format preferences
- Request headers and user agents

## Output

Scraped data is saved to the `data/` directory in your chosen format.

## Note

Always respect robots.txt and website terms of service when scraping.
