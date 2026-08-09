import speech_recognition as sr

MIC_DEVICE = 8

r = sr.Recognizer()

try:
    with sr.Microphone(device_index=MIC_DEVICE) as source:
        print("Microphone opened successfully.")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Speak now...")
        audio = r.listen(source, timeout=10)

    print(r.recognize_google(audio, language="en-IN"))

except Exception as e:
    print("ERROR:", e)