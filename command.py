import os

from memory import remember, recall

def execute(command):

    command = command.lower()

    if "chrome" in command:
        os.system("start chrome")
        return "Opening Chrome."

    elif "notepad" in command:
        os.system("start notepad")
        return "Opening Notepad."

    elif "calculator" in command:
        os.system("start calc")
        return "Opening Calculator."

    elif "exit" in command:
        return "exit"

    else:
        return "Sorry, I don't know that command."