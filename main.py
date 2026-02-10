import sys

from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication

from ui.init_ui import MainWindow
from ui.controller_ui import ControllerUI
from ui.styles import apply



def main():
    app = QApplication(sys.argv)
    apply(app, "dark")
    window = MainWindow()
    ControllerUI(window)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()