import io
import serial


class ArduinoSensors:
    """
    This class can read out the temperature and humidity from sensors connected via an Arduino.
    """

    def __init__(self, port: str = 'COM7'):
        """
        This constructor initializes the connection to temperature and humidity sensors via an Arduino.

        :param port: string; The name of the serial port to the Arduino.
        """

        self.temp_pcb_old = None

        baudrate = 9600
        timeout = 0.001
        ser = serial.Serial(port, baudrate, timeout=timeout)  # this should only be executed once
        self.sio = io.TextIOWrapper(io.BufferedRWPair(ser, ser))
        if not ser.isOpen():
            print('Arduino is not connected!')

        self.sio.flush()  # it is buffering. required to get the data out *now*


    def read(self) -> tuple:
        """
        This method reads the current temperature values of the three temperature sensors
        and the current humidity values of the two humidity sensors via the Arduino.

        :return: tuple of floats; A tuple of the three temperature and two humidity values in the order
            (temperature PDB, temperature red sensor, temperature blue sensor, humidity red sensor, humidity blue sensor).
        """

        self.sio.flush()

        arduino_readout = ''
        while arduino_readout == '':
            arduino_readout = self.sio.read()

        arduino_readout = arduino_readout.splitlines()[-1].split(';')
        for readout in arduino_readout:
            measurement_type, value = readout.split(':')
            if measurement_type == 't_pcb':
                temp_pcb = float(value)
            elif measurement_type == 't_air_1':
                temp_air_1 = float(value)
            elif measurement_type == 't_air_2':
                temp_air_2 = float(value)
            elif measurement_type == 'h_1':
                humidity_1 = float(value)
            elif measurement_type == 'h_2':
                humidity_2 = float(value)

        if self.temp_pcb_old and abs(temp_pcb - self.temp_pcb_old) > 20:
            temp_pcb = self.temp_pcb_old
        self.temp_pcb_old = temp_pcb

        return temp_pcb, temp_air_1, temp_air_2, humidity_1, humidity_2
