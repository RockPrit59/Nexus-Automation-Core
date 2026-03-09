import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
import logging
import random
import config

class WebScraper:
    def __init__(self):
        self.ua = UserAgent()

    def scrape_page(self, url):
        logging.info(f"WebScraper: Initiating connection to {url}")
        headers = {'User-Agent': self.ua.random}
        
        # Pick a random proxy from our config list
        chosen_proxy = random.choice(config.PROXY_LIST)
        proxies = {"http": chosen_proxy, "https": chosen_proxy}
        logging.info(f"WebScraper: Using rotating proxy - {chosen_proxy}")
        
        try:
            # We use the proxy, but if it fails (since free proxies die fast), 
            # we will fall back to a direct connection in the 'except' block.
            response = requests.get(url, headers=headers, proxies=proxies, timeout=5)
            response.raise_for_status()
            return self._parse_html(response.text, url)
            
        except requests.exceptions.RequestException as e:
            logging.warning(f"Proxy {chosen_proxy} failed. Falling back to direct connection...")
            try:
                # Fallback without proxy so your test still works!
                response = requests.get(url, headers=headers, timeout=10)
                response.raise_for_status()
                return self._parse_html(response.text, url)
            except Exception as direct_e:
                logging.error(f"WebScraper Error on {url}: {direct_e}")
                return {"status": "Error", "message": str(direct_e)}

    def _parse_html(self, html_text, url):
        """Helper method to parse the HTML."""
        soup = BeautifulSoup(html_text, 'html.parser')
        title = soup.title.string if soup.title else "No Title Found"
        all_links = [link['href'] for link in soup.find_all('a', href=True) if link['href'].startswith('http')]
        
        logging.info(f"WebScraper: Successfully extracted data from '{title}'")
        return {
            "status": "Success",
            "title": title,
            "total_links": len(all_links),
            "sample_links": all_links[:3]
        }