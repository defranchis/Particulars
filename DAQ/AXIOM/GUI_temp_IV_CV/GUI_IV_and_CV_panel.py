from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QSizePolicy, QGroupBox, QDoubleSpinBox, QSpinBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from .GUI_IV_CV_plot import IV_CV_Plot
from .GUI_design_functions import VoltageSettings, add_label_to_input


class IV_and_CV_Panel(QWidget):
    def __init__(self, measurement_type: str, start_measurement_thread):
        if measurement_type not in ['IV', 'CV']:
            raise ValueError('The mode of the panel must be "IV" or "CV"!')
        self.measurement_type = measurement_type

        super().__init__()

        self.measurement_indicator = QLabel('')
        self.measurement_indicator.setFixedSize(15, 15)
        self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #FBFBFB;')
        self.measurement_info = QLabel('')
        self.measurement_info.setFixedWidth(250)
        self.measurement_info.setContentsMargins(3, 3, 3, 3)
        self.measurement_info.setStyleSheet('background-color: #FBFBFB;')
        indicator_layout = QHBoxLayout()
        indicator_layout.setContentsMargins(0, 0, 0, 0)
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

        self.advanced_settings = QGroupBox(title='Advanced Settings')
        self.advanced_settings.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.compliance_value = QDoubleSpinBox()
        self.compliance_value.setRange(0, 1000)
        self.compliance_value.setDecimals(1)
        self.compliance_value.setValue(100)
        self.compliance_value.setSingleStep(1)
        self.compliance_value.setFixedSize(100, 25)
        self.compliance_value.setAlignment(Qt.AlignmentFlag.AlignCenter)
        compliance_value_labelbox = add_label_to_input(self.compliance_value, 'Compliance (nA)')

        self.measure_delay = QSpinBox()
        self.measure_delay.setRange(0, 100)
        self.measure_delay.setValue(5)
        self.measure_delay.setSingleStep(1)
        self.measure_delay.setFixedSize(100, 25)
        self.measure_delay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        measure_delay_labelbox = add_label_to_input(self.measure_delay, 'Measure Delay (s)')

        self.sample_number = QSpinBox()
        self.sample_number.setRange(0, 100)
        self.sample_number.setValue(20)
        self.sample_number.setSingleStep(1)
        self.sample_number.setFixedSize(100, 25)
        self.sample_number.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sample_number_labelbox = add_label_to_input(self.sample_number, 'Number of Samples')

        adv_set_layout_top = QHBoxLayout()
        adv_set_layout_top.addWidget(compliance_value_labelbox)
        adv_set_layout_top.addWidget(measure_delay_labelbox)
        adv_set_layout_top.addWidget(sample_number_labelbox)

        self.ramping_speed = QSpinBox()
        self.ramping_speed.setRange(0, 100)
        self.ramping_speed.setValue(20)
        self.ramping_speed.setSingleStep(1)
        self.ramping_speed.setFixedSize(100, 25)
        self.ramping_speed.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ramping_speed_labelbox = add_label_to_input(self.ramping_speed, 'Ramping Speed (V/s)')

        adv_set_layout_bottom = QHBoxLayout()
        adv_set_layout_bottom.addWidget(ramping_speed_labelbox)

        if measurement_type == 'CV':
            self.vol_amplitude = QDoubleSpinBox()
            self.vol_amplitude.setRange(0, 10)
            self.vol_amplitude.setDecimals(2)
            self.vol_amplitude.setValue(0.5)
            self.vol_amplitude.setSingleStep(0.1)
            self.vol_amplitude.setFixedSize(100, 25)
            self.vol_amplitude.setAlignment(Qt.AlignmentFlag.AlignCenter)
            vol_amplitude_labelbox = add_label_to_input(self.vol_amplitude, 'LCR Voltage (mV)')

            self.lcr_frequency = QDoubleSpinBox()
            self.lcr_frequency.setRange(0, 100)
            self.lcr_frequency.setDecimals(2)
            self.lcr_frequency.setValue(2)
            self.lcr_frequency.setSingleStep(1)
            self.lcr_frequency.setFixedSize(100, 25)
            self.lcr_frequency.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lcr_frequency_labelbox = add_label_to_input(self.lcr_frequency, 'LCR Frequency (kHz)')

            adv_set_layout_bottom.addWidget(vol_amplitude_labelbox)
            adv_set_layout_bottom.addWidget(lcr_frequency_labelbox)

        all_adv_layout = QVBoxLayout()
        all_adv_layout.addLayout(adv_set_layout_top)
        all_adv_layout.addSpacing(10)
        all_adv_layout.addLayout(adv_set_layout_bottom)
        self.advanced_settings.setLayout(all_adv_layout)

        self.start_button = QPushButton('Start {} Measurement'.format(self.measurement_type))
        self.start_button.setFixedWidth(180)
        self.abort_button = QPushButton('Abort {} Measurement'.format(self.measurement_type))
        self.abort_button.setFixedWidth(180)
        self.abort_button.setEnabled(False)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)
        button_layout.addStretch(1)
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.abort_button)
        button_layout.addStretch(1)

        self.results_canvas = IV_CV_Plot(measurement_type=self.measurement_type)

        self.start_button.clicked.connect(start_measurement_thread)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 20, 10, 10)
        layout.setSpacing(20)
        layout.addWidget(indicator_widget)
        layout.addLayout(filename_layout)
        layout.addWidget(self.voltage_settings)
        layout.addWidget(self.advanced_settings)
        layout.addLayout(button_layout)
        layout.addStretch(1)
        layout.addWidget(self.results_canvas)
        self.setLayout(layout)

    def set_measurement_indicator(self, mode: int):
        if mode == 1:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #1bde4f')
            self.measurement_info.setText('{} Measurement in operation'.format(self.measurement_type))
        elif mode == 2:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #f0ca24')
            self.measurement_info.setText('Ready for {} Measurement'.format(self.measurement_type))
        elif mode == 3:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.measurement_info.setText('Ramping down {} Measurement'.format(self.measurement_type))
        elif mode == 4:
            self.measurement_indicator.setStyleSheet('border: 1px solid #000000; background-color: #c72e26')
            self.measurement_info.setText('Wait for other Measurement to be finished')
        else:
            raise ValueError('The parameter "mode" must be 1, 2, 3 or 4!')
