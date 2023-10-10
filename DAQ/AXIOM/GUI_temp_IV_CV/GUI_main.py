# === This GUI has to be started by executing the file ../start_GUI.py === #

from os import path
from time import sleep
from PySide6.QtCore import QSize, QThread, Signal
from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QSizePolicy, QFileDialog, QTabWidget, QMessageBox
from .GUI_temperature_control_panel import TemperatureControlPanel
from .GUI_temp_hum_plot import TempHumPlot
from .GUI_IV_and_CV_panel import IV_and_CV_Panel
from .GUI_TCT_panel import TCT_Panel
from .environment_control import EnvironmentControl
from .measurement_sequence_CV import CV_Measurement
from .measurement_sequence_IV import IV_Measurement
from temperature_control import temperature_config
from devices.laser_control.laser_pos import LaserControl


class MainWindow(QMainWindow):

    stop_temp_thread = Signal()

    def __init__(self):
        super().__init__()

        self.measurement_directory = path.abspath('./')

        self.setWindowTitle('Temperature IV CV Control')

        self.setMinimumSize(QSize(1400, 750))
        self.resize(QSize(2000, 1100))

        # Read out or create temperature configuration file #
        temp_config = temperature_config.initialize(config_directory=path.abspath('./'))
        self._peltiers_active = temp_config['voltage_output_on']

        self.temperature_control_panel = TemperatureControlPanel(self.start_chiller, self.stop_chiller, self.toggle_peltiers, self._peltiers_active,
                                                                 self.get_measurement_directory, self.select_measurement_directory,
                                                                 self.save_temperature_parameters, temp_config, self.switch_IV, self.switch_CV, self.switch_TCT)
        self.temperature_control_panel.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Preferred)

        temperature_monitoring_canvas = TempHumPlot(labels_temp=['Target (PCB) Temperature', 'Chiller Setpoint',
                                                                 'Chiller Temperature (internal)', 'Housing Temperature',
                                                                 'Sensor Box Temperature', 'PCB Temperature', 'Pt1000 Temperature'],
                                                    labels_hum=['Housing Humidity', 'Sensor Box Humidity'],
                                                    line_colors_temp=['green', 'black', 'cyan', 'red', 'blue', 'orange', 'purple'],
                                                    line_colors_hum=['red', 'blue'])
        temperature_monitoring_canvas.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        measurement_tabs = QTabWidget()
        measurement_tabs.setTabPosition(QTabWidget.TabPosition.North)
        self.IV_panel = IV_and_CV_Panel(measurement_type='IV', start_measurement_thread=self.start_measurement_thread_IV)
        self.IV_panel.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        measurement_tabs.addTab(self.IV_panel, 'IV Measurement')
        self.CV_panel = IV_and_CV_Panel(measurement_type='CV', start_measurement_thread=self.start_measurement_thread_CV)
        self.CV_panel.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        measurement_tabs.addTab(self.CV_panel, 'CV Measurement')
        self.TCT_panel = TCT_Panel(toggle_temperature_log=self.toggle_temperature_log, test_stage_movement=self.test_stage_movement)
        self.TCT_panel.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        measurement_tabs.addTab(self.TCT_panel, 'TCT Measurement')
        measurement_tabs.setCurrentIndex(0)
        measurement_tabs.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        measurement_tabs.setContentsMargins(10, 10, 10, 10)

        main_widget = QWidget()
        layout = QHBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(30)
        layout.addWidget(self.temperature_control_panel)
        layout.addWidget(temperature_monitoring_canvas)
        layout.addWidget(measurement_tabs)
        main_widget.setLayout(layout)

        self.setCentralWidget(main_widget)
        self.setContentsMargins(0, 0, 0, 0)

        self.temperature_thread = QThread()
        self.environment_control = EnvironmentControl(temp_monitoring_canvas=temperature_monitoring_canvas,
                                                      temp_config=temp_config,
                                                      set_chiller_indicator=self.temperature_control_panel.set_chiller_indicator)
        self.environment_control.moveToThread(self.temperature_thread)
        self.stop_temp_thread.connect(self.environment_control.close_connections)
        self.environment_control.finished.connect(self.temperature_thread.quit)
        self.environment_control.peltier_in_operation.connect(self.live_peltier_indicator)
        self.temperature_thread.started.connect(self.environment_control.start_temperature_timer)
        self.temperature_thread.start()

        self.TCT_thread = None
        self.measurement_thread = None
        self.measurement = None
        self._measurement_active = False
        self.IV_CV_panel = None

    def stop_temperature_thread(self):
        self.stop_temp_thread.emit()
        sleep(2)
        self.temperature_thread.quit()
        self.temperature_thread.wait()

    def get_measurement_directory(self):
        return self.measurement_directory

    def select_measurement_directory(self):
        directory_selection = QFileDialog.getExistingDirectory(parent=self, caption='Select the measurement directory',
                                                               dir=self.measurement_directory, options=QFileDialog.Option.ShowDirsOnly)
        if directory_selection:
            self.measurement_directory = directory_selection
            self.temperature_control_panel.current_directory_box.setText(directory_selection)

    def start_chiller(self):
        self.save_temperature_parameters()
        ret = self.environment_control.chiller.turn_on_off(mode='on')
        if isinstance(ret, str):
            QMessageBox.warning(self, 'Chiller Warning', ret)

    def stop_chiller(self):
        self.save_temperature_parameters()
        ret = self.environment_control.chiller.turn_on_off(mode='off')
        if isinstance(ret, str):
            QMessageBox.warning(self, 'Chiller Warning', ret)

    def switch_IV(self):
        self.environment_control.set_switchbox(measurement_type=3)
        self.environment_control.set_switchbox(measurement_type=3)
        self.environment_control.set_switchbox(measurement_type=3)
        self.temperature_control_panel.switch_info.setText('Switch Box: IV')

    def switch_CV(self):
        self.environment_control.set_switchbox(measurement_type=2)
        self.environment_control.set_switchbox(measurement_type=2)
        self.environment_control.set_switchbox(measurement_type=2)
        self.temperature_control_panel.switch_info.setText('Switch Box: CV')

    def switch_TCT(self):
        self.environment_control.set_switchbox(measurement_type=1)
        self.environment_control.set_switchbox(measurement_type=1)
        self.environment_control.set_switchbox(measurement_type=1)
        self.temperature_control_panel.switch_info.setText('Switch Box: TCT')
                

    def toggle_peltiers(self):
        if not self._peltiers_active:
            self._peltiers_active = True
            self.save_temperature_parameters()
            self.temperature_control_panel.toggle_peltier_button.setText('Stop Peltier Elements')
            self.temperature_control_panel.set_peltier_indicator(mode=2)
        else:
            self._peltiers_active = False
            self.save_temperature_parameters()
            self.temperature_control_panel.toggle_peltier_button.setText('Start Peltier Elements')
            self.temperature_control_panel.set_peltier_indicator(mode=3)

    def live_peltier_indicator(self, in_operation: bool):
        if in_operation:
            self.temperature_control_panel.set_peltier_indicator(mode=1)
        elif self._peltiers_active:
            self.temperature_control_panel.set_peltier_indicator(mode=2)
        else:
            self.temperature_control_panel.set_peltier_indicator(mode=3)

    def save_temperature_parameters(self):
        temperature_config.write(config_directory=path.abspath('./'),
                                 target_temperature=self.temperature_control_panel.peltier_target_box.value(),
                                 voltage_output_on=self._peltiers_active,
                                 chiller_setpoint=self.temperature_control_panel.chiller_setpoint_box.value())
        self.temperature_control_panel.save_button.setEnabled(False)

    def start_measurement_thread_IV(self):
        self.start_measurement_thread(measurement_type='IV')

    def start_measurement_thread_CV(self):
        self.start_measurement_thread(measurement_type='CV')

    def start_measurement_thread(self, measurement_type: str = 'IV'):
        if measurement_type not in ['IV', 'CV']:
            raise ValueError('The measurement type must be "IV" or "CV"!')

        if measurement_type == 'IV':
            self.IV_CV_panel = self.IV_panel
        elif measurement_type == 'CV':
            self.IV_CV_panel = self.CV_panel

        measurement_pre_filename = self.check_filename(measurement_type='IV_CV')
        if measurement_pre_filename == '':
            return

        self._measurement_active = True
        self.IV_panel.start_button.setEnabled(False)
        self.CV_panel.start_button.setEnabled(False)
        self.TCT_panel.log_toggle_button.setEnabled(False)

        if measurement_type == 'IV':
            self.temperature_control_panel.switch_info.setText('Switch Box: IV')
            self.measurement = IV_Measurement(plot_canvas=self.IV_panel.results_canvas, voltage_start=self.IV_panel.voltage_settings.voltage_ramp_start.value(),
                                              voltage_stop=self.IV_panel.voltage_settings.voltage_ramp_stop.value(), voltage_step=self.IV_panel.voltage_settings.voltage_ramp_step.value(),
                                              compliance=self.IV_panel.compliance_value.value(), measure_delay=self.IV_panel.measure_delay.value(),
                                              sample_number=self.IV_panel.sample_number.value(), ramping_speed=self.IV_panel.ramping_speed.value(),
                                              set_switchbox=self.environment_control.set_switchbox,
                                              measurement_active=self.measurement_active, measurement_filename=measurement_pre_filename+'.csv',
                                              set_IV_indicator=self.IV_panel.set_measurement_indicator, set_CV_indicator=self.CV_panel.set_measurement_indicator,
                                              set_TCT_indicator=self.TCT_panel.set_measurement_indicator)
        elif measurement_type == 'CV':
            self.temperature_control_panel.switch_info.setText('Switch Box: CV')
            self.measurement = CV_Measurement(plot_canvas=self.CV_panel.results_canvas, voltage_start=self.CV_panel.voltage_settings.voltage_ramp_start.value(),
                                              voltage_stop=self.CV_panel.voltage_settings.voltage_ramp_stop.value(), voltage_step=self.CV_panel.voltage_settings.voltage_ramp_step.value(),
                                              compliance=self.IV_panel.compliance_value.value(), measure_delay=self.IV_panel.measure_delay.value(),
                                              sample_number=self.IV_panel.sample_number.value(), ramping_speed=self.CV_panel.ramping_speed.value(),
                                              lcr_voltage=self.CV_panel.vol_amplitude.value(), lcr_frequency=self.CV_panel.lcr_frequency.value(),
                                              set_switchbox=self.environment_control.set_switchbox, measurement_active=self.measurement_active,
                                              measurement_filename=measurement_pre_filename+'.csv', set_IV_indicator=self.IV_panel.set_measurement_indicator,
                                              set_CV_indicator=self.CV_panel.set_measurement_indicator, set_TCT_indicator=self.TCT_panel.set_measurement_indicator)

        self.measurement_thread = QThread()
        self.measurement.moveToThread(self.measurement_thread)
        self.measurement.finished.connect(self.measurement_thread.quit)
        self.IV_CV_panel.abort_button.clicked.connect(self.abort_measurement)
        self.measurement_thread.started.connect(self.measurement.execute_scan)
        self.measurement_thread.finished.connect(self.finish_measurement)
        
        self.environment_control.start_temperature_log(measurement_filename=measurement_pre_filename+'_temperature.csv')
        self.IV_CV_panel.abort_button.setEnabled(True)
        self.measurement_thread.start()

    def abort_measurement(self):
        self._measurement_active = False
        self.IV_CV_panel.abort_button.setEnabled(False)

    def measurement_active(self):
        return self._measurement_active

    def finish_measurement(self):
        self.environment_control.stop_temperature_log()
        self.environment_control.set_switchbox(measurement_type=1)
        self.environment_control.set_switchbox(measurement_type=1)
        self.environment_control.set_switchbox(measurement_type=1)
        self.temperature_control_panel.switch_info.setText('Switch Box: TCT')
        self.measurement_thread.deleteLater()
        self._measurement_active = False
        self.IV_CV_panel.abort_button.setEnabled(False)
        self.IV_panel.start_button.setEnabled(True)
        self.CV_panel.start_button.setEnabled(True)
        self.TCT_panel.log_toggle_button.setEnabled(True)

    def toggle_temperature_log(self):
        if not self._measurement_active:
            measurement_pre_filename = self.check_filename(measurement_type='TCT')
            if measurement_pre_filename == '':
                return

            self._measurement_active = True
            self.IV_panel.start_button.setEnabled(False)
            self.CV_panel.start_button.setEnabled(False)
            self.IV_panel.set_measurement_indicator(mode=4)
            self.CV_panel.set_measurement_indicator(mode=4)
            self.environment_control.start_temperature_log(measurement_filename=measurement_pre_filename+'_temperature.csv')
            self.TCT_panel.set_measurement_indicator(mode=1)
            self.TCT_panel.log_toggle_button.setText('Stop Temperature Log')
        else:
            self._measurement_active = False
            self.environment_control.stop_temperature_log()
            self.TCT_panel.log_toggle_button.setText('Start Temperature Log')
            self.TCT_panel.set_measurement_indicator(mode=2)
            self.IV_panel.start_button.setEnabled(True)
            self.CV_panel.start_button.setEnabled(True)
            self.IV_panel.set_measurement_indicator(mode=2)
            self.CV_panel.set_measurement_indicator(mode=2)
    
    def test_stage_movement(self):
        
        self.TCT_panel.laser_control_button.setEnabled(False)
        self.TCT_thread = QThread()
        self.laser = LaserControl()
        self.laser.moveToThread(self.TCT_thread)
        self.laser.finished.connect(self.TCT_thread.quit)
        self.TCT_thread.started.connect(self.laser.test_laser_control)
        self.TCT_thread.finished.connect(self.finish_TCT)

        self.TCT_thread.start()
    
    def finish_TCT(self):
        self.TCT_panel.laser_control_button.setEnabled(True)

    def check_filename(self, measurement_type: str) -> str:
        """
        This method checks if the selected filename is valid and was not already used before.
        If the filename should not be used, an empty string is returned.

        :param measurement_type: string; The measurement type must be "IV_CV" or "TCT".
        :return: string; If the filename is valid, the file path without ".csv" is returned.
            If the filename is not valid, an empty string "" is returned.
        """

        if measurement_type == 'IV_CV':
            measurement_pre_filename = self.measurement_directory+'/'+self.IV_CV_panel.filename_field.text()  # Filename without .csv
        elif measurement_type == 'TCT':
            measurement_pre_filename = self.measurement_directory+'/'+self.TCT_panel.filename_field.text()  # Filename without .csv
        else:
            raise ValueError('The parameter "measurement_type" must be "IV_CV" or "TCT"!')

        if path.isfile(measurement_pre_filename+'.csv') or path.isfile(measurement_pre_filename+'_temperature.csv'):
            folder_confirmation = QMessageBox()
            folder_confirmation.setWindowTitle('Filename Warning')
            folder_confirmation.setText('The selected filename was already used for a measurement! Are you sure you want to use this filename?')
            folder_confirmation.setInformativeText(measurement_pre_filename+'.csv\n' + measurement_pre_filename+'_temperature.csv')
            folder_confirmation.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            folder_confirmation.setDefaultButton(QMessageBox.StandardButton.No)
            ret = folder_confirmation.exec()
            if ret == QMessageBox.StandardButton.No:
                return ''

        if self.IV_CV_panel.filename_field.text() == '':
            filename_error_message = QMessageBox()
            filename_error_message.setWindowTitle('Filename Warning')
            filename_error_message.setText('No filename was selected. Please enter a filename!')
            filename_error_message.setStandardButtons(QMessageBox.StandardButton.Ok)
            filename_error_message.setDefaultButton(QMessageBox.StandardButton.Ok)
            filename_error_message.exec()
            return ''
        
        return measurement_pre_filename
