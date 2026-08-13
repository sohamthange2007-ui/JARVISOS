from listener import listen


def wait_for_wake_word():
    print("\n💤 MJ OS is sleeping...")
    print("Say: Hey MJ")

    while True:
        text = listen()

        if not text:
            continue

        text = text.lower().strip()

        # MJ wake words
        if (
            "hey mj" in text
            or "hey em jay" in text
            or "mj" in text
        ):
            print("🟢 MJ activated!")
            return True