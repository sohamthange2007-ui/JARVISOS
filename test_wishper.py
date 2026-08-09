from listener import listen

while True:
    text = listen()

    if text:
        print("Jarvis heard:", text)