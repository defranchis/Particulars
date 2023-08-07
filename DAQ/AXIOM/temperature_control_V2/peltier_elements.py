from time import time
from devices.tsx3510P import tsx3510P
from live_plot import LivePlot
import numpy as np


class PeltierElements:
    """
    This class enables the communication and PID control with Peltier elements.
    """

    def __init__(self, measurement_config: dict, address: int = 6, min_time: float = 0.1,
                 ITerm_limit: float = None, debug_mode: bool = False):
        """
        This constructor initializes the communication and PID control with the Peltier elements.

        :param measurement_config: dictionary; The current values of the measurement configuration file.
        :param address: integer; The GPIB address of the power supply.
        :param min_time: float; The minimum time span between two PID updating cycles.
        :param ITerm_limit: float; If the system has a non-linear relation between the calculated current
            and the actually applied cooling power, a limit can be set for the I-term of the PID algorithm.
            This parameter is the absolute value of the limit.
        :param debug_mode: boolean; If True an additional plot is shown with the live temperature and PID values.
        """

        self.is_active = False
        self.debug_mode = debug_mode

        self.tsx = tsx3510P(address)
        self.tsx.set_voltage(measurement_config['fixed_voltage'])
        self.tsx.set_current(0)  # use constant voltage and regulate via current

        self.Kp = 0
        self.Ki = 0
        self.Kd = 0
        if ITerm_limit is not None:
            self.ITerm_limit = abs(ITerm_limit)

        self.last_time = None
        self.last_error = 0
        self.min_time = min_time

        self.Pterm = 0
        self.Iterm = 0
        self.Dterm = 0

        if self.debug_mode:
            self.live_plot = LivePlot(labels=['target temperature', 'current temperature'],
                                      line_colors=['black', 'orange'], y_axis_range=(-23, -17))

    def turn_on_off(self, mode: str):
        """
        This method can turn the Peltier elements on or off.

        :param mode: string; This parameter can be set to "on" or "off".
        """
        if mode == 'on':
            if not self.is_active:
                self.tsx.set_current(0)
                self.tsx.set_output_on()
            self.is_active = True

        elif mode == 'off':
            if self.is_active:
                self.tsx.set_current(0)
                self.tsx.set_output_off()
            self.is_active = False

        else:
            print('The value for the parameter "mode" can only be "on" or "off"!')

    def apply_PID_control(self, current_temp: float, measurement_config: dict):
        """
        This method calculates the current PID update value and sets the determined current to
        the Peltier elements.

        :param current_temp: float; The current temperature in °C.
        :param measurement_config: dictionary; The current values of the measurement configuration file.
        """

        if self.is_active:
            self.Kp = measurement_config['Kp']
            self.Ki = measurement_config['Ki']
            self.Kd = measurement_config['Kd']

            max_current = measurement_config['max_current']
            target_temp = measurement_config['target_temperature']

            if (current_temp - target_temp) > 1:
                self.tsx.set_current(max_current)

            else:
                target_current = self.update_PID(feedback_value=current_temp, target_value=target_temp)

                if target_current is not None:
                    target_current = -target_current

                    if self.debug_mode:
                        print('Calculated current: {:.2f}'.format(target_current))
                        self.live_plot.update(new_temperatures=[target_temp, current_temp])

                    target_current_cap = max(min(target_current, max_current), 0.01)
                    self.tsx.set_current(target_current_cap)

    def update_PID(self, feedback_value: float, target_value: float):
        """Calculates PID value for given reference feedback

        .. math::
            u(t) = K_p e(t) + K_i \int_{0}^{t} e(t)dt + K_d {de}/{dt}

           Test PID with Kp=1.2, Ki=1, Kd=0.001 (test_pid.py)
        """
        error = target_value - feedback_value

        if self.last_time is None:
            self.last_time = time()
        current_time = time()
        delta_time = current_time - self.last_time
        delta_error = error - self.last_error

        if delta_time >= self.min_time:
            self.Pterm = error

            self.Iterm += error * delta_time
            if self.ITerm_limit is not None and abs(self.Iterm) > self.ITerm_limit:
                self.Iterm = np.sign(self.Iterm) * self.ITerm_limit

            if delta_time > 0:
                self.Dterm = delta_error / delta_time
            else:
                self.Dterm = 0.0

            # Remember last time and last error for next calculation
            self.last_time = current_time
            self.last_error = error

            if self.debug_mode:
                print('---')
                print('P-Term: {:.2f}'.format(self.Kp * self.Pterm))
                print('I-Term: {:.2f}'.format(self.Ki * self.Iterm))
                print('D-Term: {:.2f}'.format(self.Kd * self.Dterm))

            return (self.Kp * self.Pterm) + (self.Ki * self.Iterm) + (self.Kd * self.Dterm)
        else:
            return None
