import sys
import math
import random
import time
import psutil

from PySide6.QtCore import (
    Qt,
    QTimer,
    QRectF,
    QPointF,
    Property,
    QEasingCurve,
    QPropertyAnimation,
)
from PySide6.QtGui import (
    QColor,
    QPainter,
    QPen,
    QBrush,
    QFont,
)
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)


class Particle:
    def __init__(self, width, height):
        self.x = random.uniform(0, width)
        self.y = random.uniform(0, height)
        self.speed = random.uniform(0.2, 0.8)
        self.size = random.uniform(1, 3)
        self.angle = random.uniform(0, math.pi * 2)


class JarvisCore(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setMinimumSize(500, 500)

        self.rotation = 0
        self.rotation2 = 0
        self.pulse = 0
        self.state = "STANDBY"

        self.particles = [
            Particle(1000, 800)
            for _ in range(90)
        ]

        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.animate)
        self.animation_timer.start(16)

    def set_state(self, state):
        self.state = state.upper()
        self.update()

    def animate(self):
        self.rotation += 0.7
        self.rotation2 -= 0.35

        self.pulse += 0.08

        if self.pulse > math.pi * 2:
            self.pulse = 0

        for particle in self.particles:
            particle.y -= particle.speed

            if particle.y < 0:
                particle.y = self.height()

        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)

        width = self.width()
        height = self.height()

        center = QPointF(width / 2, height / 2)

        # ------------------------------------------------
        # Background
        # ------------------------------------------------

        painter.fillRect(
            self.rect(),
            QColor(3, 8, 15)
        )

        # ------------------------------------------------
        # Particles
        # ------------------------------------------------

        painter.setPen(Qt.NoPen)

        for particle in self.particles:

            brightness = int(
                60 + 50 * math.sin(
                    self.pulse + particle.x
                )
            )

            painter.setBrush(
                QColor(
                    0,
                    brightness,
                    150
                )
            )

            painter.drawEllipse(
                QPointF(
                    particle.x,
                    particle.y
                ),
                particle.size,
                particle.size
            )

        # ------------------------------------------------
        # Core size
        # ------------------------------------------------

        base_radius = min(width, height) * 0.16

        pulse_amount = (
            math.sin(self.pulse) * 8
        )

        radius = base_radius + pulse_amount

        # ------------------------------------------------
        # Outer glow circles
        # ------------------------------------------------

        for i in range(5):

            glow_radius = radius + (i * 18)

            alpha = max(
                15,
                70 - i * 12
            )

            painter.setPen(
                QPen(
                    QColor(
                        0,
                        180,
                        255,
                        alpha
                    ),
                    2
                )
            )

            painter.setBrush(Qt.NoBrush)

            painter.drawEllipse(
                center,
                glow_radius,
                glow_radius
            )

        # ------------------------------------------------
        # Rotating ring 1
        # ------------------------------------------------

        painter.save()

        painter.translate(center)
        painter.rotate(self.rotation)

        painter.setPen(
            QPen(
                QColor(0, 210, 255, 180),
                3
            )
        )

        ring_rect = QRectF(
            -radius - 35,
            -radius - 35,
            (radius + 35) * 2,
            (radius + 35) * 2
        )

        painter.drawArc(
            ring_rect,
            20 * 16,
            100 * 16
        )

        painter.drawArc(
            ring_rect,
            200 * 16,
            80 * 16
        )

        painter.restore()

        # ------------------------------------------------
        # Rotating ring 2
        # ------------------------------------------------

        painter.save()

        painter.translate(center)
        painter.rotate(self.rotation2)

        painter.setPen(
            QPen(
                QColor(0, 120, 255, 150),
                2
            )
        )

        ring_rect2 = QRectF(
            -radius - 65,
            -radius - 65,
            (radius + 65) * 2,
            (radius + 65) * 2
        )

        painter.drawArc(
            ring_rect2,
            0,
            70 * 16
        )

        painter.drawArc(
            ring_rect2,
            150 * 16,
            90 * 16
        )

        painter.restore()

        # ------------------------------------------------
        # Core
        # ------------------------------------------------

        painter.setPen(
            QPen(
                QColor(0, 220, 255, 220),
                3
            )
        )

        painter.setBrush(
            QColor(
                0,
                40,
                70,
                220
            )
        )

        painter.drawEllipse(
            center,
            radius,
            radius
        )

        # ------------------------------------------------
        # Inner core
        # ------------------------------------------------

        inner_radius = radius * 0.65

        painter.setBrush(
            QColor(
                0,
                120,
                190,
                100
            )
        )

        painter.setPen(
            QPen(
                QColor(
                    100,
                    230,
                    255,
                    230
                ),
                2
            )
        )

        painter.drawEllipse(
            center,
            inner_radius,
            inner_radius
        )

        # ------------------------------------------------
        # Core center
        # ------------------------------------------------

        painter.setBrush(
            QColor(
                100,
                240,
                255,
                220
            )
        )

        painter.setPen(Qt.NoPen)

        painter.drawEllipse(
            center,
            radius * 0.18,
            radius * 0.18
        )

        # ------------------------------------------------
        # State
        # ------------------------------------------------

        painter.setPen(
            QColor(
                120,
                230,
                255
            )
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                16,
                QFont.Bold
            )
        )

        state_rect = QRectF(
            center.x() - 150,
            center.y() + radius + 80,
            300,
            40
        )

        painter.drawText(
            state_rect,
            Qt.AlignCenter,
            self.state
        )


class JarvisUI(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "JARVIS OS"
        )

        self.setWindowFlag(
            Qt.FramelessWindowHint
        )

        self.setWindowState(
            Qt.WindowFullScreen
        )

        self.setStyleSheet(
            """
            QWidget {
                background-color: #03080f;
                color: #7de8ff;
            }

            QLabel {
                color: #7de8ff;
            }
            """
        )

        # ------------------------------------------------
        # Main layout
        # ------------------------------------------------

        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(
            40,
            30,
            40,
            30
        )

        # ------------------------------------------------
        # Header
        # ------------------------------------------------

        header = QHBoxLayout()

        self.title = QLabel(
            "J A R V I S"
        )

        self.title.setFont(
            QFont(
                "Segoe UI",
                28,
                QFont.Bold
            )
        )

        self.title.setStyleSheet(
            """
            color: #6ee7ff;
            letter-spacing: 8px;
            """
        )

        header.addWidget(
            self.title
        )

        header.addStretch()

        self.clock = QLabel()

        self.clock.setFont(
            QFont(
                "Consolas",
                16
            )
        )

        header.addWidget(
            self.clock
        )

        main_layout.addLayout(
            header
        )

        # ------------------------------------------------
        # Core
        # ------------------------------------------------

        self.core = JarvisCore()

        main_layout.addWidget(
            self.core,
            stretch=1
        )

        # ------------------------------------------------
        # Bottom information
        # ------------------------------------------------

        bottom = QHBoxLayout()

        self.status = QLabel(
            "SYSTEM ONLINE"
        )

        self.status.setFont(
            QFont(
                "Consolas",
                12
            )
        )

        bottom.addWidget(
            self.status
        )

        bottom.addStretch()

        self.system_info = QLabel()

        self.system_info.setFont(
            QFont(
                "Consolas",
                12
            )
        )

        bottom.addWidget(
            self.system_info
        )

        main_layout.addLayout(
            bottom
        )

        self.setLayout(
            main_layout
        )

        # ------------------------------------------------
        # Timers
        # ------------------------------------------------

        self.info_timer = QTimer(self)

        self.info_timer.timeout.connect(
            self.update_info
        )

        self.info_timer.start(1000)

        self.update_info()

    # ----------------------------------------------------
    # System information
    # ----------------------------------------------------

    def update_info(self):

        current_time = time.strftime(
            "%H:%M:%S"
        )

        cpu = psutil.cpu_percent()

        ram = psutil.virtual_memory().percent

        self.clock.setText(
            current_time
        )

        self.system_info.setText(
            f"CPU {cpu:.0f}%   |   RAM {ram:.0f}%"
        )

    # ----------------------------------------------------
    # State control
    # ----------------------------------------------------

    def standby(self):

        self.core.set_state(
            "STANDBY"
        )

        self.status.setText(
            "SYSTEM ONLINE"
        )

    def listening(self):

        self.core.set_state(
            "LISTENING"
        )

        self.status.setText(
            "MICROPHONE ACTIVE"
        )

    def thinking(self):

        self.core.set_state(
            "THINKING"
        )

        self.status.setText(
            "PROCESSING"
        )

    def speaking(self):

        self.core.set_state(
            "SPEAKING"
        )

        self.status.setText(
            "VOICE OUTPUT"
        )

    def camera(self):

        self.core.set_state(
            "VISION ACTIVE"
        )

        self.status.setText(
            "CAMERA / VISION"
        )

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_1:
            self.standby()

        elif event.key() == Qt.Key_2:
            self.listening()

        elif event.key() == Qt.Key_3:
            self.thinking()

        elif event.key() == Qt.Key_4:
            self.speaking()

        elif event.key() == Qt.Key_5:
            self.camera()

        elif event.key() == Qt.Key_Escape:
            self.close()

def main():

    app = QApplication(
        sys.argv
    )

    window = JarvisUI()

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()