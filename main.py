from brain import ask
from commands import execute_command
from gui import JarvisGUI
from listener import listen
from speak import speak
from wake import wait_for_wake_word
from memory import remember, recall
from security import unlock
from presence import start_presence_monitor, is_present
from vision.face_recognition import recognize_face
from vision.live_vision import start_live_vision

import threading

threading.Thread(
    target=start_live_vision,
    daemon=True
).start()

gui = JarvisGUI()


def jarvis():
    gui.set_status("💤 Sleeping")
    speak("Jarvis is ready.")

    while True:

        # -----------------------------
        # Wait for wake word
        # -----------------------------
        gui.set_status("💤 Sleeping")
        wait_for_wake_word()

        # -----------------------------
        # Listening
        # -----------------------------
        gui.set_status("🎤 Listening")
        gui.add_message("Jarvis", "Yes, I'm listening.")
        speak("Yes, I'm listening.")

        user_text = listen()

        print("DEBUG - Jarvis heard:", repr(user_text))

        if not user_text:
            continue

        gui.add_message("You", user_text)

        # -----------------------------
        # Exit
        # -----------------------------
        if user_text.lower() in ["stop", "exit", "quit", "goodbye"]:

            gui.add_message("Jarvis", "Goodbye.")

            gui.set_status("🛑 Stopping")

            speak("Goodbye.")

            break

        # -----------------------------
        # Windows Commands
        # -----------------------------
        command_result = execute_command(user_text)

        if command_result == "EXIT":

            gui.add_message("Jarvis", "Goodbye.")

            gui.set_status("🛑 Stopping")

            speak("Goodbye.")

            break

        if command_result:

            gui.add_message("Jarvis", command_result)

            gui.set_status("🗣️ Speaking")

            speak(command_result)

            continue

        # -----------------------------
        # Memory Recall
        # -----------------------------
        if user_text.lower().startswith("what is"):

            key = user_text[8:].strip()

            value = recall(key)

            if value:

                answer = f"{key} is {value}."

            else:

                answer = "I don't know that yet."

            gui.add_message("Jarvis", answer)

            gui.set_status("🗣️ Speaking")

            speak(answer)

            continue

        # -----------------------------
        # Memory Save
        # -----------------------------
        if user_text.lower().startswith("remember"):

            try:

                text = user_text[9:].strip()

                key, value = text.split(" is ", 1)

                remember(key.strip(), value.strip())

                answer = f"Okay, I'll remember that {key.strip()} is {value.strip()}."

            except ValueError:

                answer = "Please say it like: Remember my favorite language is Python."

            gui.add_message("Jarvis", answer)

            gui.set_status("🗣️ Speaking")

            speak(answer)

            continue

        # -----------------------------
        # AI
        # -----------------------------
        gui.set_status("🧠 Thinking")

        print(">>> Calling ask()")

        try:

            answer = ask(user_text)

        except Exception as e:

            print(">>> ERROR:", e)

            answer = "Sorry, I encountered an error."

        print(">>> AI Answer:", answer)

        gui.add_message("Jarvis", answer)

        gui.set_status("🗣️ Speaking")

        speak(answer)


def main():
    user = unlock()
    gui.add_message("Jarvis", f"Welcome {user}")
    threading.Thread(target=jarvis, daemon=True).start()
    gui.run()


if __name__ == "__main__":
    main()