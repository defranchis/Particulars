from time import sleep
import csv
from datetime import datetime
import sys

sys.path.append('../')
sys.path.append('../devices')
sys.path.append('../utils')

import measurement_config
from live_plot_dual import LivePlotDual
from chiller_cc_505 import Chiller_CC_505
from Pt1000 import Pt1000
from peltier_elements import PeltierElements
from temperature_sensor_arduino import ArduinoSensors


measurement_directory = './'


if __name__ == '__main__':
    # === Read or create config file === #
    measure_config = measurement_config.initialize(measurement_directory=measurement_directory)

    # === Initialize connections to devices === #
    chiller = Chiller_CC_505(port='COM6')
    Pt1000 = Pt1000(address=16)
    arduino_sensors = ArduinoSensors(port='COM7')
    peltier = PeltierElements(measurement_config=measure_config)

    # === Turn on the chiller === #
    chiller.turn_on_off(mode='on')

    # === Start the live plotting === #
    live_plot = LivePlotDual(labels_temp=['Chiller Setpoint', 'Chiller Temperature (internal)', 'Housing Temperature',
                                          'Probe Box Temperature', 'Pt1000 Temperature', 'PCB Temperature'],
                             labels_hum=['Housing Humidity', 'Probe Box Humidity'],
                             line_colors_temp=['green', 'cyan', 'red', 'blue', 'purple', 'orange'],
                             line_colors_hum=['red', 'blue'])

    # === Create log file === #
    log_file = open(measurement_directory+'/temperature_log.csv', 'w', newline='')
    log_writer = csv.writer(log_file, delimiter=';')
    log_writer.writerow(['time ('+datetime.now().strftime('%d.%m.%Y')+')', 'chiller setpoint', 'chiller temperature (internal)',
                         'housing temperature', 'probe box temperature', 'Pt1000 temperature',
                         'PCB temperature', 'housing humidity', 'probe box humidity'])

    try:
        temp_pcb_old = None
        while True:
            # === Reload current measurment configuration === #
            measure_config = measurement_config.read(measurement_directory=measurement_directory)

            # === Read out current temperatures === #
            temp_chiller_intern = chiller.read_internal_temperature()
            setpoint_chiller = chiller.read_setpoint()
            temp_Pt1000 = Pt1000.read_temperature()
            temp_pcb, temp_air_1, temp_air_2, humidity_1, humidity_2 = arduino_sensors.read()

            if temp_pcb_old and abs(temp_pcb - temp_pcb_old) > 20:
                temp_pcb = temp_pcb_old
            temp_pcb_old = temp_pcb

            # === Write values to log file === #
            log_writer.writerow([datetime.now().strftime('%H:%M:%S')] + ['{:.2f}'.format(value) for value in [setpoint_chiller, temp_chiller_intern,
                                                                         temp_air_1, temp_air_2, temp_Pt1000, temp_pcb, humidity_1, humidity_2]])

            # === Update the live plot === #
            live_plot.update(new_temperatures=[setpoint_chiller, temp_chiller_intern, temp_Pt1000,
                                               temp_pcb, temp_air_1, temp_air_2],
                             new_humidities=[humidity_1, humidity_2])

            # === Check setpoint of the chiller === #
            new_setpoint = measure_config['chiller_setpoint']
            if abs(new_setpoint - setpoint_chiller) > 0.05:
                chiller.set_point(setpoint_temperature=new_setpoint)

            # === Check if the temperature is safe to operate the Peltier elements and perform PID on them === #
            if temp_chiller_intern < measure_config['max_peltier_operating_temp'] and measure_config['voltage_output_on']:
                peltier.turn_on_off(mode='on')
                peltier.apply_PID_control(current_temp=temp_pcb, measurement_config=measure_config)
            else:
                peltier.turn_on_off(mode='off')

            sleep(0.5)

    except:
        peltier.turn_on_off(mode='off')
        log_file.close()
