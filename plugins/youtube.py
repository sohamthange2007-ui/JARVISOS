import webbrowser


def run(command):
    command = command.lower()

    if "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    return None
