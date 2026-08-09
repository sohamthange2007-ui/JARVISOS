from vision.face_recognition import recognize_face


def unlock():
    print("🔒 Face authentication required...")

    while True:
        name = recognize_face()

        if name:
            print(f"✅ Welcome {name}")
            return name

        print("❌ Face not recognized. Trying again...")    