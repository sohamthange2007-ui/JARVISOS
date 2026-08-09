import os
import subprocess
import webbrowser
from memory import recall, remember
from web_search import search_web
from weather import get_weather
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

    intent = None
    try:
        intent = detect_intent(command)
    except Exception:
        intent = None

    # Intent-based shortcuts
    if intent == "youtube" or "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    if intent == "chrome" or "chrome" in command:
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
        ]
        for path in chrome_paths:
            if os.path.exists(path):
                subprocess.Popen(path)
                return "Opening Chrome."
        return "I couldn't find Chrome."

    if intent == "calculator" or "calculator" in command or "calc" in command:
        subprocess.Popen("calc.exe")
        return "Opening Calculator."

    if intent == "notepad" or "notepad" in command:
        subprocess.Popen("notepad.exe")
        return "Opening Notepad."

    if intent == "explorer" or "file explorer" in command or "explorer" in command:
        subprocess.Popen("explorer.exe")
        return "Opening File Explorer."

    if intent == "settings" or "setting" in command:
        os.system("start ms-settings:")
        return "Opening Windows Settings."

    if intent == "task manager" or "task manager" in command:
        subprocess.Popen("taskmgr.exe")
        return "Opening Task Manager."

    if intent == "downloads" or "downloads" in command:
        downloads = os.path.expanduser("~/Downloads")
        if os.path.exists(downloads):
            os.startfile(downloads)
            return "Opening Downloads."
        return "I couldn't find the Downloads folder."

    if intent == "jarvis folder" or "jarvis project" in command or "jarvis folder" in command:
        jarvis_folder = r"C:\Users\Jarvis\Documents\JarvisOS"
        if os.path.exists(jarvis_folder):
            os.startfile(jarvis_folder)
            return "Opening the Jarvis project."
        return "I couldn't find the Jarvis folder."

    if intent == "open camera" or "open camera" in command:
        from vision.camera import open_camera
        open_camera()
        return "Opening the camera."

    if intent == "vscode" or "vs code" in command or "vscode" in command:
        vscode_paths = [
            os.path.expandvars(r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"),
            r"C:\Program Files\Microsoft VS Code\Code.exe",
        ]
        for path in vscode_paths:
            if os.path.exists(path):
                subprocess.Popen(path)
                return "Opening Visual Studio Code."
        return "I couldn't find Visual Studio Code."

    if intent == "lock" or "lock" in command:
        os.system("rundll32.exe user32.dll,LockWorkStation")
        return "Locking the computer."

    if command in ["stop", "exit", "quit", "goodbye"]:
        return "EXIT"

    if intent == "weather" or "weather" in command:
        city = "Ahilyanagar"
        if " in " in command:
            city = command.split(" in ", 1)[1].strip()
        return get_weather(city)

    if intent == "search" or "search" in command or "search the web" in command:
        query = command
        query = query.replace("search the web for", "")
        query = query.replace("search the web", "")
        query = query.replace("search for", "")
        query = query.replace("search", "")
        query = query.strip()
        if query:
            return search_web(query)
        return "What should I search for?"

    if intent == "remember" or "remember that" in command:
        information = command.split("remember that", 1)[1].strip()
        if information:
            if " is " in information:
                key, value = information.split(" is ", 1)
                remember(key.strip(), value.strip())
                return f"I will remember that your {key.strip()} is {value.strip()}."
            remember("note", information)
            return "I will remember that."
        return "What should I remember?"

    if intent == "recall" or "what is my" in command:
        key = command.replace("what is my", "").strip().rstrip("?")
        value = recall(key)
        if value:
            return f"Your {key} is {value}."
        return f"I don't remember your {key} yet."

    if "explain screen" in command or "summarize screen" in command:
        return explain_screen()

    if command.startswith("find "):
        filename = command.replace("find", "", 1).strip()
        if not filename:
            return "What should I find?"

        path = find_file(filename)
        if path:
            os.startfile(path)
            return f"I found and opened {filename}."
        return f"I couldn't find {filename}."

    # ---------------- Notes ----------------

    if command.startswith("take a note"):
        note = command.replace("take a note", "").strip()

        add_note(note)

        return "Your note has been saved."


    if command == "show my notes":

        notes = get_notes()

        if not notes:
            return "You don't have any notes."

        result = ""

        for key, value in notes.items():
            result += f"{key}. {value}\n"

        return result


    # ---------------- Tasks ----------------

    if command.startswith("add task"):

        task = command.replace("add task", "").strip()

        add_task(task)

        return "Task added."


    if command == "show my tasks":

        tasks = get_tasks()

        if not tasks:
            return "You don't have any tasks."

        result = ""

        for key, value in tasks.items():
            status = "Done" if value["done"] else "Pending"

            result += f"{key}. {value['task']} ({status})\n"

        return result

    # ---------------- Vision AI ----------------

    if "what do you see" in command or "look around" in command:
        return analyze_scene()

    # No command matched
    return None