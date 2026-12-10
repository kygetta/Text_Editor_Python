import sys
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QToolBar, QAction, QFileDialog, QPlainTextEdit
from PyQt5.QtGui import QFont

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__() # Allows us to pass arguments to the parent of MainWindow as needed 
        self.setWindowTitle("Text Editor")
        self.setGeometry(700, 300, 500, 500) # Later on we can implement fitting the window to populate in the center of the screen
       # self.setWindowIcon(QIcon("cat_icon.jpg"))

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        self.text_edit = QPlainTextEdit(self)
        layout.addWidget(self.text_edit)
        self.text_edit.insertPlainText("Type freely...")
        self.text_edit.move(10,10)
        self.text_edit.resize(500, 200)
       
        #label = QLabel("Welcome", self)
        #label.setFont(QFont("Arial", 12))
        #label.setGeometry(0,0,500,100)
        #label.setStyleSheet("color: blue;")

        #layout = QVBoxLayout()

        # File Toolbar
        #file_toolbar = QToolBar("File")
        #self.addToolbar(file_toolbar)

        # File Menu
        file_menu = self.menuBar().addMenu("&File")
        # Open file action
        open_file_action = QAction("Open file", self)
        # Set status tip
        open_file_action.setStatusTip("Open file")
        # Actions to open file
        open_file_action.triggered.connect(self.file_open)
        # Adding action to file menu
        file_menu.addAction(open_file_action)

    def file_open(self):
        # Get path
        path, _ = QFileDialog.getOpenFileName(self, "Open file", "", "Text documents (*.txt);All files (*.*)")
        if path:
            try:
                with open(path, 'rU') as f:
                    text = f.read()

            except Exception as e:
                pass # Update for error handling

            else:
                # update path value, text, title
                self.path = path
                self.editor.setPlainText(text)
                self.update_title()

    def display(self):
        dlg = QPrintDialog()
        if dlg.exec_():
            self.editor.print_(dlg.printer())

    def file_save(self):
        pass

    def file_saveas(self):
        pass
        
    def run():
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show() # Note, windows hidden by default
        sys.exit(app.exec_()) # Start the event loop.

