import sys
import time
import datetime as dt
import argparse
# import pdb
import pyvisa
# import numpy as np

sys.path.append("C:\\Users\\pcdttp04\\AXIOM")
sys.path.append("C:\\Users\\pcdttp04\\AXIOM\\devices")
sys.path.append("C:\\Users\\pcdttp04\\AXIOM\\utils")

from devices.tsic306to92 import TSIC306TO92
from devices.tsx3510P import tsx3510P

from utils import logging
from utils.pid import PID
from utils.io_tools import Protocol


def turn_off_devices(excludes=[]):
	# turn off all GPIB devices, except the ones given in excludes

	rm = pyvisa.ResourceManager()
	# list all devices:
	devices = rm.list_resources()
	# filter GPIB devices
	devices = list(filter(lambda x: x.startswith("GPIB0") and x.endswith("INSTR"), devices))
	for device in devices:
		# turn off device
		log.debug(f"Found device {device}")
		if device in [f"GPIB0::{a}::INSTR" for a in excludes]:
			continue

		ctrl = rm.open_resource(device)
		log.info(ctrl.query("*IDN?"))		
		log.info(f"Turn off device output")
		ctrl.write("OUTP OFF")

def init_pid(targetT=-20, O=0, P=-3, I=-0.05, D=-3, output_dir="Test"):

	# settings
	target_voltage = 12 # use constant voltage and regulate via current
	max_voltage = 12
	max_current = 5

	info = Protocol(output_dir, 
		metadata={
		"O": O,
		"P": P,
		"I": I,
		"D": D,
		"start_integration": False,
		"target_temperature":targetT,
		"target_voltage":target_voltage,
		"max_current":max_current,
		"max_voltage":max_voltage,
		"voltage_output_on": False
	}, 
	override=True)

	# load devices
	temp = TSIC306TO92("COM7")

	tsx = tsx3510P(6)
	tsx.set_voltage(target_voltage)
	tsx.set_current(0)

	temp.create_figure()

	pid = PID(P, I, D)
	pid.SetPoint = targetT
	pid.setSampleTime(1)

	return info, pid, tsx, temp

def run_pid(info, pid, tsx, temp):


	log.info(f"Start PID")
	try:
		i=0
		output_on = False
		while 1:
			log.debug(f"Now at: {i}")
			i += 1
			info.update_pid_config(pid)
			#read temperature data
			temperature = temp.read_temperature()
			metadata = info.get_metadata()

			max_current = metadata["max_current"]
			offset_current = metadata["O"]
			targetT = metadata["target_temperature"]

			pTerm, iTerm, dTerm = pid.update(temperature)
			temp.update_figure(temperature, targetT, pid_terms=(pTerm, iTerm, dTerm))	

			# only turn on Peltier if temperature below 0 (for protection)
			if metadata["voltage_output_on"] and temperature < 0.0:
				if not output_on:
					output_on = True
					tsx.set_output_on()
			elif output_on:
				output_on = False
				tsx.set_output_off()
				turn_off_devices(excludes=[6])

			target_current = pid.output + offset_current
			target_current_cap = max(min( target_current, max_current), 0.01)

			log.info(f"Target: {targetT} C | Temperature: {temperature} C | Target current: {target_current} | Actual current: {target_current_cap}")

			# save information every 10 seconds
			if i%20 == 0:
				info.write({
					"time": dt.datetime.now().strftime('%H:%M:%S'),
					"temperature": temperature,
					"target_current": target_current_cap,
					"voltage": tsx.read_voltage(),
					"current": tsx.read_current(),
				})

			# Set PWM expansion channel 0 to the target setting
			tsx.set_current(target_current_cap)
			time.sleep(1.0)

	except:
		log.warning("Except")

		turn_off_devices(excludes=[6])

		tsx.set_output_off()


if __name__ == "__main__":

	parser = argparse.ArgumentParser()

	parser.add_argument("-v", "--verbose", type=int, choices=[0,1,2,3,4], default=3, help="Verbosity level for terminal printouts")

	args = parser.parse_args()

	log = logging.setup_logger(__file__, args.verbose)


	run_pid(*init_pid())