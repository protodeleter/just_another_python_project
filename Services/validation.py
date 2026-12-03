from PySide6.QtGui import QValidator


class Validator(QValidator):

    @staticmethod
    def validate_barcode_field(value):

        if len(value) >= 8:
            return QValidator.State.Acceptable

        return QValidator.State.Intermediate

    def validate(self, text, pos):
        state = self.validate_barcode_field(text)


        return state, text, pos