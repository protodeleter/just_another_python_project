from PySide6.QtCore import Qt
from PySide6.QtGui import QKeyEvent, QShortcut, QKeySequence
from PySide6.QtWidgets import QFormLayout, QLineEdit, QApplication, QDialog

from Services.logger import Logger
from Views.DialogView import DialogView
from Presenters.DialogPresenter import DialogPresenter

class MainWindowPresenter:
    def __init__(self, view, repository):
        self.view = view
        self.repository = repository
        self.view.delete_button_clicked.connect(self.on_delete_clicked)
        self.view.edit_button_clicked.connect(self.on_edit_clicked)

        self.view.ui.pushButton.clicked.connect(self.on_click)
        self.shortcut = QShortcut(
            QKeySequence("F2"),
            self.view
        )

        self.shortcut.activated.connect(self.open_dialog)

    def open_dialog(self):
        dialog = DialogView(self.view)
        presenter = DialogPresenter(dialog, self.repository, self)
        dialog.exec()


    def close_all_dialogs(self):
        for widget in QApplication.topLevelWidgets():
            if isinstance(widget, QDialog):
                widget.close()


    def on_barcode_scanned(self, barcode):

        self.close_all_dialogs()
        dialog = DialogView(self.view)

        Logger.log("Barcode scanned")

        dialog_presenter = DialogPresenter(
            dialog, self.repository, self
        )

        dialog.ui.barcodeLineEdit.setText(barcode)
        dialog.exec()


    def load_items(self):
        data = self.repository.get_all_items()
        self.view.render_table(data)
        Logger.log("Items loaded")

    def on_delete_clicked(self, item_id):
        self.repository.delete_item(item_id)
        Logger.log(f"Delete clicked {item_id}")
        self.load_items()

    def on_edit_clicked(self, item_id):


        item_from_db = self.repository.get_item(item_id)

        Logger.log(f"Edit item clicked {item_from_db[0][3]}" )

        dialog = DialogView(self.view)

        forml = dialog.findChild( QFormLayout)
        item = forml.itemAt(1)
        widget = item.widget()
        widget.setText(item_from_db[0][3])
        presenter = DialogPresenter(dialog,self.repository, self)
        presenter.on_first_field_changed()

        dialog.exec()



    def on_click(self):
        dialog = DialogView(self.view)
        presenter = DialogPresenter(dialog,self.repository, self)
        dialog.exec()
        Logger.log("Add new item clicked")


        # self.repository.add_contact(name, email)
