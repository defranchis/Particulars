from datetime import datetime
import csv
from os import path

from ..temperature_control import temperature_config
from ..temperature_control.chiller_cc_505 import Chiller_CC_505
from ..temperature_control.Pt1000 import Pt1000
from ..temperature_control.peltier_elements import PeltierElements
from ..temperature_control.arduino_control import ArduinoControl


class EnvironmentControl:
    def __init__(self, temp_monitoring_canvas):
        self.temp_monitoring_canvas = temp_monitoring_canvas
        self.log_file = None
        self.log_writer = None

        # === Read or create config file === #
        temp_config = temperature_config.initialize(config_directory=path.abspath('./'))

        # === Initialize connections to devices === #
        self.chiller = Chiller_CC_505(port='COM6')
        self.pt1000 = Pt1000(address=16)
        self.arduino = ArduinoControl(port='COM7')
        self.peltier = PeltierElements(measurement_config=temp_config, debug_mode=False)

    def main_loop(self):
        # === Reload current measurment configuration === #
        measure_config = temperature_config.read(config_directory=path.abspath('./'))

        # === Read out current temperatures === #
        temp_chiller_intern = self.chiller.read_internal_temperature()
        setpoint_chiller = self.chiller.read_setpoint()
        temp_Pt1000 = self.pt1000.read_temperature()
        temp_pcb, temp_air_1, temp_air_2, humidity_1, humidity_2 = self.arduino.read_temp_and_hum()
        target_temperature = measure_config['target_temperature']

        # === Write values to log file === #
        if self.log_writer:
            self.log_writer.writerow([datetime.now().strftime('%H:%M:%S')] + ['{:.2f}'.format(value) for value in [target_temperature, setpoint_chiller,
                                                                              temp_chiller_intern, temp_air_1, temp_air_2, temp_pcb, temp_Pt1000, humidity_1, humidity_2]])

        # === Update the live plot === #
        self.temp_monitoring_canvas.update_graph(new_temperatures=[target_temperature, setpoint_chiller,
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
        if temp_chiller_intern < measure_config['max_peltier_chiller_temp'] and temp_pcb < measure_config['max_peltier_PCB_temp'] and measure_config['voltage_output_on']:
            self.peltier.turn_on_off(mode='on')
            self.peltier.apply_PID_control(current_temp=temp_pcb, measurement_config=measure_config)
        else:
            self.peltier.turn_on_off(mode='off')

    def start_temperature_log(self, measurement_directory):
        # === Create log file === #
        self.log_file = open(measurement_directory + '/temperature_log.csv', 'a', newline='')
        self.log_writer = csv.writer(self.log_file, delimiter=';')
        self.log_writer.writerow(['time (' + datetime.now().strftime('%d.%m.%Y') + ')', 'target (PCB) temperature', 'chiller setpoint',
                                  'chiller temperature (internal)', 'housing temperature', 'sensor box temperature', 'PCB temperature',
                                  'Pt1000 temperature', 'housing humidity', 'sensor box humidity'])

    def stop_temperature_log(self):
        self.log_file.close()
        self.log_file = None
        self.log_writer = None

    def close_all(self):
        self.peltier.turn_on_off(mode='off')
        self.arduino.close()
        self.chiller.close()
