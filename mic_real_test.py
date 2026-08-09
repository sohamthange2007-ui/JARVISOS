import speech_recognition as sr

recognizer = sr.Recognizer()

mic = sr.Microphone(device_index=1)

with mic as source:
    print("🎤 Microphone ready.")
    print("Say: Hello Jarvis")

    recognizer.adjust_for_ambient_noise(source, duration=1)

    try:
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=8
        )

        print("🧠 Processing...")

        text = recognizer.recognize_google(audio)

        print("✅ Jarvis heard:", text)

    except sr.WaitTimeoutError:
        print("❌ No speech detected.")

    except sr.UnknownValueError:
        print("❌ Speech was detected but couldn't be understood.")

    except sr.RequestError as e:
        print("❌ Speech service error:", e)