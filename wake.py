import speech_recognition as sr


def wait_for_wake_word():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n💤 Jarvis is sleeping...")
        print("Say: Hey Jarvis")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        while True:
            try:
                audio = recognizer.listen(
                    source,
                    timeout=None,
                    phrase_time_limit=4
                )

                text = recognizer.recognize_google(audio).lower()

                print("Heard:", text)

                if "hey jarvis" in text or "jarvis" in text:
                    return True

            except sr.UnknownValueError:
                pass

            except sr.RequestError:
                print("Speech recognition service unavailable.")