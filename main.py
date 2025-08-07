import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
from message_widget import MessageWidget
from button_widget import ButtonWidget
from status_manager import StatusManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nuitka CI/CD Demo")
        self.setGeometry(100, 100, 400, 200)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        self.status_manager = StatusManager()

        self.message_widget = MessageWidget(self.status_manager)
        self.button_widget = ButtonWidget(self.status_manager)

        self.layout.addWidget(self.message_widget)
        self.layout.addWidget(self.button_widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())