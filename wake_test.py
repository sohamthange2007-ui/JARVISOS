from wake import wait_for_wake_word

while True:
    wait_for_wake_word()

    print("🤖 JARVIS ACTIVATED!")

    answer = input("Press Enter to put Jarvis back to sleep...")

    print("💤 Going back to sleep...")