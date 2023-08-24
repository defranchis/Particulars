from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, \
    QGroupBox, QPushButton, QSpinBox
from PySide6.QtCore import Qt

class TemperatureControlPanel(QWidget):
    def __init__(self, start_chiller, stop_chiller, get_measurement_directory, select_measuremnet_directory):
        super().__init__()

        self.setFixedWidth(400)

        self.current_directory = QLabel(get_measurement_directory())

        directory_selection = QPushButton('Select Measurement Directory')
        directory_selection.setFixedSize(200, 25)
        directory_selection.clicked.connect(select_measuremnet_directory)

        chiller_control = QGroupBox(title='Chiller Control')
        chiller_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        target_temp_box = QSpinBox()
        target_temp_box.setFixedSize(100, 25)
        start_chiller_button = QPushButton('Start Chiller')
        start_chiller_button.setFixedSize(80, 25)
        start_chiller_button.clicked.connect(start_chiller)
        stop_chiller_button = QPushButton('Stop Chiller')
        stop_chiller_button.setFixedSize(80, 25)
        stop_chiller_button.clicked.connect(stop_chiller)
        chiller_layout = QHBoxLayout()
        chiller_layout.addWidget(target_temp_box)
        chiller_layout.addWidget(start_chiller_button)
        chiller_layout.addWidget(stop_chiller_button)
        chiller_control.setLayout(chiller_layout)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addWidget(self.current_directory)
        layout.addWidget(directory_selection)
        layout.addWidget(chiller_control)
        layout.addWidget(QLabel('Test 2'))
        self.setLayout(layout)
