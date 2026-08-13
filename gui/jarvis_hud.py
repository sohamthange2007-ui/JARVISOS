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

        # ==========================================
        # MJ OS WINDOW
        # ==========================================

        self.setWindowTitle("MJ OS // NEURAL INTERFACE")
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.showFullScreen()

        # ==========================================
        # MJ BRIDGE
        # ==========================================

        self.bridge = JarvisBridge()

        self.bridge.state_changed.connect(
            self.update_state
        )

        self.bridge.message_changed.connect(
            self.update_message
        )

        # ==========================================
        # STATE
        # ==========================================

        self.state = "STANDBY"

        self.message = (
            "MJ OS is ready. Say Hey MJ."
        )

        # ==========================================
        # ANIMATION
        # ==========================================

        self.angle = 0.0
        self.pulse = 0.0
        self.wave = 0.0

        # ==========================================
        # SYSTEM STATS
        # ==========================================

        self.cpu = 0.0
        self.ram = 0.0
        self.gpu = 0.0

        # ==========================================
        # PARTICLES
        # ==========================================

        self.particles = []

        for _ in range(350):

            self.particles.append({
                "angle": random.random() * math.pi * 2,
                "radius": random.randint(150, 700),
                "speed": random.uniform(
                    0.001,
                    0.006
                )
            })

        # ==========================================
        # MAIN ANIMATION TIMER
        # ==========================================

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.animate
        )

        self.timer.start(16)

        # ==========================================
        # SYSTEM MONITOR
        # ==========================================

        self.system_timer = QTimer(self)

        self.system_timer.timeout.connect(
            self.update_system_stats
        )

        self.system_timer.start(1000)

        self.update_system_stats()

        # ==========================================
        # START MJ
        # ==========================================

        QTimer.singleShot(
            1000,
            self.start_mj
        )

    # ==============================================
    # START MJ
    # ==============================================

    def start_mj(self):

        self.state = "INITIALIZING"

        self.message = (
            "Initializing MJ neural interface..."
        )

        self.update()

        self.bridge.start()

    # ==============================================
    # STATE UPDATE
    # ==============================================

    def update_state(self, state):

        self.state = state.upper()

        self.update()

    # ==============================================
    # MESSAGE UPDATE
    # ==============================================

    def update_message(self, message):

        self.message = str(message)

        self.update()

    # ==============================================
    # ANIMATION
    # ==============================================

    def animate(self):

        # General animation
        self.angle += 0.7

        self.pulse += 0.08

        self.wave += 0.15

        # Faster animation while processing
        if self.state == "PROCESSING":

            self.angle += 1.8

        # Speaking animation
        elif self.state == "SPEAKING":

            self.pulse += 0.18

        # Listening animation
        elif self.state == "LISTENING":

            self.pulse += 0.12

        # Particles
        for particle in self.particles:

            particle["angle"] += (
                particle["speed"]
            )

        self.update()

    # ==============================================
    # SYSTEM STATS
    # ==============================================

    def update_system_stats(self):

        try:

            self.cpu = psutil.cpu_percent(
                interval=None
            )

            self.ram = psutil.virtual_memory().percent

        except Exception:

            self.cpu = 0
            self.ram = 0

        self.update()

    # ==============================================
    # TEXT
    # ==============================================

    def draw_text(
        self,
        painter,
        x,
        y,
        text,
        size=12,
        alpha=220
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
                80,
                alpha
            )
        )

        painter.drawText(
            x,
            y,
            str(text)
        )

    # ==============================================
    # PARTICLES
    # ==============================================

    def draw_particles(
        self,
        painter,
        center
    ):

        painter.setPen(Qt.NoPen)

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

            # Brighter during active states
            if self.state in (
                "LISTENING",
                "PROCESSING",
                "SPEAKING"
            ):

                alpha = random.randint(
                    80,
                    190
                )

            else:

                alpha = random.randint(
                    30,
                    110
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
                1.3,
                1.3
            )

    # ==============================================
    # CORE
    # ==============================================

    def draw_core(
        self,
        painter,
        center
    ):

        painter.save()

        painter.translate(center)

        # ==========================================
        # STATE SPEED
        # ==========================================

        if self.state == "STANDBY":

            speed = 0.5
            core_alpha = 180

        elif self.state == "LISTENING":

            speed = 1.5
            core_alpha = 240

        elif self.state == "PROCESSING":

            speed = 3.0
            core_alpha = 255

        elif self.state == "SPEAKING":

            speed = 2.0
            core_alpha = 255

        else:

            speed = 0.8
            core_alpha = 180

        # ==========================================
        # ROTATING NEURAL RINGS
        # ==========================================

        rings = [
            (
                330,
                self.angle * speed,
                100
            ),
            (
                285,
                -self.angle * speed * 0.7,
                120
            ),
            (
                235,
                self.angle * speed * 1.3,
                80
            ),
            (
                190,
                -self.angle * speed * 1.5,
                140
            )
        ]

        for radius, rotation, arc in rings:

            painter.save()

            painter.rotate(rotation)

            painter.setPen(
                QPen(
                    QColor(
                        255,
                        165,
                        40,
                        160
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

        # ==========================================
        # RADIAL NEURAL LINES
        # ==========================================

        for i in range(16):

            painter.save()

            painter.rotate(
                i * 22.5
                + self.angle * speed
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
                175,
                0
            )

            painter.restore()

        painter.restore()

        # ==========================================
        # CORE PULSE
        # ==========================================

        pulse_size = (
            55
            + math.sin(
                self.pulse
            ) * 10
        )

        # Bigger when listening
        if self.state == "LISTENING":

            pulse_size += (
                math.sin(
                    self.wave
                ) * 20
            )

        # Bigger when speaking
        elif self.state == "SPEAKING":

            pulse_size += (
                math.sin(
                    self.wave * 1.5
                ) * 25
            )

        # ==========================================
        # GLOW
        # ==========================================

        for radius in range(
            int(pulse_size + 70),
            15,
            -8
        ):

            alpha = int(
                4
                + (
                    1
                    - radius /
                    (pulse_size + 70)
                ) * 40
            )

            painter.setBrush(
                QColor(
                    255,
                    145,
                    20,
                    alpha
                )
            )

            painter.setPen(Qt.NoPen)

            painter.drawEllipse(
                center,
                radius,
                radius
            )

        # ==========================================
        # MAIN CORE
        # ==========================================

        painter.setBrush(
            QColor(
                255,
                170,
                45,
                core_alpha
            )
        )

        painter.setPen(
            QPen(
                QColor(
                    255,
                    230,
                    150,
                    240
                ),
                3
            )
        )

        painter.drawEllipse(
            center,
            pulse_size,
            pulse_size
        )

        # ==========================================
        # INNER CORE
        # ==========================================

        painter.setBrush(
            QColor(
                255,
                245,
                200
            )
        )

        painter.setPen(Qt.NoPen)

        painter.drawEllipse(
            center,
            18,
            18
        )

    # ==============================================
    # LEFT PANEL
    # ==============================================

    def draw_left_panel(
        self,
        painter
    ):

        self.draw_text(
            painter,
            50,
            150,
            "MJ OS // MODULES",
            12
        )

        modules = [
            "AI BRAIN        ONLINE",
            "MEMORY          ONLINE",
            "VOICE ENGINE    ONLINE",
            "WHISPER         ONLINE",
            "WAKE SYSTEM     ONLINE"
        ]

        for i, module in enumerate(
            modules
        ):

            self.draw_text(
                painter,
                50,
                195 + i * 35,
                "✓ " + module,
                10
            )

    # ==============================================
    # RIGHT PANEL
    # ==============================================

    def draw_right_panel(
        self,
        painter,
        width
    ):

        x = width - 310

        self.draw_text(
            painter,
            x,
            150,
            "SYSTEM STATUS",
            12
        )

        stats = [
            f"CPU       {self.cpu:5.1f}%",
            f"RAM       {self.ram:5.1f}%",
            f"GPU       {self.gpu:5.1f}%",
            "SYSTEM    ONLINE"
        ]

        for i, stat in enumerate(
            stats
        ):

            self.draw_text(
                painter,
                x,
                195 + i * 35,
                stat,
                10
            )

    # ==============================================
    # CENTER STATUS
    # ==============================================

    def draw_center_status(
        self,
        painter,
        width,
        height
    ):

        state_text = self.state

        painter.setFont(
            QFont(
                "Consolas",
                16,
                QFont.Bold
            )
        )

        painter.setPen(
            QColor(
                255,
                200,
                100,
                230
            )
        )

        painter.drawText(
            0,
            height // 2 + 270,
            width,
            30,
            Qt.AlignCenter,
            state_text
        )

    # ==============================================
    # BOTTOM
    # ==============================================

    def draw_bottom(
        self,
        painter,
        width,
        height
    ):

        # Message

        painter.setFont(
            QFont(
                "Consolas",
                11
            )
        )

        painter.setPen(
            QColor(
                220,
                175,
                100,
                230
            )
        )

        painter.drawText(
            0,
            height - 100,
            width,
            35,
            Qt.AlignCenter,
            self.message
        )

        # Footer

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
                60,
                180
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

    # ==============================================
    # PAINT EVENT
    # ==============================================

    def paintEvent(
        self,
        event
    ):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        width = self.width()
        height = self.height()

        # ==========================================
        # BACKGROUND
        # ==========================================

        painter.fillRect(
            self.rect(),
            QColor(
                2,
                3,
                5
            )
        )

        # ==========================================
        # SCANLINES
        # ==========================================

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

        # ==========================================
        # CENTER
        # ==========================================

        center = QPointF(
            width / 2,
            height / 2 - 40
        )

        # ==========================================
        # DRAW
        # ==========================================

        self.draw_particles(
            painter,
            center
        )

        self.draw_core(
            painter,
            center
        )

        self.draw_left_panel(
            painter
        )

        self.draw_right_panel(
            painter,
            width
        )

        self.draw_center_status(
            painter,
            width,
            height
        )

        self.draw_bottom(
            painter,
            width,
            height
        )

        painter.end()

    # ==============================================
    # KEYBOARD
    # ==============================================

    def keyPressEvent(
        self,
        event
    ):

        # ESC closes MJ OS

        if event.key() == Qt.Key_Escape:

            self.bridge.stop()

            self.close()

        # SPACE manually cycles states
        # Useful for testing the animation

        elif event.key() == Qt.Key_Space:

            states = [
                "STANDBY",
                "LISTENING",
                "PROCESSING",
                "SPEAKING"
            ]

            try:

                index = states.index(
                    self.state
                )

            except ValueError:

                index = 0

            self.state = states[
                (index + 1) % len(states)
            ]

            self.message = (
                f"MJ simulation: {self.state}"
            )

            self.update()


# ==================================================
# MAIN
# ==================================================

def main():

    app = QApplication(
        sys.argv
    )

    window = JarvisHUD()

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":

    main()
