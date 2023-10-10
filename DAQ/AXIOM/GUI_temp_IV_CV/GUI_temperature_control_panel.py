from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, \
    QGroupBox, QPushButton, QDoubleSpinBox, QSizePolicy
from PySide6.QtCore import Qt

from .GUI_design_functions import add_label_to_input


class TemperatureControlPanel(QWidget):
    def __init__(self, start_chiller, stop_chiller, toggle_peltiers, peltiers_active, get_measurement_directory,
                 select_measuremnet_directory, save_temperature_parameters, temp_config, switch_IV, switch_CV, switch_TCT):
        super().__init__()

        self.setFixedWidth(400)
        self.setContentsMargins(0, 10, 0, 10)

        directory_selection = QGroupBox(title='Measurement Directory')
        directory_selection.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        directory_selection.setContentsMargins(10, 30, 10, 10)

        directory_label = QLabel('Current Measurement Directory:')

        self.current_directory_box = QLabel(get_measurement_directory())
        self.current_directory_box.setFixedWidth(350)
        self.current_directory_box.setContentsMargins(3, 3, 3, 3)
        self.current_directory_box.setStyleSheet('background-color: #FBFBFB;')

        select_directory = QPushButton('Select Measurement Directory')
        select_directory.setFixedSize(200, 25)
        select_directory.clicked.connect(select_measuremnet_directory)

        directory_selection_layout = QVBoxLayout()
        directory_selection_layout.addWidget(directory_label)
        directory_selection_layout.addSpacing(5)
        directory_selection_layout.addWidget(self.current_directory_box)
        directory_selection_layout.addSpacing(20)
        directory_selection_layout.addWidget(select_directory)
        directory_selection_layout.setAlignment(self.current_directory_box, Qt.AlignmentFlag.AlignHCenter)
        directory_selection_layout.setAlignment(select_directory, Qt.AlignmentFlag.AlignHCenter)
        directory_selection.setLayout(directory_selection_layout)
        directory_selection.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

        switch_control = QGroupBox(title='Switch Box Control')
        switch_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        switch_control.setContentsMargins(10, 30, 10, 10)

        self.switch_info = QLabel('Select Channel')
        self.switch_info.setFixedWidth(100)
        self.switch_info.setContentsMargins(3, 3, 3, 3)
        self.switch_info.setStyleSheet('background-color: #FBFBFB;')

        switch_layout_top = QHBoxLayout()
        switch_layout_top.addWidget(self.switch_info)

        self.IV_switch_button = QPushButton('IV')
        self.IV_switch_button.setFixedSize(35, 25)
        self.IV_switch_button.clicked.connect(switch_IV)
        self.CV_switch_button = QPushButton('CV')
        self.CV_switch_button.setFixedSize(35, 25)
        self.CV_switch_button.clicked.connect(switch_CV)
        self.TCT_switch_button = QPushButton('TCT')
        self.TCT_switch_button.setFixedSize(35, 25)
        self.TCT_switch_button.clicked.connect(switch_TCT)

        switch_layout_bottom = QHBoxLayout()
        switch_layout_bottom.addWidget(self.IV_switch_button)
        switch_layout_bottom.addWidget(self.CV_switch_button)
        switch_layout_bottom.addWidget(self.TCT_switch_button)

        switch_layout = QVBoxLayout()
        switch_layout.addLayout(switch_layout_top)
        switch_layout.setAlignment(switch_layout_top, Qt.AlignmentFlag.AlignHCenter)
        switch_layout.addLayout(switch_layout_bottom)
        switch_layout.setAlignment(switch_layout_bottom, Qt.AlignmentFlag.AlignHCenter)
        switch_layout.setSpacing(20)
        switch_control.setLayout(switch_layout)
        switch_control.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

        chiller_control = QGroupBox(title='Chiller Control')
        chiller_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        chiller_control.setContentsMargins(10, 30, 10, 10)

        self.chiller_indicator = QLabel('')
        self.chiller_indicator.setFixedSize(15, 15)
        self.chiller_indicator.setStyleSheet('border: 1px solid #000000; background-color: #FBFBFB;')
        self.chiller_info = QLabel('')
        self.chiller_info.setFixedWidth(225)
        self.chiller_info.setContentsMargins(3, 3, 3, 3)
        self.chiller_info.setStyleSheet('background-color: #FBFBFB;')

        chiller_layout_top = QHBoxLayout()
        chiller_layout_top.addStretch(1)
        chiller_layout_top.addWidget(self.chiller_indicator)
        chiller_layout_top.setAlignment(self.chiller_indicator, Qt.AlignmentFlag.AlignVCenter)
        chiller_layout_top.addWidget(self.chiller_info)
        chiller_layout_top.setSpacing(20)

        self.chiller_setpoint_box = QDoubleSpinBox()
        self.chiller_setpoint_box.setFixedSize(125, 25)
        self.chiller_setpoint_box.setDecimals(2)
        self.chiller_setpoint_box.setRange(-100, 35)
        self.chiller_setpoint_box.setSingleStep(1.0)
        self.chiller_setpoint_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.chiller_setpoint_box.setValue(temp_config['chiller_setpoint'])
        self.chiller_setpoint_box.valueChanged.connect(self.enable_save_button)
        chiller_setpoint_labelbox = add_label_to_input(self.chiller_setpoint_box, 'Chiller Setpoint (°C)')
        self.start_chiller_button = QPushButton('Start Chiller')
        self.start_chiller_button.setFixedSize(75, 25)
        self.start_chiller_button.clicked.connect(start_chiller)
        self.stop_chiller_button = QPushButton('Stop Chiller')
        self.stop_chiller_button.setFixedSize(75, 25)
        self.stop_chiller_button.clicked.connect(stop_chiller)
        chiller_layout_bottom = QHBoxLayout()
        chiller_layout_bottom.addStretch(1)
        chiller_layout_bottom.addWidget(chiller_setpoint_labelbox)
        chiller_layout_bottom.addWidget(self.start_chiller_button)
        chiller_layout_bottom.addWidget(self.stop_chiller_button)
        chiller_layout_bottom.setAlignment(self.start_chiller_button, Qt.AlignmentFlag.AlignBottom)
        chiller_layout_bottom.setAlignment(self.stop_chiller_button, Qt.AlignmentFlag.AlignBottom)
        chiller_layout_bottom.addStretch(1)
        chiller_layout_bottom.setSpacing(20)

        chiller_layout = QVBoxLayout()
        chiller_layout.addLayout(chiller_layout_top)
        chiller_layout.addLayout(chiller_layout_bottom)
        chiller_layout.setSpacing(20)
        chiller_control.setLayout(chiller_layout)
        chiller_control.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

        peltier_control = QGroupBox(title='Peltier Control')
        peltier_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        peltier_control.setContentsMargins(10, 30, 10, 10)

        self.peltier_indicator = QLabel('')
        self.peltier_indicator.setFixedSize(15, 15)
        self.peltier_indicator.setStyleSheet('border: 1px solid #000000; background-color: #FBFBFB;')
        self.peltier_info = QLabel('')
        self.peltier_info.setFixedWidth(225)
        self.peltier_info.setContentsMargins(3, 3, 3, 3)
        self.peltier_info.setStyleSheet('background-color: #FBFBFB;')
        peltier_layout_top = QHBoxLayout()
        peltier_layout_top.addStretch(1)
        peltier_layout_top.addWidget(self.peltier_indicator)
        peltier_layout_top.setAlignment(self.peltier_indicator, Qt.AlignmentFlag.AlignVCenter)
        peltier_layout_top.addWidget(self.peltier_info)
        peltier_layout_top.setSpacing(20)

        self.peltier_target_box = QDoubleSpinBox()
        self.peltier_target_box.setFixedSize(125, 25)
        self.peltier_target_box.setDecimals(2)
        self.peltier_target_box.setRange(-100, 30)
        self.peltier_target_box.setSingleStep(1.0)
        self.peltier_target_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.peltier_target_box.setValue(temp_config['target_temperature'])
        self.peltier_target_box.valueChanged.connect(self.enable_save_button)
        peltier_target_labelbox = add_label_to_input(self.peltier_target_box, 'Target Temperature (°C)')
        self.toggle_peltier_button = QPushButton('Start Peltier Elements' if not peltiers_active else 'Stop Peltier Elements')
        self.toggle_peltier_button.setFixedSize(150, 25)
        self.toggle_peltier_button.clicked.connect(toggle_peltiers)
        peltier_layout_bottom = QHBoxLayout()
        peltier_layout_bottom.addStretch(1)
        peltier_layout_bottom.addWidget(peltier_target_labelbox)
        peltier_layout_bottom.addWidget(self.toggle_peltier_button)
        peltier_layout_bottom.setAlignment(self.toggle_peltier_button, Qt.AlignmentFlag.AlignBottom)
        peltier_layout_bottom.addStretch(1)
        peltier_layout_bottom.setSpacing(20)

        peltier_layout = QVBoxLayout()
        peltier_layout.addLayout(peltier_layout_top)
        peltier_layout.addLayout(peltier_layout_bottom)
        peltier_layout.setSpacing(20)
        peltier_control.setLayout(peltier_layout)
        peltier_control.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

        self.save_button = QPushButton('Apply Changed Parameters')
        self.save_button.setFixedSize(200, 25)
        self.save_button.setEnabled(False)
        self.save_button.clicked.connect(save_temperature_parameters)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addWidget(directory_selection)
        layout.addWidget(chiller_control)
        layout.addWidget(peltier_control)
        layout.addWidget(switch_control)
        layout.addWidget(QLabel(''))
        layout.addWidget(self.save_button)
        layout.setAlignment(self.save_button, Qt.AlignmentFlag.AlignHCenter)
        self.setLayout(layout)

    def enable_save_button(self):
        self.save_button.setEnabled(True)

    def set_peltier_indicator(self, mode: int):
        if mode == 1:
            self.peltier_indicator.setStyleSheet('border: 1px solid #000000; background-color: #1bde4f')
            self.peltier_info.setText('Peltiers are active')
        elif mode == 2:
            self.peltier_indicator.setStyleSheet('border: 1px solid #000000; background-color: #f0ca24')
            self.peltier_info.setText('Peltiers are enabled, but not active')
        elif mode == 3:
            self.peltier_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.peltier_info.setText('Peltiers are deactivated')
        else:
            raise ValueError('The parameter "mode" must be 1, 2 or 3!')

    def set_chiller_indicator(self, mode: int):
        if mode == 1:
            self.chiller_indicator.setStyleSheet('border: 1px solid #000000; background-color: #1bde4f')
            self.chiller_info.setText('Chiller is active')
        elif mode == 2:
            self.chiller_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.chiller_info.setText('Chiller is deactivated')
        else:
            raise ValueError('The parameter "mode" must be 1 or 2!')
