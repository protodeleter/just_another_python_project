
from Views.DialogView import DialogView
from Presenters.DialogPresenter import DialogPresenter

class MainWindowPresenter:
    def __init__(self, view, repository):
        self.view = view
        self.repository = repository
        self.view.item_clicked.connect(self.on_item_clicked)
        self.view.ui.pushButton.clicked.connect(self.on_click)

        self.repository.get_item(1)

    def load_items(self):
        data = self.repository.get_all_items()
        self.view.render_table(data)

    def on_item_clicked(self, item_id):
        self.repository.delete_item(item_id)
        self.load_items()

    def on_click(self):
        dialog = DialogView(self.view)
        presenter = DialogPresenter(dialog,self.repository, self)
        dialog.exec()

        # self.repository.add_contact(name, email)
