import sounddevice as sd
from scipy.io.wavfile import write

fs = 16000
duration = 5  # seconds

print("🎤 Speak now...")

recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
sd.wait()

write("voice.wav", fs, recording)

print("✅ Recording saved as voice.wav")