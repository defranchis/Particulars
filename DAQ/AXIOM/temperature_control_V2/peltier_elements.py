from ..devices.tsx3510P import tsx3510P
from ..utils.pid import PID

# ToDo: Remove dot-notation in import statements


class PeltierElements:
    """
    This class enables the communication and PID control with Peltier elements.
    """

    def __init__(self, measurement_config: dict, address: int = 6):
        """
        This constructor initializes the communication and PID control with the Peltier elements.

        :param measurement_config: dictionary; The current values of the measurement configuration file.
        :param address: integer; The GPIB address of the power supply.
        """

        self.tsx = tsx3510P(address)
        self.tsx.set_voltage(measurement_config['target_voltage'])
        self.tsx.set_current(0)

        self.pid = PID(measurement_config['P'], measurement_config['I'], measurement_config['D'])
        self.pid.SetPoint = measurement_config['target_temperature']
        self.pid.setSampleTime(1)

    def turn_on_off(self, mode: str):
        pass

    def apply_PID_control(self):
        """
        This method sets a new temperature setpoint for the chiller.

        :param setpoint_temperature: integer; The new temperature in °C.
        :return:
        """

        pass
