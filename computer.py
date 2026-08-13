import os
import subprocess
import webbrowser
import pyautogui
import urllib.parse


# ==========================================================
# MJ OS — COMPUTER CONTROL V2
# ==========================================================


def clean_command(command):

    text = command.lower().strip()

    # Remove punctuation
    for char in ",.!?;:":
        text = text.replace(char, " ")

    text = " ".join(text.split())

    # Remove MJ wake phrase
    wake_phrases = [
        "hey mj",
        "okay mj",
        "ok mj",
        "mj"
    ]

    for phrase in wake_phrases:

        if text.startswith(phrase):

            text = text[len(phrase):].strip()
            break

    # Remove polite prefixes
    prefixes = [
        "please ",
        "can you ",
        "could you ",
        "would you "
    ]

    for prefix in prefixes:

        if text.startswith(prefix):

            text = text[len(prefix):].strip()
            break

    return text


# ==========================================================
# OPEN WINDOWS APPLICATION
# ==========================================================

def open_application(app):

    app = app.lower().strip()

    applications = {

        "notepad": "notepad.exe",

        "calculator": "calc.exe",

        "calc": "calc.exe",

        "paint": "mspaint.exe",

        "explorer": "explorer.exe",

        "file explorer": "explorer.exe",

        "task manager": "taskmgr.exe",
    }

    if app in applications:

        try:

            subprocess.Popen(
                applications[app],
                shell=True
            )

            return f"Opening {app}."

        except Exception as e:

            return f"I couldn't open {app}: {e}"


    # ------------------------------------------------------
    # WEBSITES
    # ------------------------------------------------------

    websites = {

        "youtube": "https://www.youtube.com",

        "google": "https://www.google.com",

        "chrome": "https://www.google.com",

        "github": "https://github.com",

        "gmail": "https://mail.google.com",

        "chatgpt": "https://chatgpt.com",

        "gemini": "https://gemini.google.com",
    }

    if app in websites:

        webbrowser.open(websites[app])

        return f"Opening {app}."


    return f"I don't know how to open {app} yet."


# ==========================================================
# GOOGLE SEARCH
# ==========================================================

def google_search(query):

    query = query.strip()

    if not query:
        return "What should I search for?"

    encoded = urllib.parse.quote_plus(query)

    url = (
        "https://www.google.com/search?q="
        + encoded
    )

    webbrowser.open(url)

    return f"Searching Google for {query}."


# ==========================================================
# YOUTUBE SEARCH
# ==========================================================

def youtube_search(query):

    query = query.strip()

    if not query:
        return "What should I search for on YouTube?"

    encoded = urllib.parse.quote_plus(query)

    url = (
        "https://www.youtube.com/results?search_query="
        + encoded
    )

    webbrowser.open(url)

    return f"Searching YouTube for {query}."


# ==========================================================
# VOLUME
# ==========================================================

def volume_up():

    pyautogui.press("volumeup")

    return "Volume increased."


def volume_down():

    pyautogui.press("volumedown")

    return "Volume decreased."


def mute():

    pyautogui.press("volumemute")

    return "Volume muted."


# ==========================================================
# SCREENSHOT
# ==========================================================

def screenshot():

    path = os.path.join(
        os.path.expanduser("~"),
        "Desktop",
        "MJ_Screenshot.png"
    )

    try:

        image = pyautogui.screenshot()

        image.save(path)

        return f"Screenshot saved to {path}."

    except Exception as e:

        return f"I couldn't take the screenshot: {e}"


# ==========================================================
# WINDOWS SETTINGS
# ==========================================================

def open_settings():

    try:

        os.system("start ms-settings:")

        return "Opening Windows Settings."

    except Exception as e:

        return f"I couldn't open Settings: {e}"


# ==========================================================
# LOCK WINDOWS
# ==========================================================

def lock_computer():

    try:

        subprocess.run(
            ["rundll32.exe", "user32.dll,LockWorkStation"],
            check=False
        )

        return "Locking the computer."

    except Exception as e:

        return f"I couldn't lock the computer: {e}"


# ==========================================================
# MINIMIZE EVERYTHING
# ==========================================================

def show_desktop():

    pyautogui.hotkey(
        "win",
        "d"
    )

    return "Showing the desktop."


# ==========================================================
# OPEN MJ PROJECT
# ==========================================================

def open_mj_project():

    project_path = os.path.expanduser(
        r"~\Documents\JarvisOS"
    )

    if os.path.exists(project_path):

        os.startfile(project_path)

        return "Opening the MJ OS project folder."

    return "I couldn't find the MJ OS project folder."


# ==========================================================
# EXECUTE COMPUTER COMMAND
# ==========================================================

def execute_computer_command(command):

    text = clean_command(command)

    print(
        f"💻 Computer command: {text}"
    )


    # ------------------------------------------------------
    # GOOGLE SEARCH
    # ------------------------------------------------------

    if text.startswith("search google for "):

        query = text[
            len("search google for "):
        ]

        return google_search(query)


    if text.startswith("google search for "):

        query = text[
            len("google search for "):
        ]

        return google_search(query)


    # ------------------------------------------------------
    # YOUTUBE SEARCH
    # ------------------------------------------------------

    if text.startswith("search youtube for "):

        query = text[
            len("search youtube for "):
        ]

        return youtube_search(query)


    if text.startswith("youtube search for "):

        query = text[
            len("youtube search for "):
        ]

        return youtube_search(query)


    # ------------------------------------------------------
    # SCREENSHOT
    # ------------------------------------------------------

    if (
        "take a screenshot" in text
        or "take screenshot" in text
        or "screenshot" in text
        or "screen shot" in text
    ):

        return screenshot()


    # ------------------------------------------------------
    # VOLUME
    # ------------------------------------------------------

    if (
        "volume up" in text
        or "increase volume" in text
        or "turn up volume" in text
    ):

        return volume_up()


    if (
        "volume down" in text
        or "decrease volume" in text
        or "turn down volume" in text
    ):

        return volume_down()


    if "mute" in text:

        return mute()


    # ------------------------------------------------------
    # SETTINGS
    # ------------------------------------------------------

    if (
        text == "open settings"
        or text == "open windows settings"
    ):

        return open_settings()


    # ------------------------------------------------------
    # LOCK COMPUTER
    # ------------------------------------------------------

    if (
        text == "lock computer"
        or text == "lock my computer"
        or text == "lock the pc"
    ):

        return lock_computer()


    # ------------------------------------------------------
    # SHOW DESKTOP
    # ------------------------------------------------------

    if (
        "show desktop" in text
        or "minimize everything" in text
    ):

        return show_desktop()


    # ------------------------------------------------------
    # MJ PROJECT
    # ------------------------------------------------------

    if (
        "open mj project" in text
        or "open mj os" in text
        or "open jarvis project" in text
    ):

        return open_mj_project()


    # ------------------------------------------------------
    # OPEN
    # ------------------------------------------------------

    if text.startswith("open "):

        target = text[5:].strip()

        return open_application(target)


    # ------------------------------------------------------
    # LAUNCH
    # ------------------------------------------------------

    if text.startswith("launch "):

        target = text[7:].strip()

        return open_application(target)


    # ------------------------------------------------------
    # START
    # ------------------------------------------------------

    if text.startswith("start "):

        target = text[6:].strip()

        return open_application(target)


    return (
        "I don't know how to perform "
        "that computer action yet."
    )