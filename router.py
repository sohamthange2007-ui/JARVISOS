# ==========================================================
# MJ OS — AI TOOL ROUTER
# ==========================================================

import re


def detect_intent(command):

    if not command:
        return "unknown"

    text = command.lower().strip()


    # ------------------------------------------------------
    # WEATHER
    # ------------------------------------------------------

    weather_words = [
        "weather",
        "temperature",
        "forecast",
        "rain",
        "will it rain"
    ]

    if any(word in text for word in weather_words):
        return "weather"


    # ------------------------------------------------------
    # COMPUTER CONTROL
    # ------------------------------------------------------

    computer_patterns = [
        r"\bopen\b",
        r"\bclose\b",
        r"\bstart\b",
        r"\blaunch\b",
        r"\bshutdown\b",
        r"\brestart\b",
        r"\bvolume\b",
        r"\bbrightness\b",
        r"\bscreenshot\b"
    ]

    if any(re.search(pattern, text) for pattern in computer_patterns):
        return "computer"


    # ------------------------------------------------------
    # WEB / CURRENT INFORMATION
    # ------------------------------------------------------

    web_words = [
        "latest",
        "today",
        "current",
        "news",
        "recent",
        "search the web",
        "search online"
    ]

    if any(word in text for word in web_words):
        return "web"


    # ------------------------------------------------------
    # NORMAL AI QUESTION
    # ------------------------------------------------------

    return "chat"


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    tests = [
        "what is Python",
        "what is the weather today",
        "open Chrome",
        "turn the volume down",
        "what is the latest AI news"
    ]

    for command in tests:

        intent = detect_intent(command)

        print(
            f"{command:<40} -> {intent}"
        )