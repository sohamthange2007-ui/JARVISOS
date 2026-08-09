import requests

def get_weather(city):
    url = f"https://wttr.in/{city}?format=3"

    try:
        response = requests.get(url, timeout=5)
        return response.text
    except Exception:
        return "Sorry, I couldn't get the weather."