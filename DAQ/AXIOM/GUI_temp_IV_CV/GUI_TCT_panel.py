from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QSizePolicy
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class TCT_Panel(QWidget):
    def __init__(self, toggle_temperature_log, test_stage_movement):
        super().__init__()

        self.measurement_indicator = QLabel('')
        self.measurement_indicator.setFixedSize(15, 15)
        self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #FBFBFB;')
        self.measurement_info = QLabel('')
        self.measurement_info.setFixedWidth(250)
        self.measurement_info.setContentsMargins(3, 3, 3, 3)
        self.measurement_info.setStyleSheet('background-color: #FBFBFB;')
        indicator_layout = QHBoxLayout()
        indicator_layout.addStretch(1)
        indicator_layout.addWidget(self.measurement_indicator)
        indicator_layout.setAlignment(self.measurement_indicator, Qt.AlignmentFlag.AlignVCenter)
        indicator_layout.addWidget(self.measurement_info)
        indicator_layout.addStretch(1)
        indicator_layout.setSpacing(20)
        indicator_widget = QWidget()
        indicator_widget.setLayout(indicator_layout)
        indicator_widget.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

        self.set_measurement_indicator(mode=2)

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

        self.laser_control_button = QPushButton('Test Laser Control')
        self.laser_control_button.setFixedSize(150, 100)
        self.laser_control_button.clicked.connect(test_stage_movement)

        self.log_toggle_button = QPushButton('Start Temperature Log')
        self.log_toggle_button.setFixedSize(150, 100)
        self.log_toggle_button.clicked.connect(toggle_temperature_log)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 20, 10, 10)
        layout.addWidget(indicator_widget)
        layout.addSpacing(40)
        layout.addLayout(filename_layout)
        layout.addStretch(1)
        layout.addWidget(self.log_toggle_button)
        layout.addStretch(1)
        layout.addWidget(self.laser_control_button)
        layout.addStretch(1)
        layout.setAlignment(self.log_toggle_button, Qt.AlignmentFlag.AlignHCenter)
        layout.setAlignment(self.laser_control_button, Qt.AlignmentFlag.AlignHCenter)
        self.setLayout(layout)

    def set_measurement_indicator(self, mode: int):
        if mode == 1:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #1bde4f')
            self.measurement_info.setText('TCT Measurement in operation')
        elif mode == 2:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #f0ca24')
            self.measurement_info.setText('Ready for TCT Measurement')
        elif mode == 4:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.measurement_info.setText('Wait for other Measurement to be finished')
        else:
            raise ValueError('The parameter "mode" must be 1, 2, or 4!')
