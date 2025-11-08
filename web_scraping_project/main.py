# Import necessary libraries
import requests
from bs4 import BeautifulSoup

def scrape_titles(url):

    try:
        # Send a GET request to the URL
        response = requests.get(url)
        # Raise an exception if the request was unsuccessful (status code != 200)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return []

    # Parse the HTML content of the page with BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    titles_html = soup.find_all('h2', class_='card-title')

    # Extract text from each title element and clean whitespace
    titles = [title.get_text(strip=True) for title in titles_html]

    return titles

def main():
    # URL of the website to scrape
    url = "https://realpython.com/"

    print(f"Scraping article titles from: {url}")

    # Call the scraping function
    titles = scrape_titles(url)

    # Check if any titles were found
    if not titles:
        print("No article titles found.")
        return

    # Print the titles
    print("\nArticle Titles Found:")
    for i, title in enumerate(titles, start=1):
        print(f"{i}. {title}")

if __name__ == "__main__":
    main()
