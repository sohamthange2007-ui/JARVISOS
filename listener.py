import os
import tempfile

import numpy as np
import sounddevice as sd
import soundfile as sf
import whisper


# ==========================================================
# SETTINGS
# ==========================================================

SAMPLE_RATE = 16000
RECORD_SECONDS = 6

# "small" = better accuracy, slower
# "base"  = faster, less accurate
MODEL_NAME = "small"


# ==========================================================
# LOAD WHISPER
# ==========================================================

print("Loading Whisper model...")
model = whisper.load_model(MODEL_NAME)
print("Whisper ready.")


# ==========================================================
# AUDIO SETTINGS
# ==========================================================

def get_audio_level(audio):
    return float(np.sqrt(np.mean(audio ** 2)))


# ==========================================================
# LISTEN
# ==========================================================

def listen():

    temp_file = None

    try:

        print()
        print("🎤 MJ LISTENING...")
        print("Speak now...")

        audio = sd.rec(
            int(RECORD_SECONDS * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        audio = audio.flatten()

        level = get_audio_level(audio)
        peak = float(np.max(np.abs(audio)))

        print(f"🔊 Audio level: {level:.5f}")
        print(f"📈 Peak level: {peak:.5f}")

        # --------------------------------------------------
        # Ignore extremely quiet recordings
        # --------------------------------------------------

        if level < 0.002:

            print("⚠️ No clear speech detected.")

            return ""


        # --------------------------------------------------
        # Remove DC offset
        # --------------------------------------------------

        audio = audio - np.mean(audio)


        # --------------------------------------------------
        # Normalize audio
        # --------------------------------------------------

        max_value = np.max(np.abs(audio))

        if max_value > 0:

            audio = audio / max_value


        # --------------------------------------------------
        # Save temporary WAV
        # --------------------------------------------------

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as temp:

            temp_file = temp.name

            sf.write(
                temp_file,
                audio,
                SAMPLE_RATE
            )


        print("🧠 Transcribing...")


        # --------------------------------------------------
        # WHISPER
        # --------------------------------------------------

        result = model.transcribe(
            temp_file,

            language="en",

            fp16=False,

            temperature=0,

            condition_on_previous_text=False,

            no_speech_threshold=0.6,

            logprob_threshold=-1.0,

            compression_ratio_threshold=2.4
        )


        text = result.get(
            "text",
            ""
        ).strip()


        # --------------------------------------------------
        # CLEAN RESULT
        # --------------------------------------------------

        if not text:

            print("⚠️ No words detected.")

            return ""


        print(
            "✅ You said:",
            text
        )

        return text


    except Exception as e:

        print(
            "❌ Listener error:",
            e
        )

        return ""


    finally:

        if temp_file and os.path.exists(temp_file):

            try:
                os.remove(temp_file)

            except Exception:
                pass