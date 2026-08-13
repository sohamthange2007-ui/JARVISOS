import os
import subprocess
import webbrowser
from urllib.parse import quote

from memory import recall, remember
from web_search import search_web
from weather import get_weather_for_command
from intent import detect_intent

from vision.screen_ai import explain_screen
from file_search import find_file
from vision.vision_ai import analyze_scene

from memory.memory_manager import (
    add_note,
    get_notes,
    add_task,
    get_tasks
)


def execute_command(text):

    command = text.lower().strip()

    # ---------------------------------------------------------
    # INTENT DETECTION
    # ---------------------------------------------------------

    try:
        intent = detect_intent(command)
    except Exception:
        intent = None

    # ---------------------------------------------------------
    # MUSIC
    # ---------------------------------------------------------

    if intent == "music" or "play music" in command or "play song" in command:

        music_query = command

        music_query = music_query.replace("jarvis", "")
        music_query = music_query.replace("mj", "")
        music_query = music_query.replace("play music", "")
        music_query = music_query.replace("play song", "")
        music_query = music_query.strip()

        if music_query:

            url = (
                "https://www.youtube.com/results?search_query="
                + quote(music_query)
            )

            webbrowser.open(url)

            return f"Playing {music_query} on YouTube."

        webbrowser.open(
            "https://www.youtube.com/results?search_query=music"
        )

        return "Opening music on YouTube."

    # ---------------------------------------------------------
    # YOUTUBE
    # ---------------------------------------------------------

    if intent == "youtube" or "youtube" in command:

        webbrowser.open("https://www.youtube.com")

        return "Opening YouTube."

    # ---------------------------------------------------------
    # CHROME
    # ---------------------------------------------------------

    if intent == "chrome" or "chrome" in command:

        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expandvars(
                r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
            ),
        ]

        for path in chrome_paths:

            if os.path.exists(path):

                subprocess.Popen(path)

                return "Opening Chrome."

        return "I couldn't find Chrome."

    # ---------------------------------------------------------
    # CALCULATOR
    # ---------------------------------------------------------

    if (
        intent == "calculator"
        or "calculator" in command
        or "calc" in command
    ):

        subprocess.Popen("calc.exe")

        return "Opening Calculator."

    # ---------------------------------------------------------
    # NOTEPAD
    # ---------------------------------------------------------

    if intent == "notepad" or "notepad" in command:

        subprocess.Popen("notepad.exe")

        return "Opening Notepad."

    # ---------------------------------------------------------
    # FILE EXPLORER
    # ---------------------------------------------------------

    if (
        intent == "explorer"
        or "file explorer" in command
        or "explorer" in command
    ):

        subprocess.Popen("explorer.exe")

        return "Opening File Explorer."

    # ---------------------------------------------------------
    # SETTINGS
    # ---------------------------------------------------------

    if intent == "settings" or "settings" in command:

        os.system("start ms-settings:")

        return "Opening Windows Settings."

    # ---------------------------------------------------------
    # TASK MANAGER
    # ---------------------------------------------------------

    if (
        intent == "task manager"
        or "task manager" in command
    ):

        subprocess.Popen("taskmgr.exe")

        return "Opening Task Manager."

    # ---------------------------------------------------------
    # DOWNLOADS
    # ---------------------------------------------------------

    if intent == "downloads" or "downloads" in command:

        downloads = os.path.expanduser("~/Downloads")

        if os.path.exists(downloads):

            os.startfile(downloads)

            return "Opening Downloads."

        return "I couldn't find the Downloads folder."

    # ---------------------------------------------------------
    # JARVIS / MJ PROJECT FOLDER
    # ---------------------------------------------------------

    if (
        intent == "jarvis folder"
        or "jarvis folder" in command
        or "jarvis project" in command
        or "mj project" in command
        or "mj folder" in command
    ):

        project_folder = (
            r"C:\Users\Jarvis\Documents\JarvisOS"
        )

        if os.path.exists(project_folder):

            os.startfile(project_folder)

            return "Opening the MJ OS project."

        return "I couldn't find the MJ OS project folder."

    # ---------------------------------------------------------
    # CAMERA
    # ---------------------------------------------------------

    if (
        intent == "open camera"
        or "open camera" in command
    ):

        from vision.camera import open_camera

        open_camera()

        return "Opening the camera."

    # ---------------------------------------------------------
    # VS CODE
    # ---------------------------------------------------------

    if (
        intent == "vscode"
        or "vs code" in command
        or "vscode" in command
    ):

        vscode_paths = [

            os.path.expandvars(
                r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"
            ),

            r"C:\Program Files\Microsoft VS Code\Code.exe",

        ]

        for path in vscode_paths:

            if os.path.exists(path):

                subprocess.Popen(path)

                return "Opening Visual Studio Code."

        return "I couldn't find Visual Studio Code."

    # ---------------------------------------------------------
    # LOCK COMPUTER
    # ---------------------------------------------------------

    if intent == "lock" or "lock computer" in command:

        os.system(
            "rundll32.exe user32.dll,LockWorkStation"
        )

        return "Locking the computer."

    # ---------------------------------------------------------
    # EXIT
    # ---------------------------------------------------------

    if command in [
        "stop",
        "exit",
        "quit",
        "goodbye",
        "shutdown mj",
        "stop mj"
    ]:

        return "EXIT"

    # ---------------------------------------------------------
    # WEATHER
    # ---------------------------------------------------------

    if (
        intent == "weather"
        or "weather" in command
        or "temperature" in command
        or "forecast" in command
    ):

        return get_weather_for_command(command)

    # ---------------------------------------------------------
    # WEB SEARCH
    # ---------------------------------------------------------

    if (
        intent == "search"
        or "search the web" in command
        or command.startswith("search ")
    ):

        query = command

        query = query.replace(
            "search the web for",
            ""
        )

        query = query.replace(
            "search the web",
            ""
        )

        query = query.replace(
            "search for",
            ""
        )

        query = query.replace(
            "search",
            ""
        )

        query = query.strip()

        if query:

            return search_web(query)

        return "What should I search for?"

    # ---------------------------------------------------------
    # REMEMBER
    # ---------------------------------------------------------

    if (
        intent == "remember"
        or "remember that" in command
    ):

        if "remember that" in command:

            information = command.split(
                "remember that",
                1
            )[1].strip()

        else:

            information = command.replace(
                "remember",
                "",
                1
            ).strip()

        if information:

            if " is " in information:

                key, value = information.split(
                    " is ",
                    1
                )

                remember(
                    key.strip(),
                    value.strip()
                )

                return (
                    f"I will remember that your "
                    f"{key.strip()} is {value.strip()}."
                )

            remember(
                "note",
                information
            )

            return "I will remember that."

        return "What should I remember?"

    # ---------------------------------------------------------
    # RECALL
    # ---------------------------------------------------------

    if (
        intent == "recall"
        or "what is my" in command
    ):

        key = command.replace(
            "what is my",
            ""
        ).strip().rstrip("?")

        value = recall(key)

        if value:

            return (
                f"Your {key} is {value}."
            )

        return (
            f"I don't remember your {key} yet."
        )

    # ---------------------------------------------------------
    # SCREEN AI
    # ---------------------------------------------------------

    if (
        "explain screen" in command
        or "summarize screen" in command
        or "what is on my screen" in command
    ):

        return explain_screen()

    # ---------------------------------------------------------
    # FIND FILE
    # ---------------------------------------------------------

    if command.startswith("find "):

        filename = command.replace(
            "find",
            "",
            1
        ).strip()

        if not filename:

            return "What should I find?"

        path = find_file(filename)

        if path:

            os.startfile(path)

            return (
                f"I found and opened {filename}."
            )

        return (
            f"I couldn't find {filename}."
        )

    # ---------------------------------------------------------
    # NOTES
    # ---------------------------------------------------------

    if command.startswith("take a note"):

        note = command.replace(
            "take a note",
            "",
            1
        ).strip()

        if not note:

            return "What should I write in the note?"

        add_note(note)

        return "Your note has been saved."

    # ---------------------------------------------------------
    # SHOW NOTES
    # ---------------------------------------------------------

    if command == "show my notes":

        notes = get_notes()

        if not notes:

            return "You don't have any notes."

        result = ""

        for key, value in notes.items():

            result += (
                f"{key}. {value}\n"
            )

        return result

    # ---------------------------------------------------------
    # TASKS
    # ---------------------------------------------------------

    if command.startswith("add task"):

        task = command.replace(
            "add task",
            "",
            1
        ).strip()

        if not task:

            return "What task should I add?"

        add_task(task)

        return "Task added."

    # ---------------------------------------------------------
    # SHOW TASKS
    # ---------------------------------------------------------

    if command == "show my tasks":

        tasks = get_tasks()

        if not tasks:

            return "You don't have any tasks."

        result = ""

        for key, value in tasks.items():

            status = (
                "Done"
                if value["done"]
                else "Pending"
            )

            result += (
                f"{key}. "
                f"{value['task']} "
                f"({status})\n"
            )

        return result

    # ---------------------------------------------------------
    # VISION AI
    # ---------------------------------------------------------

    if (
        "what do you see" in command
        or "look around" in command
    ):

        return analyze_scene()

    # ---------------------------------------------------------
    # NOTHING MATCHED
    # ---------------------------------------------------------

    return None