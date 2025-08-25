# olx_scraper_selenium_FIXED.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import datetime

def scrape_olx_with_selenium(output_filename):
    """
    Scrapes OLX India using Selenium to handle JavaScript and anti-scraping measures.
    This version is updated based on the provided HTML structure.

    Args:
        output_filename (str): The name of the output text file.
    """
    base_url = "https://www.olx.in"
    search_url = f"{base_url}/items/q-car-cover"

    print("Setting up the browser...")
    
    # Initialize the Chrome driver automatically
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

    try:
        print(f"Fetching data from: {search_url}")
        driver.get(search_url)

        print("Waiting for page content to load...")
        # Give the page 5-7 seconds to load all the dynamic content
        time.sleep(7)

        # Get the page source after JavaScript has loaded everything
        page_source = driver.page_source

        # Now parse the fully-loaded page with BeautifulSoup
        soup = BeautifulSoup(page_source, 'html.parser')
        
        # --- THIS IS THE UPDATED LINE ---
        # Instead of 'itemBox', we now find the consistent class name '_1DNjI'
        # which is present on all ad list items in the HTML you provided.
        ads = soup.find_all('li', class_='_1DNjI')

        if not ads:
            print("No ads found. The website's structure may have changed or content failed to load.")
            return

        print(f"Found {len(ads)} listings on the page.")
        
        results = []
        for ad in ads:
            # The rest of the logic remains the same as these selectors are still correct
            title_element = ad.find('span', {'data-aut-id': 'itemTitle'})
            title = title_element.text.strip() if title_element else 'N/A'

            price_element = ad.find('span', {'data-aut-id': 'itemPrice'})
            price = price_element.text.strip() if price_element else 'N/A'

            location_element = ad.find('span', {'data-aut-id': 'item-location'})
            location = location_element.text.strip() if location_element else 'N/A'

            link_element = ad.find('a', href=True)
            relative_url = link_element['href'] if link_element else ''
            full_url = base_url + relative_url if relative_url else 'N/A'

            # Some listings might be for real estate, etc. We can try to filter them.
            if "car" in title.lower() or "cover" in title.lower():
                 results.append({
                    'Title': title,
                    'Price': price,
                    'Location': location,
                    'URL': full_url
                })

        # Write the data to a text file
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(f"OLX Search Results for 'Car Cover'\n")
            f.write(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 50 + "\n\n")
            for item in results:
                f.write(f"Title: {item['Title']}\n")
                f.write(f"Price: {item['Price']}\n")
                f.write(f"Location: {item['Location']}\n")
                f.write(f"URL: {item['URL']}\n")
                f.write("-" * 40 + "\n\n")

        print(f"Successfully saved {len(results)} relevant results to '{output_filename}'")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Important to close the browser window
        print("Closing the browser.")
        driver.quit()

if __name__ == "__main__":
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d")
    filename = f"olx_car_covers_{timestamp}.txt"
    scrape_olx_with_selenium(filename)