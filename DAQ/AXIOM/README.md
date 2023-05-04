# Overview
Python framework for ARRAY wafer probing system. It consists of a text-based 
user interface and a set of standard measurements for IV and CV measurements.
Drivers for a few common measurement instruments are provided. 
The framework is loosely based on SPIDR python framework for Timepix3.


# Install
Just download the folder.


# Dependencies
General
* matplotlib
* numpy

For serial communication with ARRAY
* pyserial
* FTDI drivers (https://www.ftdichip.com/FTDrivers.htm)

If GPIB communication is required
* pyvisa
* VISA drivers

# Instruction Temperature Control


Currently, the chiller is set manually to cool the liquid to -30°C. The ethanol is pumped through the chuck below the Peltier elements, which are powered by a voltage supply. In order to control the temperature on the sensor, a Python based software is available. In order to run it, open a visual studio window within the conda work environment. The voltage supply for the Peltiers needs to be turned on. In order to prevent ice inside the setup, it is necessary to turn up the dry air before starting to cool. It can be tuned down significantly then after reaching negative temperatures. 
Then, the AXIOM workspace needs to be opened (C:\Users\pcdttp04\AXIOM). Then, the control can be run with the following command in a terminal: 


    python .\measurements\run_pid.py

It automatically opens a plot drawing the temperature development with time. It also writes out the temperature in the terminal and the to be expected applied voltage to the Peltiers. 
*Note*: The output of the voltage supply is turned off by default to protect the Peltiers and to allow reading out the temperature also without actively cooling anything. 

A metadata file is created and stored in the Test folder, inside a folder of the current date. In this json file the parameters can be changed and the output of the voltage supply can be turned on, as can be seen in the picture below. 


![metadata](Pictures/metadata.png){:height="400px" width="600px"}


The parameters that need to be changed are the max_current, where up to a maximum of 5A can be applied to the sensor. The maximum current determines how much voltage will be really applied to the Peltiers up until the allowed maximum of 12V. 
The voltage_output_on needs to be set to "true" to actually allow voltage to be applied. 
Usually, the other parameters do not have to be changed a lot, it can help to set the parameter O to "1" when -20°C are almost reached, in order to stabilise the temperature faster. 



# Instructions IVCV 

The measurements can be run within the AXIOM workspace as the temperature control too. Before running a measurement, adapt the voltages and the compliance for the IV measurements in the file testMD_simple_IV.py.
The voltages are given in line 104 via

    ([-I*X for i in range(Y,Z)]) 

and the compliance is set in line 101/102. The measurement can then be run via


    run .\main.py SENSORNAME testMD_simple_IV


It automatically opens a window displaying the measurement to control if it is running fine. 
For the CV measurements, in the file testMD_simple_CV the compliance is set in line 107, the frequency (2kHz for now) in line 104 and the voltages in line 110 as for the IV measurements. 
It can then be run via

    run .\main.py SENSORNAME testMD_simple_CV


It displays the measurement as well as 1/C^2 automatically. The current is also displayed, measured by the Keithley 2410, thus not necessarily accurate especially for unirradiated sensors with low leakage currents. 

# Notes

* Folder devices holds all communication drivers
* Folder measurements holds all measurement scripts


# To Do

- [ ] Add Chiller to cooling part
- [ ] Add GUI
- [ ] Add safety features (switch-off of voltage when cooling fails etc)
