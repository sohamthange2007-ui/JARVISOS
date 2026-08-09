import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("voice", "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_EN-US_DAVID_11.0")

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()