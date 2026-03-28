import requests
from config import GOOGLE_API_KEY

def check_fact(headline):

    url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

    params = {
        "query": headline,
        "key": GOOGLE_API_KEY
    }

    try:
        res = requests.get(url, params=params, timeout=10).json()

        if "claims" not in res:
            return None

        results = []

        for claim in res["claims"]:
            for review in claim["claimReview"]:
                results.append({
                    "claim": claim["text"],
                    "rating": review.get("textualRating", "Unknown"),
                    "source": review["publisher"]["name"]
                })

        return results

    except:
        return None