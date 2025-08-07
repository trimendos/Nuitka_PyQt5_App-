from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class MessageWidget(QWidget):
    def __init__(self, status_manager):
        super().__init__()
        self.status_manager = status_manager
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Waiting for a button press...")
        self.layout.addWidget(self.label)
        self.status_manager.message_updated.connect(self.update_message)

    def update_message(self, message):
        self.label.setText(message)