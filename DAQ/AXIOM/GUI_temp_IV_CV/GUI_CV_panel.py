from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QSizePolicy
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from .GUI_IV_CV_plot import IV_CV_Plot
from .GUI_design_functions import VoltageSettings


class CV_Panel(QWidget):
    def __init__(self, start_measurement_thread):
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

        self.voltage_settings = VoltageSettings()

        self.current_voltage = QLabel('')

        self.start_button = QPushButton('Start CV Measurement')
        self.start_button.setFixedWidth(180)
        self.abort_button = QPushButton('Abort CV Measurement')
        self.abort_button.setFixedWidth(180)
        self.abort_button.setEnabled(False)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)
        button_layout.addStretch(1)
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.abort_button)
        button_layout.addStretch(1)

        self.results_canvas = IV_CV_Plot(measurement_type='CV')

        self.start_button.clicked.connect(start_measurement_thread)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 20, 10, 10)
        layout.setSpacing(40)
        layout.addWidget(indicator_widget)
        layout.addLayout(filename_layout)
        layout.addWidget(self.voltage_settings)
        layout.addWidget(self.current_voltage)
        layout.addLayout(button_layout)
        layout.addWidget(self.results_canvas)
        self.setLayout(layout)

    def display_current_voltage(self, voltage: float):
        if voltage is not None:
            self.current_voltage.setText('Current Voltage: {:.2f} V'.format(voltage))
        else:
            self.current_voltage.setText('')

    def set_measurement_indicator(self, mode: int):
        if mode == 1:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #1bde4f')
            self.measurement_info.setText('CV Measurement in operation')
        elif mode == 2:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #f0ca24')
            self.measurement_info.setText('Ready for CV Measurement')
        elif mode == 3:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.measurement_info.setText('Ramping down CV Measurement')
        elif mode == 4:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.measurement_info.setText('Wait for other Measurement to be finished')
        else:
            raise ValueError('The parameter "mode" must be 1, 2, 3 or 4!')
