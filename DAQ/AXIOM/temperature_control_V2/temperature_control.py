import matplotlib.pyplot as plt

import measurement_config
from live_plot import LivePlot
from chiller_cc_505 import Chiller_CC_505
from Pt1000 import Pt1000
from peltier_elements import PeltierElements

# ToDo: Add logging functionality


measurement_directory = './'


if __name__ == '__main__':
    # === Read or create config file === #
    measure_config = measurement_config.initialize(measurement_directory=measurement_directory)

    # === Initialize connections to devices === #
    chiller = Chiller_CC_505(port='COM6')
    Pt1000 = Pt1000(address=16)
    peltier = PeltierElements(measurement_config=measure_config)

    # === Turn on the chiller === #
    chiller.turn_on_off(mode='on')

    # === Start the live plotting === #
    live_plot = LivePlot(labels=['Chiller Setpoint', 'Chiller Temperature (internal)', 'Pt1000 Temperature', 'PCB Temperature'])

    try:
        while True:
            # === Reload current measurment configuration === #
            measure_config = measurement_config.read(measurement_directory=measurement_directory)

            # === Read out current temperatures === #
            temp_chiller_intern = chiller.read_internal_temperature()
            setpoint_chiller = chiller.read_setpoint()
            temp_Pt1000 = Pt1000.read_temperature()
            temp_pcb = peltier.read_temperature()

            # === Update the live plot === #
            live_plot.update(new_temperatures=[setpoint_chiller, temp_chiller_intern, temp_Pt1000, temp_pcb])

            # === Check setpoint of the chiller and if the temperature is safe to operate the Peltier elements === #
            new_setpoint = measure_config['chiller_setpoint']
            if abs(new_setpoint - setpoint_chiller) > 0.05:
                if new_setpoint < measure_config['max_peltier_operating_temp']:
                    peltier.turn_on_off(mode='on')
                else:
                    peltier.turn_on_off(mode='off')
                chiller.set_point(setpoint_temperature=new_setpoint)

            # === Perform PID on the Peltier elements === #
            if peltier.is_active:
                peltier.apply_PID_control()

            plt.pause(1)  # The timer for the loop must be taken from matplotlib for the GUI event loop to work properly

    except KeyboardInterrupt:
        peltier.turn_on_off(mode='off')
