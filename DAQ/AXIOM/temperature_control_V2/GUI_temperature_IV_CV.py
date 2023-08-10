import sys
sys.path.append('../')
sys.path.append('../devices')
sys.path.append('../utils')
sys.path.append('../tempteratureControl')

from PySide6.QtCore import QSize, QTimer
from PySide6.QtWidgets import QMainWindow, QWidget, QApplication, QStyleFactory, QHBoxLayout, QSizePolicy
from GUI_temperature_IV_CV_settings import TemperatureControl
from GUI_temp_hum_plot import TempHumPlot
from GUI_temperature_IV_CV_display import IV_CV_Display
from GUI_experiment_control import ExperimentControl


measurement_directory = './'


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Temperature IV CV Control')

        self.setMinimumSize(QSize(1400, 750))
        self.resize(QSize(1800, 900))

        temperature_control_widget = TemperatureControl()
        temperature_control_widget.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Preferred)

        self.temperature_monitoring_canvas = TempHumPlot(labels_temp=['Target (PCB) Temperature', 'Chiller Setpoint',
                                                                      'Chiller Temperature (internal)', 'Housing Temperature',
                                                                      'Sensor Box Temperature', 'PCB Temperature', 'Pt1000 Temperature'],
                                                         labels_hum=['Housing Humidity', 'Sensor Box Humidity'],
                                                         line_colors_temp=['green', 'black', 'cyan', 'red', 'blue', 'orange', 'purple'],
                                                         line_colors_hum=['red', 'blue'])
        self.temperature_monitoring_canvas.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        self.IV_CV_display_widget = IV_CV_Display(self.start_IV_measurement)
        self.IV_CV_display_widget.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        main_widget = QWidget()
        layout = QHBoxLayout()
        layout.setContentsMargins(30, -1, 30, -1)
        layout.setSpacing(40)
        layout.addWidget(temperature_control_widget)
        layout.addWidget(self.temperature_monitoring_canvas)
        layout.addWidget(self.IV_CV_display_widget)
        main_widget.setLayout(layout)

        self.setCentralWidget(main_widget)
        self.setContentsMargins(0, 0, 0, 0)

        self.experiment_control = ExperimentControl(temp_monitoring_canvas=self.temperature_monitoring_canvas,
                                                    measurement_directory=measurement_directory)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.experiment_control.main_loop)
        self.timer.start(2000)


    def start_IV_measurement(self):
        self.IV_CV_display_widget.IV_button.setText('is started...')


if __name__ == '__main__':
    app = QApplication()
    app.setStyle(QStyleFactory.create('Fusion'))
    window = MainWindow()
    window.show()

    try:
        app.exec()
    except BaseException as error:
        window.experiment_control.close_all()
        raise error

    window.experiment_control.close_all()
