import requests
from bs4 import BeautifulSoup

def scrape_bbc():
    url = "https://www.bbc.com/news"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []

   
    for item in soup.select("h2")[:10]:
        title = item.get_text(strip=True)

        articles.append({
            "title": title,
            "content": title,
            "date": "2026-04-28"
        })

    return articles 