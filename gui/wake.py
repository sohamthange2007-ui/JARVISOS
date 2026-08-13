# gui/wake.py

from listener import listen


def wait_for_wake_word():
    """Wait until MJ hears a wake phrase."""

    print("\n💤 MJ OS is sleeping...")
    print("Say: Hey MJ")

    while True:
        text = listen()

        if not text:
            continue

        normalized = text.lower().strip()

        print(f"👂 Wake listener heard: {normalized}")

        if (
            "hey mj" in normalized
            or "hey em jay" in normalized
            or normalized == "mj"
            or normalized.startswith("mj ")
        ):
            print("🟢 MJ activated!")
            return True


if __name__ == "__main__":
    if wait_for_wake_word():
        print("MJ is awake!")
