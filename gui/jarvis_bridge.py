import threading
import traceback

from PySide6.QtCore import QObject, Signal

from listener import listen
from wake import wait_for_wake_word
from brain import ask
from speak import speak


class JarvisBridge(QObject):

    # Signals sent safely to the MJ HUD
    state_changed = Signal(str)
    message_changed = Signal(str)

    def __init__(self):
        super().__init__()

        self.running = False
        self.thread = None

    # ==========================================================
    # START MJ
    # ==========================================================

    def start(self):

        if self.running:
            print("MJ is already running.")
            return

        self.running = True

        self.thread = threading.Thread(
            target=self.voice_loop,
            daemon=True
        )

        self.thread.start()

        print("MJ background voice thread started.")

    # ==========================================================
    # STOP MJ
    # ==========================================================

    def stop(self):

        print("Stopping MJ...")

        self.running = False

    # ==========================================================
    # MAIN VOICE LOOP
    # ==========================================================

    def voice_loop(self):

        print()
        print("=" * 55)
        print("              MJ OS VOICE SYSTEM")
        print("=" * 55)
        print()

        # ------------------------------------------------------
        # Initial greeting
        # ------------------------------------------------------

        self.set_state("INITIALIZING")
        self.set_message("Initializing MJ voice system...")

        try:
            speak(
                "Hey, welcome sir,  I'm MJ. What can I help you with?"
            )
        except Exception as e:
            print("Greeting error:", e)

        # ------------------------------------------------------
        # CONTINUOUS LOOP
        # ------------------------------------------------------

        while self.running:

            try:

                # ==================================================
                # WAIT FOR "HEY MJ"
                # ==================================================

                self.set_state("STANDBY")
                self.set_message("Waiting for Hey MJ...")

                print()
                print("💤 MJ is sleeping...")
                print("Say: Hey MJ")

                if not self.running:
                    break

                wake_result = wait_for_wake_word()

                if not self.running:
                    break

                # Some wake functions return True,
                # others simply return after detecting the word.
                print("✅ MJ activated!")

                self.set_state("LISTENING")
                self.set_message("Listening...")

                # ==================================================
                # LISTEN TO USER COMMAND
                # ==================================================

                print()
                print("🎤 MJ LISTENING...")
                print("Speak now...")

                text = listen()

                if not self.running:
                    break

                # --------------------------------------------------
                # Empty result
                # --------------------------------------------------

                if not text or not text.strip():

                    print("⚠️ MJ did not hear anything.")

                    self.set_state("STANDBY")
                    self.set_message("I didn't hear that.")

                    try:
                        speak("Sorry sir, I didn't hear that.")
                    except Exception:
                        pass

                    continue

                text = text.strip()

                print()
                print("👤 YOU:", text)

                self.set_message(text)

                # ==================================================
                # AI PROCESSING
                # ==================================================

                self.set_state("PROCESSING")
                self.set_message("Analyzing your request...")

                print()
                print("🧠 MJ ANALYZING...")

                response = ask(text)

                if not self.running:
                    break

                if not response:
                    response = "I'm sorry sir, I couldn't find an answer."

                response = str(response)

                print()
                print("🤖 MJ:", response)

                # ==================================================
                # SPEAK ANSWER
                # ==================================================

                self.set_state("SPEAKING")
                self.set_message(response)

                print()
                print("🔊 MJ SPEAKING...")

                speak(response)

                # ==================================================
                # RETURN TO STANDBY
                # ==================================================

                if self.running:

                    self.set_state("STANDBY")
                    self.set_message("Waiting for Hey MJ...")

            except Exception as e:

                print()
                print("❌ MJ VOICE LOOP ERROR:")
                print(e)

                traceback.print_exc()

                self.set_state("ERROR")
                self.set_message("Voice system error")

                # Don't kill MJ because of one bad command
                if self.running:

                    try:
                        speak(
                            "I encountered a small problem, sir. "
                            "Please try again."
                        )
                    except Exception:
                        pass

                    self.set_state("STANDBY")
                    self.set_message("Waiting for Hey MJ...")

    # ==========================================================
    # SIGNAL HELPERS
    # ==========================================================

    def set_state(self, state):

        print("STATE:", state)

        self.state_changed.emit(state)

    def set_message(self, message):

        self.message_changed.emit(str(message))
