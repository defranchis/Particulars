from time import sleep
import csv
from datetime import datetime
import sys

sys.path.append('../')
sys.path.append('../devices')
sys.path.append('../old_code/utils')

import temperature_config
from live_plot_dual import LivePlotDual
from chiller_cc_505 import Chiller_CC_505
from Pt1000 import Pt1000
from peltier_elements import PeltierElements
from arduino_control import ArduinoControl


measurement_directory = './'


if __name__ == '__main__':
    # === Read or create config file === #
    measure_config = temperature_config.initialize(config_directory=measurement_directory)
    active_measure_type = None

    # === Initialize connections to devices === #
    chiller = Chiller_CC_505(port='COM6')
    pt1000 = Pt1000(address=16)
    arduino = ArduinoControl(port='COM7')
    peltier = PeltierElements(measurement_config=measure_config, debug_mode=True)

    # === Turn on the chiller === #
    chiller.turn_on_off(mode='on')

    # === Start the live plotting === #
    live_plot = LivePlotDual(labels_temp=['Target (PCB) Temperature', 'Chiller Setpoint', 'Chiller Temperature (internal)',
                                          'Housing Temperature', 'Sensor Box Temperature', 'PCB Temperature', 'Pt1000 Temperature'],
                             labels_hum=['Housing Humidity', 'Sensor Box Humidity'],
                             line_colors_temp=['green', 'black', 'cyan', 'red', 'blue', 'orange', 'purple'],
                             line_colors_hum=['red', 'blue'])

    # === Create log file === #
    log_file = open(measurement_directory+'/temperature_log.csv', 'w', newline='', encoding='utf-8')
    log_writer = csv.writer(log_file, delimiter=';')
    log_writer.writerow(['time ('+datetime.now().strftime('%d.%m.%Y')+')', 'target (PCB) temperature', 'chiller setpoint',
                         'chiller temperature (internal)', 'housing temperature', 'sensor box temperature', 'PCB temperature',
                         'Pt1000 temperature', 'housing humidity', 'sensor box humidity'])

    try:
        while True:
            # === Reload current measurment configuration === #
            measure_config = temperature_config.read(config_directory=measurement_directory)

            # === Read out current temperatures === #
            temp_chiller_intern = chiller.read_internal_temperature()
            setpoint_chiller = chiller.read_setpoint()
            temp_Pt1000 = pt1000.read_temperature()
            temp_pcb, temp_air_1, temp_air_2, humidity_1, humidity_2 = arduino.read_temp_and_hum()
            target_temperature = measure_config['target_temperature']

            # === Write values to log file === #
            log_writer.writerow([datetime.now().strftime('%H:%M:%S')] + ['{:.2f}'.format(value) for value in [target_temperature, setpoint_chiller,
                                                                         temp_chiller_intern, temp_air_1, temp_air_2,  temp_pcb, temp_Pt1000, humidity_1, humidity_2]])

            # === Update the live plot === #
            live_plot.update(new_temperatures=[target_temperature, setpoint_chiller, temp_chiller_intern,
                                               temp_air_1, temp_air_2, temp_pcb, temp_Pt1000],
                             new_humidities=[humidity_1, humidity_2])

            # === Check setpoint of the chiller === #
            new_setpoint = measure_config['chiller_setpoint']
            if abs(new_setpoint - setpoint_chiller) > 0.05:
                chiller.set_point(setpoint_temperature=new_setpoint)
            
            # === Check if measurement type is changed === #
            if not (active_measure_type is not None and measure_config['measurement_type'] == active_measure_type):
                arduino.switch_measurement_type(measurement_type=measure_config['measurement_type'])
                active_measure_type = measure_config['measurement_type']


            # === Check if the temperature is safe to operate the Peltier elements and perform PID on them === #
            if temp_chiller_intern < measure_config['max_peltier_chiller_temp'] and temp_pcb < measure_config['max_peltier_PCB_temp'] and measure_config['voltage_output_on']:
                peltier.turn_on_off(mode='on')
                peltier.apply_PID_control(current_temp=temp_pcb, measurement_config=measure_config)
            else:
                peltier.turn_on_off(mode='off')

            sleep(0.8)

    except BaseException as error:
        peltier.turn_on_off(mode='off')
        log_file.close()
        arduino.close()
        chiller.close()
        raise error
