def detect_intent(text):
    text = text.lower()

    if any(word in text for word in [
        "youtube",
        "watch videos",
        "watch youtube"
    ]):
        return "youtube"

    if any(word in text for word in [
        "chrome",
        "browser",
        "google chrome"
    ]):
        return "chrome"

    if any(word in text for word in [
        "calculator",
        "calculate",
        "calc"
    ]):
        return "calculator"

    return None