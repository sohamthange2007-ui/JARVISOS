import tempfile
import os

# Allow configuring a local ffmpeg binary or folder via environment variable.
# If `FFMPEG_BIN` points to the ffmpeg executable or `FFMPEG_PATH` points to
# the folder containing ffmpeg, prepend it to PATH so libraries (whisper)
# can find ffmpeg without a global PATH change.
ffmpeg_bin = os.getenv("FFMPEG_BIN") or os.getenv("FFMPEG_PATH")
if ffmpeg_bin:
    ffmpeg_dir = ffmpeg_bin if os.path.isdir(ffmpeg_bin) else os.path.dirname(ffmpeg_bin)
    os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")

import numpy as np
import sounddevice as sd
import soundfile as sf
import whisper

print("Loading Whisper model...")
model = whisper.load_model("base")   # Change to "tiny" if you want faster performance

SAMPLE_RATE = 16000
RECORD_SECONDS = 6


def listen():
    try:
        print("\n🎤 Listening...")

        audio = sd.rec(
            int(RECORD_SECONDS * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp:
            sf.write(temp.name, audio, SAMPLE_RATE)
            temp_file = temp.name

        print("🧠 Transcribing...")

        result = model.transcribe(
            temp_file,
            language="en",
            fp16=False
        )

        os.remove(temp_file)

        text = result["text"].strip()

        print("✅ You said:", text)

        return text

    except Exception as e:
        print("❌ Whisper Error:", e)
        return ""