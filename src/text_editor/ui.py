import sys
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Text Editor")
        self.resize(800, 600)

def run():
        app = QApplication.instance() or QApplication(sys.argv)
        window = QMainWindow()
        window.show() # Note, windows hidden by default
        app.exec() # Start the event loop.


