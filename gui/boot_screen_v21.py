import sys
import math
import random

from PySide6.QtCore import Qt, QTimer, QPointF
from PySide6.QtGui import QColor, QPainter, QPen, QFont
from PySide6.QtWidgets import QApplication, QWidget


class BootScreen(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("JARVIS OS")
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setCursor(Qt.BlankCursor)
        self.showFullScreen()

        # -----------------------------
        # Animation
        # -----------------------------

        self.angle = 0.0
        self.angle2 = 0.0
        self.angle3 = 0.0
        self.pulse = 0.0

        self.progress = 0.0

        self.online = False
        self.online_flash = 0

        # -----------------------------
        # Initialization modules
        # -----------------------------

        self.steps = [
            ("SYSTEM CORE", "BOOTING"),
            ("NEURAL ENGINE", "LOADING"),
            ("VOICE INTERFACE", "INITIALIZING"),
            ("MEMORY SYSTEM", "CONNECTING"),
            ("COMPUTER VISION", "INITIALIZING"),
            ("SYSTEM CONTROL", "CONNECTING"),
            ("JARVIS CORE", "CALIBRATING"),
            ("NEURAL LINK", "ESTABLISHING"),
        ]

        # -----------------------------
        # Particles
        # -----------------------------

        self.particles = []

        for _ in range(900):

            self.particles.append({
                "angle": random.uniform(0, math.pi * 2),
                "radius": random.uniform(80, 480),
                "speed": random.uniform(0.001, 0.008),
                "size": random.uniform(0.5, 2.2),
                "offset": random.uniform(0, math.pi * 2),
                "depth": random.uniform(0.35, 1.0)
            })

        # -----------------------------
        # Main animation timer
        # -----------------------------

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(16)

        # -----------------------------
        # Initialization timer
        # -----------------------------

        self.progress_timer = QTimer(self)
        self.progress_timer.timeout.connect(self.update_progress)
        self.progress_timer.start(35)

    # =====================================================
    # ANIMATION
    # =====================================================

    def animate(self):

        self.angle += 0.8
        self.angle2 -= 0.45
        self.angle3 += 0.25

        self.pulse += 0.08

        for particle in self.particles:

            particle["angle"] += particle["speed"]

        if self.online:
            self.online_flash += 1

        self.update()

    # =====================================================
    # INITIALIZATION
    # =====================================================

    def update_progress(self):

        if self.progress < 100:

            # Slightly variable speed
            self.progress += random.uniform(0.25, 0.55)

            if self.progress > 100:
                self.progress = 100

        else:

            self.progress_timer.stop()

            self.online = True

            QTimer.singleShot(
                3000,
                self.finish_boot
            )

        self.update()

    # =====================================================
    # FINISH
    # =====================================================

    def finish_boot(self):

        self.close()

    # =====================================================
    # PARTICLES
    # =====================================================

    def draw_particles(self, painter, center):

        painter.setPen(Qt.NoPen)

        for p in self.particles:

            angle = p["angle"]

            radius = (
                p["radius"]
                + math.sin(
                    self.pulse + p["offset"]
                ) * 15
            )

            x = (
                center.x()
                + math.cos(angle)
                * radius
            )

            y = (
                center.y()
                + math.sin(angle)
                * radius
                * 0.62
            )

            brightness = int(
                100
                + 120
                * (
                    0.5
                    + 0.5
                    * math.sin(
                        self.pulse
                        + p["offset"]
                    )
                )
            )

            alpha = int(
                70
                + 150 * p["depth"]
            )

            painter.setBrush(
                QColor(
                    255,
                    min(brightness, 230),
                    40,
                    alpha
                )
            )

            size = p["size"] * p["depth"]

            painter.drawEllipse(
                QPointF(x, y),
                size,
                size
            )

    # =====================================================
    # CORE
    # =====================================================

    def draw_core(self, painter, center):

        painter.save()

        painter.translate(center)

        # -----------------------------------------
        # Outer rotating rings
        # -----------------------------------------

        rings = [
            (330, 70, self.angle),
            (285, 45, self.angle2),
            (240, 80, self.angle3),
            (195, 55, self.angle),
            (150, 100, self.angle2),
        ]

        for radius, arc, rotation in rings:

            painter.save()

            painter.rotate(rotation)

            painter.setPen(
                QPen(
                    QColor(
                        255,
                        165,
                        35,
                        100
                    ),
                    2
                )
            )

            painter.drawArc(
                -radius,
                -radius,
                radius * 2,
                radius * 2,
                10 * 16,
                arc * 16
            )

            painter.setPen(
                QPen(
                    QColor(
                        255,
                        205,
                        90,
                        160
                    ),
                    1
                )
            )

            painter.drawArc(
                -radius,
                -radius,
                radius * 2,
                radius * 2,
                190 * 16,
                (arc * 0.65) * 16
            )

            painter.restore()

        # -----------------------------------------
        # Technical radial lines
        # -----------------------------------------

        painter.rotate(self.angle2)

        for i in range(32):

            a = i * (360 / 32)

            length = (
                90
                + 30
                * math.sin(
                    self.pulse + i
                )
            )

            painter.save()
            painter.rotate(a)

            painter.setPen(
                QPen(
                    QColor(
                        255,
                        175,
                        50,
                        80
                    ),
                    1
                )
            )

            painter.drawLine(
                0,
                -105,
                0,
                -length
            )

            painter.restore()

        painter.restore()

        # -----------------------------------------
        # Core glow
        # -----------------------------------------

        for radius in range(150, 20, -10):

            intensity = int(
                8
                + 55
                * (
                    1
                    - radius / 150
                )
            )

            painter.setBrush(
                QColor(
                    255,
                    145,
                    20,
                    intensity
                )
            )

            painter.setPen(Qt.NoPen)

            painter.drawEllipse(
                center,
                radius,
                radius
            )

        # -----------------------------------------
        # Energy core
        # -----------------------------------------

        core_radius = (
            52
            + math.sin(self.pulse) * 8
        )

        painter.setBrush(
            QColor(
                255,
                170,
                35,
                230
            )
        )

        painter.setPen(
            QPen(
                QColor(
                    255,
                    225,
                    135,
                    240
                ),
                3
            )
        )

        painter.drawEllipse(
            center,
            core_radius,
            core_radius
        )

        # -----------------------------------------
        # Inner reactor
        # -----------------------------------------

        painter.setBrush(
            QColor(
                255,
                245,
                190,
                255
            )
        )

        painter.setPen(Qt.NoPen)

        painter.drawEllipse(
            center,
            19,
            19
        )

    # =====================================================
    # HUD
    # =====================================================

    def draw_hud(self, painter, width, height):

        # -----------------------------------------
        # Top title
        # -----------------------------------------

        painter.setFont(
            QFont(
                "Consolas",
                28,
                QFont.Bold
            )
        )

        painter.setPen(
            QColor(
                255,
                200,
                90
            )
        )

        painter.drawText(
            0,
            45,
            width,
            45,
            Qt.AlignCenter,
            "J A R V I S"
        )

        painter.setFont(
            QFont(
                "Consolas",
                10
            )
        )

        painter.setPen(
            QColor(
                180,
                130,
                70
            )
        )

        painter.drawText(
            0,
            88,
            width,
            25,
            Qt.AlignCenter,
            "ARTIFICIAL INTELLIGENCE OPERATING SYSTEM"
        )

        # -----------------------------------------
        # Left technical panel
        # -----------------------------------------

        panel_x = 45
        panel_y = int(height * 0.30)

        painter.setPen(
            QPen(
                QColor(
                    255,
                    165,
                    40,
                    130
                ),
                1
            )
        )

        painter.drawLine(
            panel_x,
            panel_y,
            panel_x + 210,
            panel_y
        )

        painter.setFont(
            QFont(
                "Consolas",
                10
            )
        )

        painter.setPen(
            QColor(
                220,
                170,
                90
            )
        )

        painter.drawText(
            panel_x,
            panel_y + 25,
            "NEURAL SYSTEM"
        )

        painter.drawText(
            panel_x,
            panel_y + 48,
            "CORE STATUS"
        )

        painter.drawText(
            panel_x + 100,
            panel_y + 48,
            "ACTIVE"
        )

        painter.drawText(
            panel_x,
            panel_y + 70,
            "PROCESSING"
        )

        painter.drawText(
            panel_x + 100,
            panel_y + 70,
            "ONLINE"
        )

        painter.drawText(
            panel_x,
            panel_y + 92,
            "SECURITY"
        )

        painter.drawText(
            panel_x + 100,
            panel_y + 92,
            "READY"
        )

        # -----------------------------------------
        # Right technical panel
        # -----------------------------------------

        right_x = width - 255

        painter.drawLine(
            right_x,
            panel_y,
            right_x + 210,
            panel_y
        )

        painter.drawText(
            right_x,
            panel_y + 25,
            "SYSTEM MONITOR"
        )

        painter.drawText(
            right_x,
            panel_y + 48,
            "AI ENGINE"
        )

        painter.drawText(
            right_x + 110,
            panel_y + 48,
            "READY"
        )

        painter.drawText(
            right_x,
            panel_y + 70,
            "VOICE"
        )

        painter.drawText(
            right_x + 110,
            panel_y + 70,
            "READY"
        )

        painter.drawText(
            right_x,
            panel_y + 92,
            "VISION"
        )

        painter.drawText(
            right_x + 110,
            panel_y + 92,
            "READY"
        )

    # =====================================================
    # PROGRESS
    # =====================================================

    def draw_progress(self, painter, width, height):

        y = int(height * 0.83)

        bar_width = 650
        bar_height = 7

        x = (
            width - bar_width
        ) // 2

        # Outer frame

        painter.setPen(
            QPen(
                QColor(
                    130,
                    85,
                    30,
                    180
                ),
                1
            )
        )

        painter.setBrush(
            QColor(
                15,
                10,
                5
            )
        )

        painter.drawRect(
            x,
            y,
            bar_width,
            bar_height
        )

        # Progress

        painter.setBrush(
            QColor(
                255,
                175,
                45
            )
        )

        painter.setPen(Qt.NoPen)

        painter.drawRect(
            x,
            y,
            int(
                bar_width
                * self.progress
                / 100
            ),
            bar_height
        )

        # Percentage

        painter.setFont(
            QFont(
                "Consolas",
                13,
                QFont.Bold
            )
        )

        painter.setPen(
            QColor(
                255,
                220,
                140
            )
        )

        painter.drawText(
            0,
            y + 35,
            width,
            30,
            Qt.AlignCenter,
            f"{int(self.progress):03d}%"
        )

        # Current module

        step_index = min(
            int(
                self.progress
                / 100
                * len(self.steps)
            ),
            len(self.steps) - 1
        )

        module, state = self.steps[step_index]

        painter.setFont(
            QFont(
                "Consolas",
                11
            )
        )

        painter.setPen(
            QColor(
                220,
                170,
                80
            )
        )

        painter.drawText(
            0,
            y - 20,
            width,
            25,
            Qt.AlignCenter,
            f"{module} // {state}"
        )

    # =====================================================
    # ONLINE MESSAGE
    # =====================================================

    def draw_online(self, painter, width, height):

        if not self.online:
            return

        alpha = int(
            150
            + 100
            * abs(
                math.sin(
                    self.online_flash
                    * 0.08
                )
            )
        )

        painter.setFont(
            QFont(
                "Consolas",
                22,
                QFont.Bold
            )
        )

        painter.setPen(
            QColor(
                255,
                215,
                120,
                alpha
            )
        )

        painter.drawText(
            0,
            int(height * 0.76),
            width,
            40,
            Qt.AlignCenter,
            "J A R V I S   S Y S T E M   O N L I N E"
        )

    # =====================================================
    # PAINT
    # =====================================================

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        width = self.width()
        height = self.height()

        center = QPointF(
            width / 2,
            height / 2 - 35
        )

        # -----------------------------------------
        # Background
        # -----------------------------------------

        painter.fillRect(
            self.rect(),
            QColor(
                2,
                3,
                5
            )
        )

        # -----------------------------------------
        # Subtle horizontal scan lines
        # -----------------------------------------

        painter.setPen(
            QPen(
                QColor(
                    255,
                    170,
                    40,
                    10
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

        # -----------------------------------------
        # Main elements
        # -----------------------------------------

        self.draw_particles(
            painter,
            center
        )

        self.draw_core(
            painter,
            center
        )

        self.draw_hud(
            painter,
            width,
            height
        )

        if not self.online:

            self.draw_progress(
                painter,
                width,
                height
            )

        else:

            self.draw_online(
                painter,
                width,
                height
            )

        # -----------------------------------------
        # Footer
        # -----------------------------------------

        painter.setFont(
            QFont(
                "Consolas",
                9
            )
        )

        painter.setPen(
            QColor(
                120,
                90,
                50
            )
        )

        painter.drawText(
            0,
            height - 25,
            width,
            20,
            Qt.AlignCenter,
            "JARVIS OS // NEURAL CORE INITIALIZATION"
        )

        painter.end()

    # =====================================================
    # ESC
    # =====================================================

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Escape:
            self.close()


def main():

    app = QApplication(sys.argv)

    boot = BootScreen()

    boot.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()