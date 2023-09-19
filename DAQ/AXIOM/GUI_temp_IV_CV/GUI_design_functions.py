from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QSizePolicy, QGroupBox, QSpinBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class VoltageSettings(QGroupBox):
    def __init__(self):
        super().__init__(title='Voltage Settings')

        self.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.voltage_ramp_start = QSpinBox()
        self.voltage_ramp_start.setRange(-1000, 1000)
        self.voltage_ramp_start.setValue(0)
        self.voltage_ramp_start.setSingleStep(10)
        self.voltage_ramp_start.setFixedSize(100, 25)
        self.voltage_ramp_start.setAlignment(Qt.AlignmentFlag.AlignCenter)
        voltage_ramp_start_labelbox = add_label_to_input(self.voltage_ramp_start, 'Start Voltage (V)')

        self.voltage_ramp_stop = QSpinBox()
        self.voltage_ramp_stop.setRange(-1000, 10000)
        self.voltage_ramp_stop.setValue(-800)
        self.voltage_ramp_stop.setSingleStep(10)
        self.voltage_ramp_stop.setFixedSize(100, 25)
        self.voltage_ramp_stop.setAlignment(Qt.AlignmentFlag.AlignCenter)
        voltage_ramp_stop_labelbox = add_label_to_input(self.voltage_ramp_stop, 'Stop Voltage (V)')

        self.voltage_ramp_step = QSpinBox()
        self.voltage_ramp_step.setRange(0, 500)
        self.voltage_ramp_step.setValue(10)
        self.voltage_ramp_step.setSingleStep(1)
        self.voltage_ramp_step.setFixedSize(100, 25)
        self.voltage_ramp_step.setAlignment(Qt.AlignmentFlag.AlignCenter)
        voltage_ramp_step_labelbox = add_label_to_input(self.voltage_ramp_step, 'Voltage Step Size (V)')

        vol_set_layout = QHBoxLayout()
        vol_set_layout.addWidget(voltage_ramp_start_labelbox)
        vol_set_layout.addWidget(voltage_ramp_stop_labelbox)
        vol_set_layout.addWidget(voltage_ramp_step_labelbox)
        self.setLayout(vol_set_layout)


def add_label_to_input(input_field: QWidget, label: str) -> QWidget:
    label_layout = QVBoxLayout()
    label_widget = QLabel(label)
    label_font = QFont()
    label_font.setPointSize(8)
    label_font.setBold(True)
    label_widget.setFont(label_font)
    label_layout.addWidget(label_widget)
    label_layout.setAlignment(label_widget, Qt.AlignmentFlag.AlignHCenter)
    label_layout.addWidget(input_field)
    label_layout.setAlignment(input_field, Qt.AlignmentFlag.AlignHCenter)
    label_layout.setSpacing(8)
    label_layout.setContentsMargins(0, 0, 0, 0)

    combo_widget = QWidget()
    combo_widget.setContentsMargins(0, 0, 0, 0)
    combo_widget.setLayout(label_layout)
    combo_widget.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

    return combo_widget
