import sys
import os
import ctypes

# Hide console window for Windows
if os.name == 'nt':
    ctypes.windll.kernel32.SetConsoleTitleW('EasyMDReader')
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon

try:
    import pyi_splash
except ImportError:
    pyi_splash = None

from ui.main_window import MainWindow

if __name__ == '__main__':
    if pyi_splash and pyi_splash.is_alive():
        pyi_splash.update_text("Loading EasyMDReader...")

    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), 'assets', 'app.ico')))

    window = MainWindow()
    window.setWindowIcon(app.windowIcon())
    window.show()

    if pyi_splash and pyi_splash.is_alive():
        pyi_splash.close()

    # Open file passed via command-line argument (e.g. double-click .md in Explorer)
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        if os.path.isfile(file_path):
            window.open_file(file_path)

    sys.exit(app.exec_())
