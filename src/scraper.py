import requests
from bs4 import BeautifulSoup
import json
import time
from datetime import datetime
import os
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)

class WebScraper:
    def __init__(self, config_path='config/config.json'):
        """Initialize the scraper with configuration."""
        self.config = self.load_config(config_path)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': self.config.get('user_agent',
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        })

    def load_config(self, config_path):
        """Load configuration from JSON file."""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logging.warning(f"Config file not found: {config_path}. Using defaults.")
            return {
                'urls': [],
                'delay': 1,
                'output_format': 'json'
            }

    def fetch_page(self, url):
        """Fetch a webpage with error handling and retry logic."""
        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
                logging.info(f"Successfully fetched: {url}")
                return response
            except requests.RequestException as e:
                logging.error(f"Attempt {attempt + 1} failed for {url}: {e}")
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                else:
                    logging.error(f"Failed to fetch {url} after {max_retries} attempts")
                    return None

    def parse_page(self, html_content):
        """Parse HTML content and extract data."""
        soup = BeautifulSoup(html_content, 'lxml')

        # Customize this based on your scraping needs
        data = {
            'title': soup.title.string if soup.title else None,
            'timestamp': datetime.now().isoformat(),
            # Add more fields as needed
        }

        return data

    def save_data(self, data, filename=None):
        """Save scraped data to file."""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"data/scraped_data_{timestamp}.json"

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logging.info(f"Data saved to {filename}")

    def scrape(self):
        """Main scraping method."""
        all_data = []
        urls = self.config.get('urls', [])

        if not urls:
            logging.warning("No URLs configured for scraping")
            return

        for url in urls:
            logging.info(f"Scraping: {url}")

            response = self.fetch_page(url)
            if response:
                data = self.parse_page(response.text)
                data['url'] = url
                all_data.append(data)

                # Respect rate limiting
                delay = self.config.get('delay', 1)
                time.sleep(delay)

        if all_data:
            self.save_data(all_data)
            logging.info(f"Scraping completed. Collected {len(all_data)} items.")
        else:
            logging.warning("No data was scraped.")

        return all_data

def main():
    """Main entry point."""
    scraper = WebScraper()
    scraper.scrape()

if __name__ == '__main__':
    main()
