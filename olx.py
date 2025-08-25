import requests
from bs4 import BeautifulSoup
import csv
import datetime

def scrape_olx_car_covers(output_filename='olx_car_covers.csv'):
    base_url = "https://www.olx.in"
    search_url = f"{base_url}/items/q-car-cover"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36'
    }

    print(f"Fetching data from: {search_url}")

    try:
        response = requests.get(search_url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error: Could not fetch the webpage. {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    ads = soup.find_all('li', {'data-aut-id': 'itemBox'})

    if not ads:
        print("No ads found. The page structure might have changed.")
        return

    print(f"Found {len(ads)} listings on the page.")

    results = []

    for ad in ads:
        try:
            title_element = ad.find('span', {'data-aut-id': 'itemTitle'})
            title = title_element.text.strip() if title_element else 'N/A'

            price_element = ad.find('span', {'data-aut-id': 'itemPrice'})
            price = price_element.text.strip() if price_element else 'N/A'

            location_element = ad.find('span', {'data-aut-id': 'item-location'})
            location = location_element.text.strip() if location_element else 'N/A'

            link_element = ad.find('a', href=True)
            relative_url = link_element['href'] if link_element else ''
            full_url = base_url + relative_url if relative_url else 'N/A'

            results.append({
                'Title': title,
                'Price': price,
                'Location': location,
                'URL': full_url
            })
        except Exception as e:
            print(f"Skipping an ad due to an error: {e}")

    try:
        with open(output_filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Title', 'Price', 'Location', 'URL']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)

        print(f"\nSuccessfully saved {len(results)} results to '{output_filename}'")
    except IOError as e:
        print(f"Error writing to file: {e}")

if __name__ == "__main__":
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d")
    filename = f"olx_car_covers_{timestamp}.csv"
    scrape_olx_car_covers(filename)