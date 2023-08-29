from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class TCT_Panel(QWidget):
    def __init__(self, toggle_temperature_log):
        super().__init__()

        filename_label = QLabel('Filename:')
        label_font = QFont()
        label_font.setBold(True)
        filename_label.setFont(label_font)
        self.filename_field = QLineEdit()
        self.filename_field.setFixedWidth(200)
        filename_suffix = QLabel(' .csv')
        filename_suffix.setAlignment(Qt.AlignmentFlag.AlignLeft)
        filename_layout = QHBoxLayout()
        filename_layout.setSpacing(0)
        filename_layout.addStretch(1)
        filename_layout.addWidget(filename_label)
        filename_layout.addSpacing(20)
        filename_layout.addWidget(self.filename_field)
        filename_layout.addWidget(filename_suffix)
        filename_layout.addStretch(1)
        filename_layout.setAlignment(filename_label, Qt.AlignmentFlag.AlignVCenter)
        filename_layout.setAlignment(filename_suffix, Qt.AlignmentFlag.AlignVCenter)

        self.log_toggle_button = QPushButton('Start Temperature Log')
        self.log_toggle_button.setFixedSize(150, 100)
        self.log_toggle_button.clicked.connect(toggle_temperature_log)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 20, 10, 10)
        # layout.setSpacing(40)
        layout.addLayout(filename_layout)
        layout.addStretch(1)
        layout.addWidget(self.log_toggle_button)
        layout.addStretch(1)
        layout.setAlignment(self.log_toggle_button, Qt.AlignmentFlag.AlignHCenter)
        self.setLayout(layout)
