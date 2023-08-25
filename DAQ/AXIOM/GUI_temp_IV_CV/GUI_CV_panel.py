from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QGroupBox, QPushButton, QLabel, QSpinBox, QLineEdit
from PySide6.QtCore import Qt
from .GUI_IV_CV_plot import IV_CV_Plot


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

        voltage_settings = QGroupBox(title='Voltage Settings')
        voltage_settings.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.voltage_ramp_start = QSpinBox()
        self.voltage_ramp_start.setRange(-1000, 0)
        self.voltage_ramp_start.setValue(0)
        self.voltage_ramp_start.setSingleStep(10)
        self.voltage_ramp_start.setFixedSize(100, 25)
        self.voltage_ramp_start.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.voltage_ramp_stop = QSpinBox()
        self.voltage_ramp_stop.setRange(-1000, 0)
        self.voltage_ramp_stop.setValue(-800)
        self.voltage_ramp_stop.setSingleStep(10)
        self.voltage_ramp_stop.setFixedSize(100, 25)
        self.voltage_ramp_stop.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.voltage_ramp_step = QSpinBox()
        self.voltage_ramp_step.setRange(1, 500)
        self.voltage_ramp_step.setValue(10)
        self.voltage_ramp_step.setSingleStep(1)
        self.voltage_ramp_step.setFixedSize(100, 25)
        self.voltage_ramp_step.setAlignment(Qt.AlignmentFlag.AlignCenter)

        vol_set_layout = QHBoxLayout()
        vol_set_layout.addWidget(self.voltage_ramp_start)
        vol_set_layout.addWidget(self.voltage_ramp_stop)
        vol_set_layout.addWidget(self.voltage_ramp_step)
        voltage_settings.setLayout(vol_set_layout)

        self.current_voltage = QLabel('')

        self.start_button = QPushButton('Start CV Measurement')
        self.abort_button = QPushButton('Stop CV Measurement')

        self.results_canvas = IV_CV_Plot(measurement_type='CV')

        self.start_button.clicked.connect(start_measurement_thread)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addLayout(filename_layout)
        layout.addWidget(voltage_settings)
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
