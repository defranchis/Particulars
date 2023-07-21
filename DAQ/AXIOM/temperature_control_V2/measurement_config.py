import os
import json


def initialize(measurement_directory: str) -> dict:
    """
    This function reads or creates the JSON-file containing the measurement configuration.

    :param measurement_directory: string; The path to the measurement directory.
    :return: A dictionary containing all values from the measurement configuration file.
    """

    if os.path.isfile(measurement_directory + '/measurement_config.json'):
        temperature_config = read(measurement_directory)

    else:
        temperature_config = {'O': 0,
                              'Kp': -3,
                              'Ki': -0.05,
                              'Kd': -3,
                              'start_integration': False,
                              'target_temperature': -20,
                              'target_voltage': 12,
                              'max_voltage': 12,
                              'max_current': 5,
                              'voltage_output_on': False,
                              'max_peltier_operating_temp': 0,
                              'chiller_setpoint': -10}
        with open(measurement_directory + '/measurement_config.json', 'w') as config_file:
            json.dump(obj=temperature_config, fp=config_file, indent=4)

    return temperature_config


def read(measurement_directory: str) -> dict:
    """
    This function reads the current values from the configuration file and returns them as a dictionary.

    :param measurement_directory: string; The path to the measurement directory.
    :return: A dictionary containing all values from the measurement configuration file.
    """

    with open(measurement_directory+'/measurement_config.json', 'r') as config_file:
        temperature_config = json.load(config_file)

    return temperature_config
