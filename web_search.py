import webbrowser
from urllib.parse import quote


def search_web(query):
    search_url = "https://www.google.com/search?q=" + quote(query)
    webbrowser.open(search_url)

    return f"Searching the web for {query}."