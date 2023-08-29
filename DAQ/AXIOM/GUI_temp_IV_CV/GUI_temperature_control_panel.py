from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, \
    QGroupBox, QPushButton, QDoubleSpinBox
from PySide6.QtCore import Qt

from .GUI_design_functions import add_label_to_input


class TemperatureControlPanel(QWidget):
    def __init__(self, start_chiller, stop_chiller, toggle_peltiers, peltiers_active, get_measurement_directory,
                 select_measuremnet_directory, save_temperature_parameters, temp_config):
        super().__init__()

        self.setFixedWidth(400)

        self.current_directory = QLabel(get_measurement_directory())

        directory_selection = QPushButton('Select Measurement Directory')
        directory_selection.setFixedSize(200, 25)
        directory_selection.clicked.connect(select_measuremnet_directory)

        peltier_control = QGroupBox(title='Peltier Control')
        peltier_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.peltier_target_box = QDoubleSpinBox()
        self.peltier_target_box.setFixedSize(125, 25)
        self.peltier_target_box.setDecimals(2)
        self.peltier_target_box.setRange(-100, 30)
        self.peltier_target_box.setSingleStep(1.0)
        self.peltier_target_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.peltier_target_box.setValue(temp_config['target_temperature'])
        peltier_target_labelbox = add_label_to_input(self.peltier_target_box, 'Target Temperature (°C)')
        self.toggle_peltier_button = QPushButton('Start Peltier Elements' if not peltiers_active else 'Stop Peltier Elements')
        self.toggle_peltier_button.setFixedSize(150, 25)
        self.toggle_peltier_button.clicked.connect(toggle_peltiers)
        peltier_layout = QHBoxLayout()
        peltier_layout.addWidget(peltier_target_labelbox)
        peltier_layout.addWidget(self.toggle_peltier_button)
        peltier_control.setLayout(peltier_layout)

        chiller_control = QGroupBox(title='Chiller Control')
        chiller_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.chiller_setpoint_box = QDoubleSpinBox()
        self.chiller_setpoint_box.setFixedSize(125, 25)
        self.chiller_setpoint_box.setDecimals(2)
        self.chiller_setpoint_box.setRange(-100, 35)
        self.chiller_setpoint_box.setSingleStep(1.0)
        self.chiller_setpoint_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.chiller_setpoint_box.setValue(temp_config['chiller_setpoint'])
        chiller_setpoint_labelbox = add_label_to_input(self.chiller_setpoint_box, 'Chiller Setpoint (°C)')
        start_chiller_button = QPushButton('Start Chiller')
        start_chiller_button.setFixedSize(80, 25)
        start_chiller_button.clicked.connect(start_chiller)
        stop_chiller_button = QPushButton('Stop Chiller')
        stop_chiller_button.setFixedSize(80, 25)
        stop_chiller_button.clicked.connect(stop_chiller)
        chiller_layout = QHBoxLayout()
        chiller_layout.addWidget(chiller_setpoint_labelbox)
        chiller_layout.addWidget(start_chiller_button)
        chiller_layout.addWidget(stop_chiller_button)
        chiller_control.setLayout(chiller_layout)

        save_button = QPushButton('Apply Changed Parameters')
        save_button.setFixedSize(200, 25)
        save_button.clicked.connect(save_temperature_parameters)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addWidget(self.current_directory)
        layout.addWidget(directory_selection)
        layout.addWidget(peltier_control)
        layout.addWidget(chiller_control)
        layout.addWidget(QLabel(''))
        layout.addWidget(save_button)
        layout.setAlignment(save_button, Qt.AlignmentFlag.AlignHCenter)
        self.setLayout(layout)
