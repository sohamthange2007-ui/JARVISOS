from listener import listen
from brain import ask
from speak import speak
from router import detect_intent
from computer import execute_computer_command


# ==========================================================
# MJ OS — ASSISTANT ENGINE
# ==========================================================

def process_command(text):

    if not text:
        return

    print()
    print("=" * 60)
    print(f"🎤 YOU: {text}")

    intent = detect_intent(text)

    print(f"🧠 INTENT: {intent}")

    # ------------------------------------------------------
    # COMPUTER
    # ------------------------------------------------------

    if intent == "computer":

        response = execute_computer_command(text)

        print(f"💻 MJ: {response}")

        speak(response)

        return


    # ------------------------------------------------------
    # NORMAL AI CHAT
    # ------------------------------------------------------

    if intent == "chat":

        response = ask(text)

        print(f"🧠 MJ: {response}")

        speak(response)

        return


    # ------------------------------------------------------
    # WEATHER / WEB
    # ------------------------------------------------------

    # These will be connected to their tools next.
    if intent == "weather":

        response = ask(
            "The user asked about weather: " + text
        )

        print(f"🌦️ MJ: {response}")

        speak(response)

        return


    if intent == "web":

        response = ask(
            "The user wants current information: " + text
        )

        print(f"🌐 MJ: {response}")

        speak(response)

        return


# ==========================================================
# VOICE LOOP
# ==========================================================

def run():

    print("=" * 60)
    print("              MJ OS ASSISTANT")
    print("=" * 60)

    speak(
        "I'm ready, sir. What would you like me to do?"
    )

    while True:

        try:

            print()
            print("🎤 MJ LISTENING...")

            text = listen()

            if not text:
                continue

            # Exit commands
            lower = text.lower()

            if (
                "goodbye mj" in lower
                or "exit mj" in lower
                or "stop mj" in lower
            ):

                speak("Goodbye, sir.")

                break

            process_command(text)

        except KeyboardInterrupt:

            print("\nMJ stopped.")

            break

        except Exception as e:

            print(f"❌ Assistant error: {e}")


# ==========================================================
# START
# ==========================================================

if __name__ == "__main__":
    run()