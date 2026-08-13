import pyttsx3
import threading

# ==========================================================
# MJ OS — FEMALE VOICE
# ==========================================================

_engine = None
_voice_lock = threading.Lock()


# ==========================================================
# CREATE MJ VOICE ENGINE
# ==========================================================

def create_engine():

    engine = pyttsx3.init("sapi5")

    voices = engine.getProperty("voices")

    print("\n===== AVAILABLE VOICES =====")

    for i, voice in enumerate(voices):
        print(
            f"{i}: {voice.name} | {voice.id}"
        )

    print("============================")

    # ------------------------------------------------------
    # Find Microsoft Zira
    # ------------------------------------------------------

    selected_voice = None

    for voice in voices:

        if "zira" in voice.name.lower():

            selected_voice = voice
            break

    # ------------------------------------------------------
    # Select Zira
    # ------------------------------------------------------

    if selected_voice:

        engine.setProperty(
            "voice",
            selected_voice.id
        )

        print(
            f"✅ MJ female voice: "
            f"{selected_voice.name}"
        )

    else:

        print(
            "⚠️ Microsoft Zira not found."
        )

        if voices:

            engine.setProperty(
                "voice",
                voices[0].id
            )

            print(
                f"Using fallback voice: "
                f"{voices[0].name}"
            )

    # ------------------------------------------------------
    # MJ voice settings
    # ------------------------------------------------------

    engine.setProperty(
        "rate",
        175
    )

    engine.setProperty(
        "volume",
        1.0
    )

    return engine


# ==========================================================
# GET ENGINE
# ==========================================================

def get_engine():

    global _engine

    if _engine is None:

        _engine = create_engine()

    return _engine


# ==========================================================
# SPEAK
# ==========================================================

def speak(text):

    global _engine

    if not text:
        return

    text = str(text).strip()

    if not text:
        return

    print(
        f"🔊 MJ: {text}"
    )

    try:

        # Prevent two MJ voice commands
        # from speaking at the same time.

        with _voice_lock:

            engine = get_engine()

            engine.say(text)

            engine.runAndWait()

            print(
                "✅ MJ finished speaking."
            )

    except Exception as e:

        print(
            f"❌ MJ voice error: {e}"
        )

        # Reset the engine if SAPI5 fails.

        try:

            if _engine:

                _engine.stop()

        except Exception:
            pass

        _engine = None


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print()
    print("=" * 60)
    print("           MJ OS VOICE SYSTEM TEST")
    print("=" * 60)

    speak(
        "Hey, welcome sir. "
        "I'm MJ. "
        "My female voice system is working."
    )

    print()
    print("=" * 60)
    print("MJ voice test complete.")
    print("=" * 60)
