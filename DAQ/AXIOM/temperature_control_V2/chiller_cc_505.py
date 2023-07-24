from softcheck.logic import Com
from softcheck.pp_commands import PpCom
from softcheck.pb_commands import PbCom
from time import time, sleep


class Chiller_CC_505:
    """
    This class enables the communication between Python and the Huber CC-505 chiller.
    """

    def __init__(self, port: str = 'COM6'):
        """
        This constructor sets up the communication to the Huber CC-505 chiller.

        :param port: string; The name of the serial port to the ciller.
        """

        self.chiller_start_time = None

        self.com = Com('serial', 2.1, 3)
        self.com.open(port, 9600)  # open COMX with 9600 (address not defined)
        self.pp = PpCom(self.com)
        self.pb = PbCom(self.com)

    def turn_on_off(self, mode: str, min_runtime: int = 300):
        """
        This method can turn the chiller on or off. If it is called to turn the chiller off and the
        chiller has not been on for the minimum runtime, the method waits until the chiller can be turned off.

        :param mode: string; This parameter can be set to "on" or "off".
        :param min_runtime: integer; The minimum runtime of the chiller in seconds.
        """

        if mode == 'on':
            self.chiller_start_time = time()
            self.pb.send(0x14, 1)

        elif mode == 'off':
            if (time() - self.chiller_start_time) > min_runtime:
                self.pb.send(0x14, 0)
            else:
                sleep(min_runtime - time() + self.chiller_start_time)
                self.turn_on_off(mode='off')

        else:
            print('The value for the parameter "mode" can only be "on" or "off"!')

    def set_point(self, setpoint_temperature: int):
        """
        This method sets a new temperature setpoint for the chiller.

        :param setpoint_temperature: integer; The new temperature in °C.
        """

        self.pp.send('TM', True)
        self.pp.send('SP', int(setpoint_temperature * 100))

    def read_internal_temperature(self):
        return self.pp.request_echo('TI') / 100

    def read_external_temperature(self):
        return self.pp.request_echo('TE') / 100

    def read_setpoint(self):
        return self.pp.request_echo('SP') / 100
