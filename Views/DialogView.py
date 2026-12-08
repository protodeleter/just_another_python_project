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


        self.__barcode = self.ui.barcodeLineEdit
        self.__item_title = self.ui.item_title
        self.__quantity = self.ui.quantity
        self.__layout = self.ui.formLayout

        regex = QRegularExpression(r"^\d{10}$")
        validator = QRegularExpressionValidator(regex, self.__barcode)
        self.__barcode.setValidator(validator)
        self.__barcode.setMaxLength(10)

        for row in range(1, self.__layout.rowCount()):
            self.__layout.setRowVisible(row, False)


        self.setTabOrder(self.__barcode, self.ui.item_title)
        # self.setTabOrder(self.ui.nameInput, self.ui.quantityInput)
        # self.setTabOrder(self.__item_title, self.__pushButton)

        self.__barcode.setFocus()
        self.__item_title.installEventFilter(self)



    def on_first_field_changed(self):
        field = self.__barcode

        validator = Validator()
        # validator.validate(field.text(), field.cursorPosition())
        validation_state = validator.validate_barcode_field(field.text())

        if validation_state == QValidator.State.Intermediate:
            field.setStyleSheet(
                field.styleSheet() + "\nQLineEdit { border: 1px solid #ff4268; }"
            )
            self.__layout.setRowVisible(1, False)
            self.__layout.setRowVisible(2, False)
            self.ui.buttonBox.button(QDialogButtonBox.Ok).hide()
        else:
            field.setStyleSheet(
                field.styleSheet() + "\nQLineEdit {  border: 1px solid #555555; }"
            )
            self.__layout.setRowVisible(1, True)
            self.__item_title.setFocus()
            self.ui.buttonBox.button(QDialogButtonBox.Ok).show()

    def eventFilter(self, obj, event):
        if obj is self.__item_title:
            if event.type() == QEvent.Type.FocusIn:
                print("Field received focus")

            elif event.type() == QEvent.Type.FocusOut:
                print("Field lost focus")

        return super().eventFilter(obj, event)

    def on_second_field_changed(self):

        field = self.__item_title
        validator = Validator()
        validation_state = validator.validate_title(field.text())
        if validation_state == QValidator.State.Intermediate:
            field.setStyleSheet(
                field.styleSheet() + "\nQLineEdit { border: 1px solid #ff4268; }"
            )
            self.__layout.setRowVisible(2, False)
            self.ui.buttonBox.button(QDialogButtonBox.Ok).hide()
        else:
            field.setStyleSheet(
                field.styleSheet() + "\nQLineEdit {  border: 1px solid #555555; }"
            )
            self.__layout.setRowVisible(2, True)
            self.__quantity.setFocus()
            self.ui.buttonBox.button(QDialogButtonBox.Ok).show()

    def show_error(self, message):
        QMessageBox.warning(self, "Validation Error", message)