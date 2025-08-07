from PyQt5.QtCore import QObject, pyqtSignal

class StatusManager(QObject):
    message_updated = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self._message = ""

    @property
    def message(self):
        return self._message

    @message.setter
    def message(self, value):
        self._message = value
        self.message_updated.emit(self._message)