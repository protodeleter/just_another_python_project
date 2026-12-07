

from Views.DialogView import DialogView
from Services.validation import Validator
class DialogPresenter:

    __ui = None
    __view = None
    __item_title = None
    __repository = None
    __barcode = None
    __quantity = None
    __main_presenter = None


    def __init__(self, view: DialogView, repository, mainpresenter):
        self.view = view
        self.view.ui.pushButton.clicked.connect(self.on_submit)

        self.view.ui.buttonBox.accepted.connect( self.on_submit )

        self.repository = repository
        self.__main_presenter = mainpresenter

        self.__ui = self.view.ui

        self.__quantity = self.__ui.quantity
        self.__item_title = self.__ui.item_title
        self.__barcode = self.__ui.barcodeLineEdit


        self.__ui.barcodeLineEdit.textChanged.connect(
            self.view.on_first_field_changed
        )

        self.__ui.item_title.textChanged.connect(
            self.view.on_second_field_changed
        )





    def on_submit(self):
        value = self.__barcode.text()
        value2 = self.__item_title.text()
        value3 = self.__quantity.value()

        if Validator.validate_barcode_field(value)

        data = {"barcode": value, "title": value2, "quantity": value3}

        self.repository.insert_item(data)
        self.__main_presenter.load_items()

    def clear_all_fields(self):
        pass


