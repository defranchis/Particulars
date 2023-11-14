from time import sleep
import numpy as np
from datetime import datetime
import csv
from PySide6.QtCore import QObject, Signal

from devices.ke2410 import ke2410  # power supply
from devices.hp4980 import hp4980  # switch
from .correct_cv import lcr_series_equ, lcr_parallel_equ


class CV_Measurement(QObject):

    finished = Signal()

    def __init__(self, plot_canvas, voltage_start, voltage_stop, voltage_step, compliance, measure_delay, sample_number, ramping_speed,
                 lcr_voltage, lcr_frequency, set_switchbox, measurement_active, measurement_filename, set_IV_indicator, set_CV_indicator, set_TCT_indicator):
        super().__init__()

        self.measurement_filename = measurement_filename
        self.measurement_active = measurement_active
        self.set_IV_indicator = set_IV_indicator
        self.set_CV_indicator = set_CV_indicator
        self.set_TCT_indicator = set_TCT_indicator

        self.plot_canvas = plot_canvas
        self.voltage_start = voltage_start
        self.voltage_stop = voltage_stop
        self.voltage_step = voltage_step

        self.set_CV_indicator(mode=1)
        self.set_IV_indicator(mode=4)
        self.set_TCT_indicator(mode=4)

        self.log_file = None
        self.log_writer = None

        ## Set switchbox to the correct channel
        set_switchbox(measurement_type=2)
        set_switchbox(measurement_type=2)
        set_switchbox(measurement_type=2)

        ## KEITHLEY settings
        ke2410_address = 4  # in the SSD lab gpib address of the power supply that does the CV scan

        ## LCR meter settings
        lcr_meter_address = 17  # in the SSD lab this is 9
        self.lcr_freq = lcr_frequency * 1000     # Frequency in [Hz]
        self.lim_cur_ke2410 = compliance * 1e-6  # compliance in [A]
        self.perc_compliance = 0.95 # seeing as the measurement will never actually reach compliance, we set a percentage of the compliance to stop the measurement when it gets close

        self.voltage_step = abs(self.voltage_step)
        if self.voltage_stop < self.voltage_start:
            self.voltage_step = -self.voltage_step
        include_value = -1 if self.voltage_step < 0 else 1
        if self.voltage_step != 0:
            self.volt_list_CV = range(self.voltage_start, self.voltage_stop+include_value, self.voltage_step)
        else:
            self.volt_list_CV = [0]*10

        self.nSampling_CV = sample_number
        self.delay_vol_CV = measure_delay  # delay between setting voltage and executing measurement in [s]
        self.ramping_speed = ramping_speed

        ## initialize the devices
        self.keithley2410 = ke2410(ke2410_address)

        ## Set up lcr meter
        self.lcr_meter = hp4980(lcr_meter_address)
        self.lcr_meter.reset()
        self.lcr_meter.set_voltage(lcr_voltage)      # ac voltage amplitude in [V]
        self.lcr_meter.set_frequency(self.lcr_freq)  # ac voltage frequency in [Hz]
        self.lcr_meter.set_mode('RX')

    def reset_power_supplies(self):
        """ Reset power supply for CV measurement """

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

    def execute_scan(self):
        self.plot_canvas.clear_graph()
        self.start_measurement_log(measurement_filename=self.measurement_filename)
        self.reset_power_supplies()

        try:
            ## starting the measurements
            self.keithley2410.set_output_on()

            ## Check settings
            # lim_vol = self.keithley2410.check_voltage_limit()
            # lim_cur = self.keithley2410.check_current_limit()
            # lcr_vol = float(self.lcr_meter.check_voltage())
            # lcr_freq = float(self.lcr_meter.check_frequency())

            ## Loop over voltages
            for iv, v in enumerate(self.volt_list_CV):
                if not self.measurement_active():
                    break

                self.keithley2410.ramp_voltage(v, ramping_step=self.ramping_speed, time_interval=1)
                sleep(self.delay_vol_CV)

                cur_tot = self.keithley2410.read_current()
                if cur_tot > self.perc_compliance * self.lim_cur_ke2410:
                    break

                vol = self.keithley2410.read_voltage()

                measurements = np.array([self.lcr_meter.execute_measurement() for _ in range(self.nSampling_CV)])
                means = np.mean(measurements, axis=0)
                errors = np.std(measurements, axis=0) / np.sqrt(self.nSampling_CV)

                r, x = means
                dr, dx = errors
                z = np.sqrt(r ** 2 + x ** 2)
                phi = np.arctan(x / r)
                r_s, c_s, l_s, D = lcr_series_equ(self.lcr_freq, z, phi)
                r_p, c_p, l_p, D = lcr_parallel_equ(self.lcr_freq, z, phi)

                one_over_c_s2 = 1 / c_s**2

                # === Write values to log file === #
                if self.log_writer:
                    self.log_writer.writerow([datetime.now().strftime('%H:%M:%S')] + [v, vol, c_s, one_over_c_s2, c_p, self.lcr_freq, r, dr, x, dx, cur_tot])

                # === Update the live plot === #
                self.plot_canvas.update_graph(new_voltage=vol, new_data=one_over_c_s2, voltage_range=(self.voltage_start, self.voltage_stop))

        except BaseException as err:
            print(repr(err))

        self.set_CV_indicator(mode=3)
        ## Close connections
        self.reset_power_supplies()
        self.stop_measurement_log()

        self.set_CV_indicator(mode=2)
        self.set_IV_indicator(mode=2)
        self.set_TCT_indicator(mode=2)
        self.finished.emit()

    def start_measurement_log(self, measurement_filename):
        # === Create log file === #
        self.log_file = open(measurement_filename, 'a', newline='', encoding='utf-8')
        self.log_writer = csv.writer(self.log_file, delimiter=';')
        self.log_writer.writerow(['time (' + datetime.now().strftime('%d.%m.%Y') + ')', 'set voltage (V)', 'real voltage (V)', 'serial capacitance',
                                  '1/serial capacitance^2', 'parallel capacitance', 'LCR frequency (Hz)', 'r', 'delta r', 'x', 'delta x',  'sample current'])

    def stop_measurement_log(self):
        self.log_file.close()
        self.log_file = None
        self.log_writer = None
