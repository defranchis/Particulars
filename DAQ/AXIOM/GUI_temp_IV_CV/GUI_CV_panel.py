from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit
from PySide6.QtCore import Qt
from .GUI_IV_CV_plot import IV_CV_Plot
from .GUI_design_functions import VoltageSettings


class CV_Panel(QWidget):
    def __init__(self, start_measurement_thread):
        super().__init__()

        self.filename_field = QLineEdit()
        self.filename_field.setFixedWidth(200)
        filename_suffix = QLabel(' .csv')
        filename_suffix.setAlignment(Qt.AlignmentFlag.AlignLeft)
        filename_layout = QHBoxLayout()
        filename_layout.setSpacing(0)
        filename_layout.addWidget(self.filename_field)
        filename_layout.addWidget(filename_suffix)

        self.voltage_settings = VoltageSettings()

        self.current_voltage = QLabel('')

        self.start_button = QPushButton('Start CV Measurement')
        self.abort_button = QPushButton('Stop CV Measurement')
        self.abort_button.setEnabled(False)

        self.results_canvas = IV_CV_Plot(measurement_type='CV')

        self.start_button.clicked.connect(start_measurement_thread)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addLayout(filename_layout)
        layout.addWidget(self.voltage_settings)
        layout.addWidget(self.current_voltage)
        layout.addWidget(self.start_button)
        layout.addWidget(self.abort_button)
        layout.addWidget(self.results_canvas)
        self.setLayout(layout)

    def display_current_voltage(self, voltage: float):
        if voltage is not None:
            self.current_voltage.setText('Current Voltage: {:.2f} V'.format(voltage))
        else:
            self.current_voltage.setText('')
