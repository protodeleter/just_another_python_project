from PySide6.QtCore import QRegularExpression, QEvent
from PySide6.QtGui import QValidator, QIntValidator, QRegularExpressionValidator
from PySide6.QtWidgets import QDialog, QMessageBox, QDialogButtonBox
from Services.validation import Validator

from dialog import Ui_Dialog

class DialogView(QDialog):
    __barcode = None
    __item_title = None
    __quantity = None
    __layout = None


    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.buttonBox.button(QDialogButtonBox.Ok).hide()
        self.ui.buttonBox.button(QDialogButtonBox.Apply).hide()


        self.__barcode = self.ui.barcodeLineEdit
        self.__item_title = self.ui.item_title
        self.__quantity = self.ui.quantity
        self.__layout = self.ui.formLayout


        regex = QRegularExpression(r"\d{5,12}")
        self.__barcode.setValidator(
            QRegularExpressionValidator(regex, self)
        )
        validation_state, _, _ = self.__barcode.validator().validate(
            self.__barcode.text(),
            self.__barcode.cursorPosition()
        )
        self.__barcode.setMaxLength(12)

        for row in range(1, self.__layout.rowCount()):
            self.__layout.setRowVisible(row, False)

        self.setTabOrder(self.__barcode, self.ui.item_title)

        self.__barcode.setFocus()
        self.__item_title.installEventFilter(self)

    def set_field_valid(self, field, is_valid):
        field.setProperty("invalid", not is_valid)
        field.style().unpolish(field)
        field.style().polish(field)
        field.update()

    def show_field(self, row, visible):
        self.__layout.setRowVisible(row, visible)

    def show_submit_button(self, visible):
        self.ui.buttonBox.button(
            QDialogButtonBox.Ok
        ).setVisible(visible)

    def show_apply_button(self, visible):
        self.ui.buttonBox.button(
            QDialogButtonBox.Apply
        ).setVisible(visible)

    def eventFilter(self, obj, event):
        if obj is self.__item_title:
            if event.type() == QEvent.Type.FocusIn:
                print("Field received focus")
            elif event.type() == QEvent.Type.FocusOut:
                print("Field lost focus")
        return super().eventFilter(obj, event)

    def populate_fields(self, item_title, quantity):

        self.__item_title.setText(item_title)
        self.__quantity.setValue(quantity)




    def show_error(self, message):
        QMessageBox.warning(self, "Validation Error", message)