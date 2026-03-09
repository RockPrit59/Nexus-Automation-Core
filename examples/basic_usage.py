# Example of using the Web Scraper directly without the GUI
from web_scraper.scraper import WebScraper
scraper = WebScraper()
print(scraper.scrape_page("https://example.com"))