# === This GUI has to be started by executing the file ../start_GUI.py === #

from os import path
from PySide6.QtCore import QSize, QTimer, QThread
from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QSizePolicy, QFileDialog
from .GUI_temperature_control_panel import TemperatureControlPanel
from .GUI_temp_hum_plot import TempHumPlot
from .GUI_IV_CV_panel import IV_CV_Panel
from .environment_control import EnvironmentControl
from .measurement_sequence_CV import CV_Measurement


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.measurement_directory = path.abspath('./')

        self.setWindowTitle('Temperature IV CV Control')

        self.setMinimumSize(QSize(1400, 750))
        self.resize(QSize(1800, 900))

        self.temperature_control_panel = TemperatureControlPanel(self.start_chiller, self.stop_chiller,
                                                                 self.get_measurement_directory, self.select_measurement_directory)
        self.temperature_control_panel.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Preferred)

        temperature_monitoring_canvas = TempHumPlot(labels_temp=['Target (PCB) Temperature', 'Chiller Setpoint',
                                                                 'Chiller Temperature (internal)', 'Housing Temperature',
                                                                 'Sensor Box Temperature', 'PCB Temperature', 'Pt1000 Temperature'],
                                                    labels_hum=['Housing Humidity', 'Sensor Box Humidity'],
                                                    line_colors_temp=['green', 'black', 'cyan', 'red', 'blue', 'orange', 'purple'],
                                                    line_colors_hum=['red', 'blue'])
        temperature_monitoring_canvas.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        self.IV_CV_panel = IV_CV_Panel(start_measurement_thread=self.start_measurement_thread)
        self.IV_CV_panel.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        main_widget = QWidget()
        layout = QHBoxLayout()
        layout.setContentsMargins(30, -1, 30, -1)
        layout.setSpacing(40)
        layout.addWidget(self.temperature_control_panel)
        layout.addWidget(temperature_monitoring_canvas)
        layout.addWidget(self.IV_CV_panel)
        main_widget.setLayout(layout)

        self.setCentralWidget(main_widget)
        self.setContentsMargins(0, 0, 0, 0)

        # self.temperature_thread = QThread()
        self.environment_control = EnvironmentControl(temp_monitoring_canvas=temperature_monitoring_canvas)
        self.start_temperature_timer()
        # self.environment_control.moveToThread(self.temperature_thread)
        # self.temperature_thread.started.connect(self.environment_control.start_temperature_timer)
        # self.temperature_thread.start()

        self.timer = None
        self.measurement_thread = None
        self.measurement = None
        self._measurement_active = True
    
    def start_temperature_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.environment_control.main_loop)
        self.timer.start(2000)      # If the update frequency is changed, also the PID parameters have to be rescaled.

    def get_measurement_directory(self):
        return self.measurement_directory

    def select_measurement_directory(self):
        directory_selection = QFileDialog.getExistingDirectory(parent=self, caption='Select the measurement directory',
                                                               dir=self.measurement_directory, options=QFileDialog.Option.ShowDirsOnly)
        if directory_selection:
            self.measurement_directory = directory_selection
            self.temperature_control_panel.current_directory.setText(directory_selection)

    def start_chiller(self):
        self.environment_control.chiller.turn_on_off(mode='on')

    def stop_chiller(self):
        self.environment_control.chiller.turn_on_off(mode='off')

    def start_measurement_thread(self, measurement_type: str = 'IV'):
        if measurement_type not in ['IV', 'CV']:
            raise ValueError('The measurement type must be "IV" or "CV"!')

        if measurement_type == 'IV':
            self.IV_CV_panel = self.IV_panel
        elif measurement_type == 'CV':
            self.IV_CV_panel = self.CV_panel

        self._measurement_active = True
        self.IV_CV_panel.CV_button.setEnabled(False)
        self.measurement_thread = QThread()
        self.measurement = CV_Measurement(self.IV_CV_panel.results_canvas, self.IV_CV_panel.voltage_ramp_start.value(),
                                          self.IV_CV_panel.voltage_ramp_stop.value(), self.IV_CV_panel.voltage_ramp_step.value(),
                                          self.IV_CV_panel.display_current_voltage, self.environment_control.set_switchbox,
                                          self.get_measurement_directory, self.measurement_active)
        self.measurement.moveToThread(self.measurement_thread)
        self.measurement.finished.connect(self.measurement_thread.quit)
        self.IV_CV_panel.CV_abort_button.clicked.connect(self.abort_measurement)
        self.measurement_thread.started.connect(self.measurement.execute_CV_scan)
        self.measurement_thread.finished.connect(self.finish_measurement)
        
        self.environment_control.start_temperature_log(self.measurement_directory)
        self.measurement_thread.start()

    def abort_measurement(self):
        self._measurement_active = False

    def measurement_active(self):
        return self._measurement_active

    def finish_measurement(self):
        self.environment_control.stop_temperature_log()
        self.environment_control.set_switchbox(measurement_type=1)
        self.measurement_thread.deleteLater()
        self.IV_CV_panel.CV_button.setEnabled(True)
