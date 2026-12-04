from PySide6.QtGui import QValidator


class Validator(QValidator):

    @staticmethod
    def validate_barcode_field(value):

        barcode = int(value)
        if len(str(abs(barcode))) >= 10:
            return QValidator.State.Acceptable

        return QValidator.State.Intermediate

    @staticmethod
    def validate_title(value):
        if len(value) >= 3:
            return QValidator.State.Acceptable

        return QValidator.State.Intermediate



    def validate(self, text, pos, ):
        state = self.validate_barcode_field(text)


        return state, text, pos