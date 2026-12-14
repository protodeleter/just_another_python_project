from os.path import exists

from PySide6.QtCore import QTimer
from PySide6.QtGui import QValidator
from PySide6.QtWidgets import QDialogButtonBox

from Services.validation import Validator
from Views.DialogView import DialogView
class DialogPresenter:

    __ui = None
    __view = None
    __item_title = None
    __repository = None
    __barcode = None
    __quantity = None
    __main_presenter = None
    __existing = False
    __item_id = None


    def __init__(self, view: DialogView, repository, mainpresenter):
        self.view = view
        self.view.ui.buttonBox.accepted.connect( self.on_submit )
        apply_button = self.view.ui.buttonBox.button(
            QDialogButtonBox.StandardButton.Apply
        )

        apply_button.clicked.connect(self.on_update)
        self.repository = repository
        self.__main_presenter = mainpresenter
        self.__ui = self.view.ui
        self.__quantity = self.__ui.quantity
        self.__item_title = self.__ui.item_title
        self.__barcode = self.__ui.barcodeLineEdit
        # self.__ui.barcodeLineEdit.textChanged.connect(
        #     self.view.on_first_field_changed
        # )

        # self.__barcode.textChanged.connect(
        #     self.on_first_field_changed
        # )

        self.__item_title.textChanged.connect(
            self.on_second_field_changed
        )

        self.typing_timer = QTimer(self.view)
        self.typing_timer.setSingleShot(True)
        self.typing_timer.setInterval(300)  # milliseconds

        self.__barcode.textChanged.connect(self.typing_timer.start)
        self.typing_timer.timeout.connect(self.on_first_field_changed)


    def item_exists(self, barcode):
        existing = self.repository.get_item_by_barcode(barcode)
        self.__existing = len(existing) > 0

        if self.__existing:
            self.__item_id = existing[0][0]
        return self.__existing , existing

    def on_first_field_changed(self):
        field = self.__barcode
        validator = Validator()
        value = field.text()

        state = validator.validate_barcode_field(field.text())
        is_valid = state == QValidator.State.Acceptable

        self.__existing, exists = self.item_exists(value)


        self.view.show_apply_button(False)

        if self.__existing and is_valid:
            self.view.populate_fields(exists[0][1], exists[0][2])
            self.view.show_apply_button(True)

        if not self.__existing:
            self.view.populate_fields("", 1)


        self.view.set_field_valid(field, is_valid)
        self.view.show_field(1, is_valid)

        if not is_valid:
            self.view.show_field(2, False)
            self.view.show_submit_button(False)


    def on_second_field_changed(self):

        field = self.__item_title
        validator = Validator()
        state = validator.validate_title(field.text())
        is_valid = state == QValidator.State.Acceptable

        self.view.set_field_valid(field, is_valid)
        self.view.show_field(2, is_valid)

        if self.__existing:
            self.view.show_apply_button(True)
        else:
            self.view.show_submit_button(True)

        if not is_valid:
            self.view.show_field(2, False)
            self.view.show_submit_button(False)

    def on_update(self):
        if not self.__barcode.hasAcceptableInput():
            self.view.show_error("Invalid barcode")
            return

        if not self.__item_title.hasAcceptableInput():
            self.view.show_error("Invalid title")
            return

        data = {
            "title": self.__item_title.text(),
            "quantity": self.__quantity.value()
        }

        self.repository.update_item(self.__item_id,data)
        self.__main_presenter.load_items()


    def on_submit(self):

        if not self.__barcode.hasAcceptableInput():
            self.view.show_error("Invalid barcode")
            return

        if not self.__item_title.hasAcceptableInput():
            self.view.show_error("Invalid title")
            return

        data = {
            "barcode": self.__barcode.text(),
            "title": self.__item_title.text(),
            "quantity": self.__quantity.value()
        }

        self.repository.insert_item(data)
        self.__main_presenter.load_items()


    def clear_all_fields(self):
        pass


