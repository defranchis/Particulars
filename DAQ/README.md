There are several different programs that can be used at this setup. Detailed descriptions of the programs itself are found in the corresponding folders.

They are grouped in three categories: TCT measurements, IVCV measurements and temperature control. 

The temperature control is a PID software controlling the voltage supply of the Peltier elements and reading out and recording the temperature of the temperature sensor. It is necessary for all measurements with irradiated sensors and can be run independently from the other softwares. 

The IVCV software consists of two main parts controls the bias voltage supply, the LCR meter and the picoameter. IV and CV measurements are run independently so far and not automatically after each other. However, they are both based on the same code and run in python. 

For the TCT measurements, the first program to be used is the laser control software. The laser intensity and frequency can be set there before starting other measurements. 
The PSTCT software allows for position dependent scans. It communicates with the oscilloscope, controls the motor stages and the bias supply. It can be used to find the metal opening of the diode or to find the focus position of the sensors. It allows allows for voltage scans, but it records only one waveform per voltage per position. 

The CompactTCT software allows to choose how many single waveforms per voltage can be recorded. It reads out the oscilloscope and controls the voltage supply. 

Both TCT DAQ softwares are LabView based. 

**IMPORTANT NOTE**
Currently, there still is somewhat of a bug in the software (to be fixed by Particulars) in the communication with the used oscilloscope. This error origins in an error in the LabView Driver from Tektronix for this oscilloscope series (tk5msox). It can be manually fixed when starting the LabView programs as following: 
When the TCT software is opened, before starting anything open the driver library (Location to be added here soon) and open the Initialise.vi and the InitialisewithOptions.vi. In both of them the IDQuery need to be disabled in order to allow for the communication to work. 
