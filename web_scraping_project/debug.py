import requests
from bs4 import BeautifulSoup

url = 'https://news.ycombinator.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all story titles
titles = soup.find_all('a', class_='storylink')

print(f"Found {len(titles)} titles")
for title in titles[:5]:
    print(f"Title: {title.get_text()} - Link: {title['href']}")
