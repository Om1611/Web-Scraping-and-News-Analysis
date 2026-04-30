from textblob import TextBlob
from scraper import scrape_bbc

def analyze_article(article):
    text = article["content"]

   
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

  
    text_lower = text.lower()
    if "ai" in text_lower or "tech" in text_lower:
        category = "Technology"
    elif "market" in text_lower or "business" in text_lower:
        category = "Business"
    else:
        category = "General"

    article["sentiment"] = sentiment
    article["category"] = category

    return article
if __name__ == "__main__":
    data = scrape_bbc()
    for article in data:
        analyze_article(article)
    print(data)