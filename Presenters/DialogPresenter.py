from PySide6.QtGui import QValidator, QColor
from PySide6.QtWidgets import QDialog, QMessageBox
from Repositories.ItemRepository import ItemRepository

from Views.DialogView import DialogView
from Services.validation import Validator

class DialogPresenter:
    def __init__(self, view: DialogView, repository):
        self.view = view
        self.view.ui.pushButton.clicked.connect(self.on_submit)
        self.repository = repository


        self.view.ui.barcodeLineEdit.textChanged.connect(
            self.on_first_field_changed
        )

    def on_first_field_changed(self):
        field = self.view.ui.barcodeLineEdit

        validator = Validator()
        # validator.validate(field.text(), field.cursorPosition())
        validation_state = validator.validate(field.text(),field.cursorPosition())


        if validation_state[0] == QValidator.State.Intermediate:
            field.setStyleSheet(
                field.styleSheet() + "\nQLineEdit { border: 1px solid #ff4268; }"
            )
        else:
            field.setStyleSheet(
                field.styleSheet() + "\nQLineEdit {  border: 1px solid #555555; }"
            )

        # for row in range(1, form.rowCount()):
            # form.setRowVisible(row, is_valid)


    def on_submit(self):
        value = self.view.ui.barcodeLineEdit.text()
        value2 = self.view.ui.item_title.text()



        if not value or not value2:
            self.view.show_error( "Please fill all the required fields." )
            return

        number = int(value)
        self.repository.insert_item(value)


