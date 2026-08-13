import sys
import math
import random

import psutil

from PySide6.QtCore import Qt, QTimer, QPointF
from PySide6.QtGui import QColor, QPainter, QPen, QFont
from PySide6.QtWidgets import QApplication, QWidget

from gui.jarvis_bridge import JarvisBridge


class JarvisHUD(QWidget):

    def __init__(self):
        super().__init__()

        # ==================================================
        # MJ OS WINDOW
        # ==================================================

        self.setWindowTitle("MJ OS")

        self.setWindowFlag(
            Qt.FramelessWindowHint
        )

        self.showFullScreen()

        # ==================================================
        # MJ BRIDGE
        # ==================================================

        self.bridge = JarvisBridge()

        self.bridge.state_changed.connect(
            self.update_state
        )

        self.bridge.message_changed.connect(
            self.update_message
        )

        # ==================================================
        # MJ STATE
        # ==================================================

        self.state = "INITIALIZING"

        self.message = (
            "Initializing MJ OS..."
        )

        # ==================================================
        # ANIMATION
        # ==================================================

        self.angle = 0
        self.pulse = 0

        # ==================================================
        # SYSTEM STATISTICS
        # ==================================================

        self.cpu = 0
        self.ram = 0
        self.gpu = 0

        # ==================================================
        # PARTICLES
        # ==================================================

        self.particles = []

        for _ in range(350):

            self.particles.append({
                "angle": random.random() * math.pi * 2,
                "radius": random.randint(150, 650),
                "speed": random.uniform(
                    0.001,
                    0.006
                )
            })

        # ==================================================
        # MAIN ANIMATION TIMER
        # ==================================================

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.animate
        )

        self.timer.start(16)

        # ==================================================
        # SYSTEM MONITOR TIMER
        # ==================================================

        self.system_timer = QTimer(self)

        self.system_timer.timeout.connect(
            self.update_system_stats
        )

        self.system_timer.start(1000)

        self.update_system_stats()

        # ==================================================
        # START MJ
        # ==================================================

        QTimer.singleShot(
            1000,
            self.start_mj
        )

    # ======================================================
    # START MJ
    # ======================================================

    def start_mj(self):

        self.state = "INITIALIZING"

        self.message = (
            "Hey, welcome, sir. I'm MJ. What can I help you with?"
        )

        self.update()

        self.bridge.start()

    # ======================================================
    # STATE UPDATE
    # ======================================================

    def update_state(self, state):

        self.state = state

        self.update()

    # ======================================================
    # MESSAGE UPDATE
    # ======================================================

    def update_message(self, message):

        self.message = message

        self.update()

    # ======================================================
    # ANIMATION
    # ======================================================

    def animate(self):

        self.angle += 0.7

        self.pulse += 0.08

        for particle in self.particles:

            particle["angle"] += (
                particle["speed"]
            )

        self.update()

    # ======================================================
    # SYSTEM MONITOR
    # ======================================================

    def update_system_stats(self):

        self.cpu = psutil.cpu_percent(
            interval=None
        )

        self.ram = (
            psutil.virtual_memory().percent
        )

        # GPU monitoring can be added later.
        self.gpu = 0

        self.update()

    # ======================================================
    # PARTICLES
    # ======================================================

    def draw_particles(
        self,
        painter,
        center
    ):

        painter.setPen(
            Qt.NoPen
        )

        for particle in self.particles:

            x = (
                center.x()
                + math.cos(
                    particle["angle"]
                )
                * particle["radius"]
            )

            y = (
                center.y()
                + math.sin(
                    particle["angle"]
                )
                * particle["radius"]
                * 0.55
            )

            alpha = random.randint(
                40,
                150
            )

            painter.setBrush(
                QColor(
                    255,
                    170,
                    50,
                    alpha
                )
            )

            painter.drawEllipse(
                QPointF(x, y),
                1.2,
                1.2
            )

    # ======================================================
    # MJ CORE
    # ======================================================

    def draw_core(
        self,
        painter,
        center
    ):

        painter.save()

        painter.translate(center)

        # --------------------------------------------------
        # OUTER RINGS
        # --------------------------------------------------

        rings = [

            (
                330,
                self.angle,
                80
            ),

            (
                285,
                -self.angle * 0.7,
                100
            ),

            (
                235,
                self.angle * 1.3,
                70
            ),

            (
                190,
                -self.angle * 1.5,
                120
            )
        ]

        for radius, rotation, arc in rings:

            painter.save()

            painter.rotate(
                rotation
            )

            painter.setPen(
                QPen(
                    QColor(
                        255,
                        165,
                        40,
                        150
                    ),
                    2
                )
            )

            painter.drawArc(
                -radius,
                -radius,
                radius * 2,
                radius * 2,
                0,
                arc * 16
            )

            painter.restore()

        # --------------------------------------------------
        # INNER RADIAL LINES
        # --------------------------------------------------

        for i in range(12):

            painter.save()

            painter.rotate(
                i * 30
                + self.angle
            )

            painter.setPen(
                QPen(
                    QColor(
                        255,
                        210,
                        100,
                        100
                    ),
                    1
                )
            )

            painter.drawLine(
                100,
                0,
                165,
                0
            )

            painter.restore()

        painter.restore()

        # --------------------------------------------------
        # PULSING GLOW
        # --------------------------------------------------

        pulse = (
            55
            + math.sin(
                self.pulse
            ) * 8
        )

        for radius in range(
            int(pulse + 50),
            15,
            -8
        ):

            alpha = int(
                4
                + (
                    1
                    - radius
                    / (pulse + 50)
                )
                * 35
            )

            painter.setBrush(
                QColor(
                    255,
                    145,
                    20,
                    alpha
                )
            )

            painter.setPen(
                Qt.NoPen
            )

            painter.drawEllipse(
                center,
                radius,
                radius
            )

        # --------------------------------------------------
        # MAIN CORE
        # --------------------------------------------------

        painter.setBrush(
            QColor(
                255,
                170,
                45,
                240
            )
        )

        painter.setPen(
            QPen(
                QColor(
                    255,
                    230,
                    150
                ),
                3
            )
        )

        painter.drawEllipse(
            center,
            pulse,
            pulse
        )

        # --------------------------------------------------
        # CORE CENTER
        # --------------------------------------------------

        painter.setBrush(
            QColor(
                255,
                245,
                200
            )
        )

        painter.setPen(
            Qt.NoPen
        )

        painter.drawEllipse(
            center,
            18,
            18
        )

    # ======================================================
    # TEXT
    # ======================================================

    def text(
        self,
        painter,
        x,
        y,
        text,
        size=12
    ):

        painter.setFont(
            QFont(
                "Consolas",
                size,
                QFont.Bold
            )
        )

        painter.setPen(
            QColor(
                255,
                190,
                80
            )
        )

        painter.drawText(
            x,
            y,
            text
        )

    # ======================================================
    # LEFT PANEL
    # ======================================================

    def draw_left_panel(
        self,
        painter
    ):

        self.text(
            painter,
            50,
            170,
            "MJ OS MODULES",
            12
        )

        modules = [

            "✓ AI BRAIN       ONLINE",

            "✓ MEMORY         ONLINE",

            "✓ VOICE ENGINE   ONLINE",

            "✓ LISTENER       ONLINE",

            "✓ VISION        READY",

            "✓ WEB SEARCH    READY",

        ]

        for i, module in enumerate(
            modules
        ):

            self.text(
                painter,
                50,
                210 + i * 35,
                module,
                10
            )

    # ======================================================
    # RIGHT PANEL
    # ======================================================

    def draw_right_panel(
        self,
        painter,
        width
    ):

        x = width - 300

        self.text(
            painter,
            x,
            170,
            "SYSTEM STATUS",
            12
        )

        stats = [

            f"CPU             {self.cpu:5.1f}%",

            f"RAM             {self.ram:5.1f}%",

            f"GPU             {self.gpu:5.1f}%",

            "SYSTEM          ONLINE",

            "MJ CORE         ACTIVE",

            "VOICE           READY",

        ]

        for i, stat in enumerate(
            stats
        ):

            self.text(
                painter,
                x,
                210 + i * 35,
                stat,
                10
            )

    # ======================================================
    # BOTTOM PANEL
    # ======================================================

    def draw_bottom(
        self,
        painter,
        width,
        height
    ):

        self.text(
            painter,
            50,
            height - 130,
            f"[ {self.state} ]",
            15
        )

        # --------------------------------------------------
        # CURRENT MESSAGE
        # --------------------------------------------------

        painter.setFont(
            QFont(
                "Consolas",
                11
            )
        )

        painter.setPen(
            QColor(
                210,
                160,
                80
            )
        )

        painter.drawText(
            0,
            height - 90,
            width,
            30,
            Qt.AlignCenter,
            self.message
        )

        # --------------------------------------------------
        # FOOTER
        # --------------------------------------------------

        painter.setFont(
            QFont(
                "Consolas",
                9
            )
        )

        painter.setPen(
            QColor(
                130,
                100,
                60
            )
        )

        painter.drawText(
            0,
            height - 35,
            width,
            20,
            Qt.AlignCenter,
            "MJ OS // NEURAL INTERFACE"
        )

    # ======================================================
    # PAINT EVENT
    # ======================================================

    def paintEvent(
        self,
        event
    ):

        painter = QPainter(
            self
        )

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        width = self.width()

        height = self.height()

        # --------------------------------------------------
        # BACKGROUND
        # --------------------------------------------------

        painter.fillRect(
            self.rect(),
            QColor(
                2,
                3,
                5
            )
        )

        center = QPointF(
            width / 2,
            height / 2 - 20
        )

        # --------------------------------------------------
        # SCAN LINES
        # --------------------------------------------------

        painter.setPen(
            QPen(
                QColor(
                    255,
                    170,
                    40,
                    8
                ),
                1
            )
        )

        for y in range(
            0,
            height,
            6
        ):

            painter.drawLine(
                0,
                y,
                width,
                y
            )

        # --------------------------------------------------
        # PARTICLES
        # --------------------------------------------------

        self.draw_particles(
            painter,
            center
        )

        # --------------------------------------------------
        # MJ CORE
        # --------------------------------------------------

        self.draw_core(
            painter,
            center
        )

        # --------------------------------------------------
        # PANELS
        # --------------------------------------------------

        self.draw_left_panel(
            painter
        )

        self.draw_right_panel(
            painter,
            width
        )

        self.draw_bottom(
            painter,
            width,
            height
        )

        painter.end()

    # ======================================================
    # KEYBOARD
    # ======================================================

    def keyPressEvent(
        self,
        event
    ):

        # ESC = EXIT MJ OS

        if event.key() == Qt.Key_Escape:

            self.bridge.running = False

            self.close()

        # SPACE = CHANGE STATE

        elif event.key() == Qt.Key_Space:

            if self.state == "STANDBY":

                self.state = "LISTENING"

            elif self.state == "LISTENING":

                self.state = "PROCESSING"

            elif self.state == "PROCESSING":

                self.state = "SPEAKING"

            elif self.state == "SPEAKING":

                self.state = "STANDBY"

            else:

                self.state = "STANDBY"

            self.update()


# ==========================================================
# MAIN
# ==========================================================

def main():

    app = QApplication(
        sys.argv
    )

    window = JarvisHUD()

    window.show()

    sys.exit(
        app.exec()
    )


# ==========================================================
# START MJ OS
# ==========================================================

if __name__ == "__main__":

    main()