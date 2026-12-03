from PySide6.QtWidgets import QDialog, QMessageBox

from dialog import Ui_Dialog

class DialogView(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        for row in range(1, self.ui.formLayout.rowCount()):
            self.ui.formLayout.setRowVisible(row, False)



    def show_error(self, message):
        QMessageBox.warning(self, "Validation Error", message)
