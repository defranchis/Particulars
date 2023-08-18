from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, \
    QGroupBox, QPushButton, QSpinBox
from PySide6.QtCore import Qt

class TemperatureControlPanel(QWidget):
    def __init__(self, start_chiller):
        super().__init__()

        self.setFixedWidth(400)

        chiller_control = QGroupBox(title='Chiller Control')
        chiller_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        target_temp_box = QSpinBox()
        target_temp_box.setFixedSize(100, 25)
        toggle_chiller = QPushButton('Start Chiller')
        toggle_chiller.setFixedSize(80, 25)
        toggle_chiller.clicked.connect(start_chiller)
        chiller_layout = QHBoxLayout()
        chiller_layout.addWidget(target_temp_box)
        chiller_layout.addWidget(toggle_chiller)
        chiller_control.setLayout(chiller_layout)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addWidget(chiller_control)
        layout.addWidget(QLabel('Test 2'))
        layout.addWidget(QLabel('Test 3'))
        self.setLayout(layout)
