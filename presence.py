import threading
import time

user_present = True


def set_present(status):
    global user_present
    user_present = status


def is_present():
    return user_present


def monitor_presence(recognize_face):
    while True:
        try:
            name = recognize_face()

            if name:
                set_present(True)
            else:
                set_present(False)

        except Exception as e:
            print("Presence Monitor Error:", e)

        time.sleep(2)


def start_presence_monitor(recognize_face):
    threading.Thread(
        target=monitor_presence,
        args=(recognize_face,),
        daemon=True
    ).start()