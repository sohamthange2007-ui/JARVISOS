import whisper

model = whisper.load_model("tiny")

result = model.transcribe("voice.wav")

print("You said:")
print(result["text"])