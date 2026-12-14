import time
from PySide6.QtCore import QObject, QEvent, Qt, Signal, QTimer
from PySide6.QtWidgets import QApplication


class BarcodeScanner(QObject):
    scanned = Signal(str)

    def __init__(self):
        super().__init__()
        self.buffer = ""
        self.last_key_time = None

    def eventFilter(self, obj, event):
        if event.type() != QEvent.Type.KeyPress:
            return False

        # Avoid processing propagated events twice
        if obj is not QApplication.focusWidget():
            return False

        now = time.monotonic()

        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            barcode = self.buffer
            fast_enter = (
                self.last_key_time is not None
                and now - self.last_key_time < 0.2
            )

            self.buffer = ""
            self.last_key_time = None

            if len(barcode) >= 10 and fast_enter:
                QTimer.singleShot(
                    0, lambda code=barcode: self.scanned.emit(code)
                )
                return True

        elif len(event.text()) == 1 and event.text() in "0123456789":
            if (
                self.last_key_time is None
                or now - self.last_key_time > 0.08
            ):
                self.buffer = ""

            self.buffer += event.text()
            self.last_key_time = now

        else:
            self.buffer = ""
            self.last_key_time = None

        return False