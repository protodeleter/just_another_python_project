# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QAbstractSpinBox, QApplication, QDialog,
    QDialogButtonBox, QFormLayout, QLabel, QLineEdit,
    QSizePolicy, QSpinBox, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(630, 581)
        Dialog.setMinimumSize(QSize(250, 0))
        Dialog.setMaximumSize(QSize(1280, 16777215))
        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(70, 480, 341, 32))
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Apply|QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)
        self.formLayoutWidget = QWidget(Dialog)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(40, 30, 411, 361))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapAllRows)
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.barcodeLabel = QLabel(self.formLayoutWidget)
        self.barcodeLabel.setObjectName(u"barcodeLabel")
        font = QFont()
        font.setPointSize(16)
        self.barcodeLabel.setFont(font)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.barcodeLabel)

        self.barcodeLineEdit = QLineEdit(self.formLayoutWidget)
        self.barcodeLineEdit.setObjectName(u"barcodeLineEdit")
        self.barcodeLineEdit.setMinimumSize(QSize(250, 0))
        self.barcodeLineEdit.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1e1e1e;\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 4px;\n"
"    padding: 10px;\n"
"margin-bottom: 20px;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    border: 1px solid #555555;\n"
"}\n"
"\n"
"QLineEdit[invalid=\"true\"] {\n"
"    border: 1px solid #ff4268;\n"
"}")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.barcodeLineEdit)

        self.item_title = QLineEdit(self.formLayoutWidget)
        self.item_title.setObjectName(u"item_title")
        self.item_title.setMinimumSize(QSize(250, 0))
        self.item_title.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1e1e1e;\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 4px;\n"
"    padding: 10px;\n"
"	width: 100%;\n"
"	margin-bottom: 20px;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    border: 1px solid #555555;\n"
"}\n"
"\n"
"QLineEdit[invalid=\"true\"] {\n"
"    border: 1px solid #ff4268;\n"
"}")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.item_title)

        self.quantity = QSpinBox(self.formLayoutWidget)
        self.quantity.setObjectName(u"quantity")
        font1 = QFont()
        font1.setPointSize(20)
        self.quantity.setFont(font1)
        self.quantity.setStyleSheet(u"QSpinBox{\n"
"	width: 100px;\n"
"	height: 35px;\n"
"	padding-left: 10px\n"
"}\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    width: 25px;\n"
"}")
        self.quantity.setWrapping(False)
        self.quantity.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.quantity.setProperty(u"showGroupSeparator", True)
        self.quantity.setMinimum(1)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.quantity)


        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        self.buttonBox.clicked.connect(Dialog.update)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.barcodeLabel.setText(QCoreApplication.translate("Dialog", u"Barcode", None))
        self.barcodeLineEdit.setPlaceholderText(QCoreApplication.translate("Dialog", u"Scan barcode or entrer manually", None))
        self.item_title.setPlaceholderText(QCoreApplication.translate("Dialog", u"Item title", None))
        self.quantity.setSpecialValueText("")
        self.quantity.setPrefix(QCoreApplication.translate("Dialog", u"Quantity ", None))
    # retranslateUi

