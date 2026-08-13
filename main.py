import sys

from PySide6.QtWidgets import QApplication

from gui.jarvis_hud import JarvisHUD


def main():
    app = QApplication(sys.argv)
    window = JarvisHUD()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()