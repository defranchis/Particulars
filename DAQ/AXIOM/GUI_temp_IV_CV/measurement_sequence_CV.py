import math, time
import numpy as np
# from DAQ.AXIOM.measurements.measurement import measurement

from DAQ.AXIOM.devices.ke2410 import ke2410  # power supply
# from devices.ke6487 import ke6487  # picoammeter and votlage source for IV bias of -10 V
# from devices.ke7001 import ke7001  # switch
from DAQ.AXIOM.devices.hp4980 import hp4980  # switch

from DAQ.AXIOM.utils.correct_cv import lcr_series_equ, lcr_parallel_equ


class testMD_simple_CV:
    """Measurement of a dummy C-V curve. """

    def __init__(self, plot_canvas, voltage_start, voltage_stop, voltage_step):
        self.plot_canvas = plot_canvas

        ## KEITHLEY settings
        self.keithley2410_address = 4  # in the SSD lab gpib address of the power supply that does the IV scan

        ## LCR meter settings
        self.lcr_meter_address = 17  # in the SSD lab this is 9
        self.lcr_vol = 0.5  # ac voltage amplitude in [mV]
        self.lcr_freq = 2000  # ac voltage frequency in [Hz]
        self.cv_res = 1e6  # cv parallel resistor in [Ohm]

        self.lim_cur_ke2410 = 50e-6  # compliance in [A]
        self.lim_vol = 10  # compliance in [V]

        self.volt_list_cv = [i for i in range(voltage_start, voltage_stop, voltage_step)]
        self.currents_cv = [0 for _ in self.volt_list_cv]

        self.nSampling_CV = 5

        self.delay_vol_cv = 15  # delay between setting voltage and executing measurement in [s]

        ## initialize the devices
        self.keithley2410 = ke2410(self.keithley2410_address)

        ## Set up lcr meter
        self.lcr_meter = hp4980(self.lcr_meter_address)
        self.lcr_meter.reset()
        self.lcr_meter.set_voltage(self.lcr_vol)
        self.lcr_meter.set_frequency(self.lcr_freq)
        self.lcr_meter.set_mode('RX')

        # self.reset_power_supplies()

    def reset_power_supplies(self):

        ## Reset power supply for CV measurement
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
        time.sleep(1)

    def doCVScan(self, ax, name=''):  ## don't really know how best to do this ... to be tested on the setup

        self.keithley2410.set_output_on()

        ## Check settings
        lim_vol = self.keithley2410.check_voltage_limit()
        lim_cur = self.keithley2410.check_current_limit()
        lcr_vol = float(self.lcr_meter.check_voltage())
        lcr_freq = float(self.lcr_meter.check_frequency())

        ## Prepare
        out = []

        try:

            ## Loop over voltages
            for iv, v in enumerate(self.volt_list_cv):
                self.keithley2410.ramp_voltage(v)
                time.sleep(self.delay_vol_cv)

                cur_tot = sum([self.keithley2410.read_current() for i in range(10)]) / 10.
                vol = self.keithley2410.read_voltage()

                measurements = np.array([self.lcr_meter.execute_measurement() for _ in range(self.nSampling_CV)])
                means = np.mean(measurements, axis=0)
                errs = np.std(measurements, axis=0) / math.sqrt(self.nSampling_CV)

                r, x = means
                dr, dx = errs

                z = np.sqrt(r ** 2 + x ** 2)
                phi = np.arctan(x / r)
                r_s, c_s, l_s, D = lcr_series_equ(self.lcr_freq, z, phi)
                r_p, c_p, l_p, D = lcr_parallel_equ(self.lcr_freq, z, phi)

                line = [v, vol, self.lcr_freq, r, dr, x, dx, c_s, c_p, cur_tot]
                out.append(line)

        except BaseException as e:  # KeyboardInterrupt:
            pass

        return out

    def execute(self):

        ## reset all the stuff first
        ## =========================================
        self.reset_power_supplies()

        plots = {}

        ## starting the measurements
        # plots_cv_diode = self.doCVScan([ax0, ax1, ax2], name='Diode')
        # plots["cv_diode"] = plots_cv_diode

        ## Close connections
        self.reset_power_supplies()


def measurement_sequence(results_canvas, voltage_start, voltage_stop, voltage_step):
    msr = testMD_simple_CV(plot_canvas=results_canvas, voltage_start=voltage_start,
                           voltage_stop=voltage_stop, voltage_step=voltage_step)
    msr.execute()
