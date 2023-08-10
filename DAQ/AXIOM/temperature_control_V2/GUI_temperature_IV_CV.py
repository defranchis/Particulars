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

import measurement_config
from chiller_cc_505 import Chiller_CC_505
from Pt1000 import Pt1000
from peltier_elements import PeltierElements
from arduino_control import ArduinoControl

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

        IV_CV_display_widget = IV_CV_Display()
        IV_CV_display_widget.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        main_widget = QWidget()
        layout = QHBoxLayout()
        layout.setContentsMargins(30, -1, 30, -1)
        layout.setSpacing(40)
        layout.addWidget(temperature_control_widget)
        layout.addWidget(self.temperature_monitoring_canvas)
        layout.addWidget(IV_CV_display_widget)
        main_widget.setLayout(layout)

        self.setCentralWidget(main_widget)
        self.setContentsMargins(0, 0, 0, 0)


        # === Read or create config file === #
        measure_config = measurement_config.initialize(measurement_directory=measurement_directory)

        # === Initialize connections to devices === #
        self.chiller = Chiller_CC_505(port='COM6')
        self.pt1000 = Pt1000(address=16)
        self.arduino = ArduinoControl(port='COM7')
        self.peltier = PeltierElements(measurement_config=measure_config, debug_mode=False)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.main_loop)
        self.timer.start(2000)

    def main_loop(self):
        # === Reload current measurment configuration === #
        measure_config = measurement_config.read(measurement_directory=measurement_directory)

        # === Read out current temperatures === #
        temp_chiller_intern = self.chiller.read_internal_temperature()
        setpoint_chiller = self.chiller.read_setpoint()
        temp_Pt1000 = self.pt1000.read_temperature()
        temp_pcb, temp_air_1, temp_air_2, humidity_1, humidity_2 = self.arduino.read_temp_and_hum()
        target_temperature = measure_config['target_temperature']

        # === Write values to log file === #
        # log_writer.writerow([datetime.now().strftime('%H:%M:%S')] + ['{:.2f}'.format(value) for value in [target_temperature, setpoint_chiller,
        #                                                                                                   temp_chiller_intern, temp_air_1, temp_air_2, temp_pcb, temp_Pt1000, humidity_1, humidity_2]])

        # === Update the live plot === #
        self.temperature_monitoring_canvas.update_graph(new_temperatures=[target_temperature, setpoint_chiller,
                                                                          temp_chiller_intern, temp_air_1, temp_air_2,
                                                                          temp_pcb, temp_Pt1000],
                                                        new_humidities=[humidity_1, humidity_2])

        # === Check setpoint of the chiller === #
        new_setpoint = measure_config['chiller_setpoint']
        if abs(new_setpoint - setpoint_chiller) > 0.05:
            self.chiller.set_point(setpoint_temperature=new_setpoint)

        # === Check if measurement type is changed === #
        # if not (active_measure_type is not None and measure_config['measurement_type'] == active_measure_type):
        #     arduino.switch_measurement_type(measurement_type=measure_config['measurement_type'])
        #     active_measure_type = measure_config['measurement_type']

        # === Check if the temperature is safe to operate the Peltier elements and perform PID on them === #
        # if temp_chiller_intern < measure_config['max_peltier_chiller_temp'] and temp_pcb < measure_config['max_peltier_PCB_temp'] and measure_config['voltage_output_on']:
        #     peltier.turn_on_off(mode='on')
        #     peltier.apply_PID_control(current_temp=temp_pcb, measurement_config=measure_config)
        # else:
        #     peltier.turn_on_off(mode='off')


if __name__ == '__main__':
    app = QApplication()
    app.setStyle(QStyleFactory.create('Fusion'))
    window = MainWindow()
    window.show()
    app.exec()
