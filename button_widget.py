from PyQt5.QtWidgets import QWidget, QPushButton, QVBoxLayout

class ButtonWidget(QWidget):
    def __init__(self, status_manager):
        super().__init__()
        self.status_manager = status_manager
        self.layout = QVBoxLayout(self)
        self.button = QPushButton("Say Hello")
        self.layout.addWidget(self.button)
        self.button.clicked.connect(self.say_hello)

    def say_hello(self):
        self.status_manager.message = "Hello, World! 👋"