import sys
import os

# Allow importing files from the JARVISOS root
ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


from PySide6.QtCore import QObject, Signal


class HUDController(QObject):

    state_changed = Signal(str)
    message_changed = Signal(str)

    def __init__(self):
        super().__init__()

        self.state = "STANDBY"

    def set_state(self, state):
        self.state = state
        self.state_changed.emit(state)

    def standby(self):
        self.set_state("STANDBY")
        self.message_changed.emit(
            "Awaiting your command..."
        )

    def listening(self):
        self.set_state("LISTENING")
        self.message_changed.emit(
            "Listening..."
        )

    def processing(self):
        self.set_state("PROCESSING")
        self.message_changed.emit(
            "Analyzing..."
        )

    def speaking(self):
        self.set_state("SPEAKING")
        self.message_changed.emit(
            "Speaking..."
        )

    def error(self, message):
        self.set_state("ERROR")
        self.message_changed.emit(message)