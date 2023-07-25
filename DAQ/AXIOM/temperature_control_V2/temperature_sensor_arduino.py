import io
import serial
import numpy as np


class ArduinoSensors:
    """
    This class can read out the temperature and humidity from sensors connected via an Arduino.
    """

    def __init__(self, port: str = 'COM7'):
        """
        This constructor initializes the connection to temperature and humidity sensors via an Arduino.

        :param port: string; The name of the serial port to the Arduino.
        """

        baudrate = 9600
        timeout = 0.001
        ser = serial.Serial(port, baudrate, timeout=timeout)  # this should only be executed once
        self.sio = io.TextIOWrapper(io.BufferedRWPair(ser, ser))
        if ser.isOpen():
            print('TSIC306TO92 is open')
        else:
            print('Failed to open TSIC306TO92')

        self.sio.flush()  # it is buffering. required to get the data out *now*


    def read(self) -> tuple:
        """
        This method reads the current temperature values of the three temperature sensors
        and the current humidity values of the two humidity sensors via the Arduino.

        :param sample_nbr: integer; The number of sequential measurements used to calculate their mean value.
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
                temps_pcb = float(value)
            elif measurement_type == 't_air_1':
                temps_air_1 = float(value)
            elif measurement_type == 't_air_2':
                temps_air_2 = float(value)
            elif measurement_type == 'h_1':
                humidity_1 = float(value)
            elif measurement_type == 'h_2':
                humidity_2 = float(value)

        return temps_pcb, temps_air_1, temps_air_2, humidity_1, humidity_2
