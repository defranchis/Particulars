from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QTextEdit


class TCT_Panel(QWidget):
    def __init__(self, toggle_temperature_log):
        super().__init__()

        self.filename_field = QTextEdit()
        self.filename_field.setFixedWidth(200)

        self.log_toggle_button = QPushButton('Start Temperature Log')
        self.log_toggle_button.setFixedSize(150, 100)
        self.log_toggle_button.clicked.connect(toggle_temperature_log)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.addWidget(self.log_toggle_button)
        self.setLayout(layout)
