import requests
from bs4 import BeautifulSoup


def get_web_results(query):
    url = "https://www.google.com/search"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    params = {
        "q": query
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=10
    )

    soup = BeautifulSoup(response.text, "html.parser")

    results = []

    for result in soup.select("div"):
        text = result.get_text(" ", strip=True)

        if len(text) > 80:
            results.append(text)

        if len(results) >= 5:
            break

    return results
