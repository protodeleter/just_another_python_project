from logging import log

from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QPushButton,
    QTableWidgetItem, QDialog,
)
from ui_mainwindow import Ui_MainWindow


class MainWindow(QMainWindow):
    delete_button_clicked = Signal(int)  # Define a signal carrying an integer
    edit_button_clicked = Signal(int)
    def __init__(self):
        super().__init__()
        self.button = None
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("My Application")

    def render_table(self, data):
        table = self.ui.tableWidget

        table.setMaximumWidth(1300)

        table.setMinimumWidth(1050)
        table.setMinimumHeight(600)
        table.setColumnCount(8)
        table.setRowCount(len(data))

        table.setColumnWidth(4, 200)  # Created
        table.setColumnWidth(5, 200)  # Updated
        table.setHorizontalHeaderLabels([
            "id", "Title", "Quantity", "Barcode",
            "Created", "Updated", "Delete", "Edit"
        ])

        for row_index, record in enumerate(data):
            for col_index, value in enumerate(record):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                table.setItem(
                    row_index,
                    col_index,
                    item
                )

            # Add button in column 6
            button = QPushButton("Delete")
            button2 = QPushButton("Edit")
            table.setCellWidget(row_index, 6, button)
            table.setCellWidget(row_index, 7, button2)




            button.clicked.connect(
                lambda checked=False, item_id=record[0]:
                self.delete_button_clicked.emit(item_id)
            )
            
            button2.clicked.connect(
                lambda checked=False, item_id=record[0]:
                self.edit_button_clicked.emit(item_id)
            )