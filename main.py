from scraper import scrape_bbc
from analysis import analyze_article
from database import create_table, insert_article

def run():
    create_table()
    articles = scrape_bbc()

    for article in articles:
        analyzed = analyze_article(article)
        insert_article(analyzed)

    print("BBC News stored successfully!")

if __name__ == "__main__":
    run()
    