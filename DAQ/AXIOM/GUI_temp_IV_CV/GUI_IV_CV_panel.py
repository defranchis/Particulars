from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSpinBox
from PySide6.QtCore import Qt
from .GUI_temp_hum_plot import TempHumPlot


class IV_CV_Panel(QWidget):
    def __init__(self, start_measurement_thread):
        super().__init__()

        self.CV_button = QPushButton('Start CV Measurement')

        self.voltage_ramp_start = QSpinBox()
        self.voltage_ramp_start.setRange(-1000, 0)
        self.voltage_ramp_start.setValue(0)
        self.voltage_ramp_start.setSingleStep(1)
        self.voltage_ramp_start.setFixedSize(100, 25)
        self.voltage_ramp_start.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # self.voltage_ramp_start.valueChanged.connect(change_eval_duration)
        self.voltage_ramp_stop = QSpinBox()
        self.voltage_ramp_stop.setRange(-1000, 0)
        self.voltage_ramp_stop.setValue(-800)
        self.voltage_ramp_stop.setSingleStep(1)
        self.voltage_ramp_stop.setFixedSize(100, 25)
        self.voltage_ramp_stop.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.voltage_ramp_step = QSpinBox()
        self.voltage_ramp_step.setRange(-50, -1)
        self.voltage_ramp_step.setValue(-10)
        self.voltage_ramp_step.setSingleStep(1)
        self.voltage_ramp_step.setFixedSize(100, 25)
        self.voltage_ramp_step.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.results_canvas = TempHumPlot(labels_temp=['Target (PCB) Temperature', 'Chiller Setpoint',
                                                       'Chiller Temperature (internal)', 'Housing Temperature',
                                                       'Sensor Box Temperature', 'PCB Temperature', 'Pt1000 Temperature'],
                                          labels_hum=['Housing Humidity', 'Sensor Box Humidity'],
                                          line_colors_temp=['green', 'black', 'cyan', 'red', 'blue', 'orange', 'purple'],
                                          line_colors_hum=['red', 'blue'])

        self.CV_button.clicked.connect(start_measurement_thread)

        layout_voltage_settings = QHBoxLayout()
        layout_voltage_settings.setSpacing(20)
        layout_voltage_settings.addWidget(self.voltage_ramp_start)
        layout_voltage_settings.addWidget(self.voltage_ramp_stop)
        layout_voltage_settings.addWidget(self.voltage_ramp_step)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addWidget(self.CV_button)
        layout.addWidget(self.results_canvas)
        layout.addLayout(layout_voltage_settings)
        self.setLayout(layout)
