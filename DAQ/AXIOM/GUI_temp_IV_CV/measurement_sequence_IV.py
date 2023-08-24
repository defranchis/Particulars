from time import sleep
import numpy as np
from datetime import datetime
import csv
from PySide6.QtCore import QObject, Signal

from devices.ke2410 import ke2410  # power supply
from devices.ke6487 import ke6487  # picoammeter and votlage source for IV bias of -10 V


class IV_Measurement(QObject):

    finished = Signal()

    def __init__(self, plot_canvas, voltage_start, voltage_stop, voltage_step,
                 set_switchbox, get_measurement_directory, measurement_active):
        super().__init__()

        self.get_measurement_directory = get_measurement_directory
        self.measurement_active = measurement_active

        self.plot_canvas = plot_canvas
        self.voltage_start = voltage_start
        self.voltage_stop = voltage_stop
        self.voltage_step = voltage_step

        self.log_file = None
        self.log_writer = None

        ## Set switchbox to the correct channel
        set_switchbox(measurement_type=3)

        ## KEITHLEY settings
        keithley2410_address = 4  # in the SSD lab gpib address of the power supply that does the IV scan

        self.lim_cur_ke2410 = 50e-6  # compliance in [A]
        self.lim_cur_ke6487 = 50e-6  # compliance in [A] for the GCD, this should be 10 nA

        self.voltage_step = abs(self.voltage_step)
        if self.voltage_stop-self.voltage_start < 0:
            self.voltage_step = -self.voltage_step
        self.volt_list_IV = range(self.voltage_start, self.voltage_stop-1, self.voltage_step)
        self.currents_IV = []

        self.nSampling_IV = 20

        self.delay_vol_IV = 15.0  # delay between setting voltage and executing measurement in [s]

        ## initialize the devices
        self.keithley2410 = ke2410(keithley2410_address)

        ## Set up volt meter
        keithley6487_address = 22
        self.keithley6487 = ke6487(keithley6487_address)

    def reset_power_supplies(self):
        """ Reset power supply for IV measurement """

        self.keithley2410.ramp_down()
        self.keithley2410.set_output_off()
        self.keithley2410.reset()
        self.keithley2410.set_source('voltage')
        self.keithley2410.set_sense('current')
        self.keithley2410.set_current_limit(self.lim_cur_ke2410)
        self.keithley2410.set_voltage(0)
        self.keithley2410.set_terminal('front')
        # MARC keithley2410.set_interlock_on()
        self.keithley2410.set_output_off()
        sleep(1)

        # self.keithley6487.ramp_down()
        self.keithley6487.reset()
        self.keithley6487.setup_ammeter()
        self.keithley6487.set_nplc(2)
        self.keithley6487.set_range(self.lim_cur_ke6487)

    def execute_scan(self):
        self.plot_canvas.clear_graph()
        self.start_measurement_log(measurement_directory=self.get_measurement_directory())
        self.reset_power_supplies()

        try:
            ## starting the measurements
            self.keithley2410.set_output_on()

            ## Check settings
            ke6487_lim_vol = -999.  # self.keithley6487.check_voltage_limit()
            ke6487_lim_cur = self.lim_cur_ke6487  ## hopefully keithley6487.check_current_limit() #self.keithley6487.check_current_limit()

            ## Check settings
            ke2410_lim_vol = self.keithley2410.check_voltage_limit()
            ke2410_lim_cur = self.keithley2410.check_current_limit()

            ## Loop over voltages
            for iv, v in enumerate(self.volt_list_IV):
                if not self.measurement_active():
                    break

                self.keithley2410.ramp_voltage(v)
                sleep(self.delay_vol_IV)

                cur_tot = self.keithley2410.read_current()
                vol = self.keithley2410.read_voltage()

                measurements = np.array([self.keithley6487.read_current() for _ in range(self.nSampling_IV)])
                means = np.mean(measurements, axis=0)
                errors = np.std(measurements, axis=0) / np.sqrt(self.nSampling_IV)

                i = means
                di = errors

                if i > self.lim_cur_ke6487:
                    self.reset_power_supplies()
                    break

                # === Write values to log file === #
                if self.log_writer:
                    self.log_writer.writerow([datetime.now().strftime('%H:%M:%S')] + [v, vol, i, di, cur_tot])

                # === Update the live plot === #
                self.plot_canvas.update_graph(new_voltage=vol, new_data=i, voltage_range=(self.voltage_start, self.voltage_stop))

        except BaseException as err:
            print(repr(err))

        ## Close connections
        self.reset_power_supplies()
        self.stop_measurement_log()
        self.finished.emit()

    def start_measurement_log(self, measurement_directory):
        # === Create log file === #
        self.log_file = open(measurement_directory + '/IV_log.csv', 'a', newline='', encoding='utf-8')
        self.log_writer = csv.writer(self.log_file, delimiter=';')
        self.log_writer.writerow(['time (' + datetime.now().strftime('%d.%m.%Y') + ')', 'set voltage (V)', 'real voltage (V)', 'current (A)',
                                  'delta current', 'input current (A)'])

    def stop_measurement_log(self):
        self.log_file.close()
        self.log_file = None
        self.log_writer = None
