def detect_intent(text):
    text = text.lower().strip()

    # Remove wake word
    if text.startswith("jarvis"):
        text = text[6:].strip()

    # MUSIC
    if (
        text.startswith("play ")
        or "play music" in text
        or "play song" in text
    ):
        return "music"

    # YOUTUBE
    if any(word in text for word in [
        "youtube",
        "watch videos",
        "watch youtube"
    ]):
        return "youtube"

    # CHROME
    if any(word in text for word in [
        "chrome",
        "browser",
        "google chrome"
    ]):
        return "chrome"

    # CALCULATOR
    if any(word in text for word in [
        "calculator",
        "calculate",
        "calc"
    ]):
        return "calculator"

    # WEATHER
    if "weather" in text:
        return "weather"

    # WEB SEARCH
    if (
        "search the web" in text
        or text.startswith("search ")
    ):
        return "search"

    # MEMORY
    if "remember that" in text:
        return "remember"

    # RECALL
    if "what is my" in text:
        return "recall"

    return None