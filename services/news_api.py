import requests
from config import NEWS_API_KEY

def get_news(headline):

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": headline,
        "apiKey": NEWS_API_KEY,
        "language": "en",
        "pageSize": 5,
        "sortBy": "relevancy"
    }

    try:
        res = requests.get(url, params=params).json()

        if res["totalResults"] == 0:
            return None

        articles = []

        for a in res["articles"]:
            articles.append({
                "title": a["title"],
                "source": a["source"]["name"],
                "url": a["url"]
            })

        return articles

    except:
        return None