Particulars Setup V1.0: Description and How to Use
===

The  **Particulars** setup is located in 28/2-026 and can be used to perform IV, CV and TCT measurements of (irradiated) test structures. 
This Git repository includes all software and analysis packages to perform measurement campaigns with the setup (work in progress). *The setup is still under construction/ improvements.*

This Git repository is split in the DAQ software and the Analysis part. The code and software concerning the TCT measurements belongs in large parts to Particulars and is just collected here for a better overview. 

All necessary software and analysis is installed on the local computer (pcdttp04), which can be accessed remotely as well. The results are stored in a dedicated Particulars-folder within the SSD-results folder of HGSensor [**here**](https://cernbox.cern.ch/files/spaces/eos/user/h/hgsensor/HGCAL_test_results/Results_SSD/Particulars?items-per-page=1000&view-mode=resource-table&tiles-size=1&sort-by=mdate&sort-dir=desc). 


[TOC]

# Notes
This document constitutes an operation manual for the Particulars setup. Its lecture is mandatory for any user of the setup, in order to get familiar with the hardware, the measurement procedure and the Data Acquisition softwares. It also covers all the safety issues related to the operation of the setup. 
IMPORTANT: This Readme is currently outdated regarding the temperature control, IV and CV DAQ. It will be updated as soon as a first fully running version including the switch box is done. As the default of the Switchbox is set to TCT measurements, these measurements can be run individually without further considerations. 


## References

[_**Log**_](https://codimd.web.cern.ch/kpii-bL_TOuEeXpW3uj5Mw?both#) about the setup and measurement campaigns. 

[**Particulars**](http://particulars.si/) website for technical informations about the setup. 

## Definitions

TCT = Transient Current Technique

IR = Infra-Red laser

DUT = Device Under Test

DAQ = Data Acquisition software

# Description and Devices


 **Cooling System** 
 
- Chiller (Huber C505), pumping ethanol through the chuck
- PID temperature controller (LairdTech PR-59)
- 4 Peltier elements below the mounting plate
- Power supply for the Peltiers (TSX3510P Programmable DC PSU)
- Flow of dry air to reduce humidity

**Positioning system** 

- x,y (chuck) and z (laser) stage 
- Computer controlled (XiLab)
- 5 cm x 5 cm x 5cm moving range
- Position resolution 1um

**Laser and Optics**

- 1064 nm wavelength
- Single core fiber connected
- Single pulse: 50 Hz - 1MHz frequency
- Software controlled, intensity tunable (few MIP - 100 MIP equivalent): Software [**here**](https://gitlab.cern.ch/CLICdp/HGCAL/particulars_setup/-/tree/dev/DAQ/LaserDriver-V2.1) 
- Beam spot (FWHM): <11 microns@1064 nm
- Attenuation: through collimator on beam-expander 
- Reference photodiode to monitor laser intensity

**Electronics and Data Acquisition** 

- Amplifier: 53dB
- Bias-T: Particulars, Range >1000V, Frequency 0.3MHz - >3000MHz
- DUT biasing: 2 Keithley 2410 power supplies
- IV measurements: Picoameter
- CV measurements: LCR meter, Decoupling box
- Oscilloscope: Tektronix MSO54
- Peltier power supply: TSX3510P DC
- Laser and amplifier powered by Particulars power supply
- Switchbox
- Switchbox power supply
- Multimeter (Keithley 2001) for PT1000 readout





![Setup1](Pictures/Setup_New.png){:height="400px" width="500px"}


![Setup2](Pictures/Setup2.png){:height="400px" width="500px"}



# Sensor Placement and Cabling


 ## Placement

The sensors are placed on small PCBs with the sensor top connected to the readout channel, the guard ring grounded and the backside of the sensor connected to a second connector. This PCB is placed on a copper mounting plate insider a sensor box, which acts as a Faraday cage. Dry air is directly supplied to the sensor box to reduce the humidity. To monitor the temperature, a sensor is permanently fixed to a piece of PCB glued onto the copper plate. Additionally, there is a humidity sensor placed inside the box to monitor the humidity. For newer boards, there is a PT1000 glued onto the PCBs alongside the DUTs, which can be connected through the upper left SMA connector. 

The lid of the box has a cutout to allow the laser light to shine through from the top. The box can me minimally moved despite the screws, it should always be pushed as far as possible to the right bottom, to keep the sensors in the exact same position. This reduces the amount of time to search for the metal opening on the sensor surface. 



![Placement](Pictures/Sensorbox_new.jpg){:height="350px" width="500px"}



The SMA connectors of the PCB have to be connected to the cables inside the sensor box, which can be then closed afterwards. No further handling inside the sensor box is necessary and it can start to dry down. 


## Cabling

With the switch box present, the cabling does not need to be changed anymore to switch between measurement types. To read about the cabling without a switch box, the old version of the Readme is still available within this GIT repository. 
The connections through the switchbox to all devices is described in the following part. 

From the sensor box, the right SMA connector (sensor backside) is connected to the middle of the switch labeled H (high voltage), the left SMA connector (sensor pad, signal line) is connected to the middle connector of the switch labeled L (low voltage). 

For each switch, the additional connectors 1, 2 and 3 are connected inside the box. Line 1 is the TCT circuit (running by default), 2 is the CV circuit and 3 the IV circuit. The IV and CV circuits will be switched to in the measurement software, after a measurement the switches go back to the default state (TCT, channel 1). The different circuits are color coded, as shown in the picture below. 
Red for TCT, blue for C and green for IV/CV. The addition of a green-yellow tape represents the HV part of the circuits. 


![Switchbox](Pictures/Switchbox.jpg){:height="350px" width="500px"}


The High Voltage Switch routes the lines for the HV supply towards the sensor. For each measurement type, a different line is followed. 
Connector 1 for the TCT is routed through a HV filter, which is further connected through the setup wall to a Keithley 2410 (GPIB 07). Connector 2 is directly routed through the setup box to the decoupling box. The connections of the decoupling box are described further below. 
Connector 3 is routed through the box wall directly as well, Outside of the box the Keithley is connected with a cable that splits between the Picoameter and the HV connector of the setup box, as shown in the picture below.
For CV measurement the front of the second Keithley 2410 (GPIB XX) is used, for the IV measurements the rear output is connected. 



![IV](Pictures/IV.jpg){:height="400px" width="500px"}


The Low Voltage Switch is routing the signal output lines to the correct measurement device. For the TCT, line 1 is connected with the Bias-T & amplifier combination, which is the further connected through the setup wall to the oscilloscope. Line 2 for the CV is again put directly through the wall towards the decoupling box. Line 3 for the IV is routed through the box, but terminated with 50 Ohm there, as no further measurement device is necessary. 


For the CV measurements, the decoupling box has to be connected. 
The LCR meter is connected to the decoupling box as shown in the picture below and as labelled at the connectors. 


![CV1](Pictures/CV_1.jpg){:height="500px" width="500px"}



On the side of the decoupling box, there are several other outputs. The Keithley 2410 is connected to the connector labelled "Bias in", while the connector "Bias out" is not used and just terminated with 50 Ohm. The connector HDUT is then connected to the corresponding HV connector of the setup box, while the LDUT connector is connected to the signal output connector. 



![CV2](Pictures/CV2.jpg){:height="600px" width="500px"}


The cabling for the beam monitor and the laser always remains the same and thus shouldn't have to be adapted, it is shown in the picture above. 
The laser fibre is going into the beam monitor, where it is split and one part of the beam goes to the photodiode, while the second part of the beam is connected to the the laser optic system with a second fiber. The output of the beam monitor is cabled to the according connector and further continued to the oscilloscope without any additional amplification. 
The laser driver powers the laser head as well as the amplifier, it is positioned outside the setup box. The power cables are labelled and remain always connected. The laser has a trigger output, which is also connected through a labelled connector in the setup box to the oscilloscope. 


![Laser](Pictures/LaserCables.png){:height="400px" width="400px"}


# DAQ Software and Temperature Control

 ## Temperature Control

As soon as the Chiller is turned on, the temperature control can be done entirely via software now. 
The software can activate the chiller to pump the ethanol through the chuck and cool it down to a set temperature, usually -30°C.
The Peltier elements above the chuck are powered by a voltage supply, which is controlled by a Python software to adapt the supplied voltage to keep the temperature steady. 
Before starting to cool down, the setup needs to be dried down to prevent ice inside it, so the dry air needs to be turned on. Two humidity sensors track the relative humidity, one inside the sensor box and one inside the general setup enclosure. They are displayed and logged automatically once the software is running, as shown in the picture below.

<<<<<<< HEAD
![Humidity](DAQ/AXIOM/Pictures/Humidity_Sensors.png){:height="350px" width="500px"} 
=======
![metadata](Pictures/Humidity_Sensors.png){:height="350px" width="500px"} 
>>>>>>> c6d65f38d760c3dfea20bdf6f9fa66c38efa164f

There are several temperature sensors inside the setup. The sensor used to drive the power supplied to the Peltiers is fixed inside the sensor box. It is glued to a piece of PCB, which in return is glued to the copper plate where the DUT PCB is positioned. Additionally, in most cases there is a PT1000 glued to the PCB of the DUT, to record the temperature as close to the DUT as possible. The humidity sensors also record the temperature, so that the general temperature in the enclosure box and inside the sensor box are recorded as well as the temperature of the cooling liquid. 
The software displays all temperatures recorded along with the set temperatures, as shown in the Figure below. 

 
<<<<<<< HEAD
![Temps](DAQ/AXIOM/Pictures/Temperature_Sensors.png){:height="350px" width="500px"} 
=======
![metadata](Pictures/Temperature_Sensors.png){:height="350px" width="500px"} 
>>>>>>> c6d65f38d760c3dfea20bdf6f9fa66c38efa164f


The temperature control is run within one main GUI, where also IV and CV measurements can be run. THIS PART IS UNDER DEVELOPMENT, TO BE UPDATED. 



 ## Laser Control

The laser is controlled via a software provided by Particulars. The laser can be run in two modes, with a constant frequency or a programmable pattern. In general, the the laser is run in the first mode at a frequency of 1kHz. The laser intensity can be chosen within the software as well. The higher the chosen percentage and therefor DAC voltage, the lower is the intensity. After opening the program, the DAC needs to be enabled and the suitable intensity to be chosen. Afterwards the laser can be started by choosing the frequency in the first tab. 


![Laser1](DAQ/LaserDriver-V2.1/Pictures/Laser1.png){:height="400px" width="250px"}![Laser2](DAQ/LaserDriver-V2.1/Pictures/Laser2.png){:height="400px" width="250px"}

In order to have a laser intensity equivalent to 40MIPs, a laser calibration was performed at room temperature and at -20°C. Due to the dependence of the absorption length of infrared light in silicon, the intensities that have to be chosen differ with temperature. In the following Figure the calibration is shown exemplary for a temperature of -20°C. The DAC value chosen at -20°C(temperature control set to -16°C) is 2178mV (66.0%) and at room temperature (~24°C) it is 2405mV (72.9%). 

 
![Calibration](DAQ/LaserDriver-V2.1/Pictures/Calibration_Cold_New.pdf){:height="400px" width="600px"}

 ## Scanning TCT

The scanning TCT software (PSTCT, Position Sensitive Transient Current Technique) can be used to determine the focal point of the laser beam (focus scan) and to acquire area scans of the sensors, to investigate the charge collection distribution within a sensor. It is LabView based and provided by Particulars. It controls the motor stages as well as the bias voltage supply of the DUT. There are several options to be chosen and adjusted in the program. 

The program has several tabs to structure the different parts - however, not all of them are used in our case. 
The ones needed for our purpose are the general page, movement, voltage source 1, stage control, oscilloscope and possibly beam monitor. 
The display of the oscilloscope is always visible, as well as the position of the motor stages, the last recorded current and the currently applied voltage. A screenshot of the first page is shown below.



![General](DAQ/PSTCT/Pictures/PSTCT_General.png){:height="500px" width="700px"}


Before initialising, the correct parameters for the connected devices have to be selected. 

In the general tab, the oscilloscope and the stage controllers are chosen. The used oscilloscope is a MSO 5 series oscilloscope from Tektronix, is the driver Tektronix MSO 5x needs to be chosen as well as the correct instrument address (TCPIP0:"128.141.104.139::inst0::INSTR). 
Below that, the recorded channels can be specified. One can record only the DUT signal (usually Ch1) or additionally the signal from the beam monitor photodiode (usually Ch2). 

Next to the oscilloscope, the motor stages are specified. There XIlab needs to be selected and the step factor needs to be set to 2 (important to have accurate movement of the motors). The button to switch off the motors should state no, while "Initialise SC at start" should display yes. 
The fields to the right give some options to give further information about the measurements - User, Sample name, temperature and type of generation. They can be given and will be saved within the produced data file, but are not mandatory. The laser in use is infrared with a wavelength of 1064nm. 


![Voltage](DAQ/PSTCT/Pictures/PSTCT_Voltage.png){:height="400px" width="700px"} 

In the tab Voltage Source 1, the bias voltage source can be selected. The bias source 1 should be turned on, the "Initialise at start" button should display YES. Select "Ke 2410" for Voltage Source and give the correct GPIB address (usually it is 4, if it is not 4, check if the device is really turned on or check the program NI MAX to find the correct address). Set the Current Compliance to a reasonable value (depending on the used sensor) and change the Inc.bias to 1 (size of steps taken during ramping up/down). The delay after bias should be at least 5 seconds. 
Before a measurement the start and stop level can be specified here as well, along with the number of steps. Note that the first voltage does *not* count as a step. Different step sizes in different voltage ranges can be chosen: click on the up-arrow next to the zero to get to layer 1 one and add another start and stop level with a different amount of steps. CAREFUL: Don't forget to delete higher layers before taking a new measurement, it is always just one layer displayed. 
With the field on the lower left, the voltage can be applied manually before a measurement is started. 

After specifying the voltage source on the second tab, and the oscilloscope in the general tab, the devices can be initialised with the corresponding button in the general tab. It will write out there in the field on the right if the initialisation worked. 

![Osci](DAQ/PSTCT/Pictures/PSTCT_Osci.png){:height="500px" width="700px"}

On the third page the oscilloscope specifications are shown. Due to the chosen model, not much needs to be done here. One can select the channels displayed (*not* recorded!) and run the oscilloscope to check the signal before starting a measurement. This works only after initialising. Due to a bug  in the Tektronix LabView driver for all series 5 and 6 oscilloscopes, the length of the recorded waveforms needs to be manually specified. For the pre-saved settings in the oscilloscope used for the TCT measurements, this is 1250 bins. 

![Stages](DAQ/PSTCT/Pictures/PSTCT_Stages.png){:height="500px" width="700px"}


In the tab "Stage Control" the motor stages can be moved manually. This can be used if one just wants to go to a specific position or e.g. just move the laser to access the sensor box better. Swapping the axes (top right) just swaps the naming scheme of the motor stages. For the previous measurements Y<-->X was chosen to have the names fitting to x- and y- direction when looking at the chuck itself (x for left/ right movement, y for back/forth). Z should always remain the stage moving the laser. Optics. By clicking "Set as start", the current location of the motor stages is picked as the starting point for a scan. This values are then automatically filled into the "Movement" tab. 

![MeasStages](DAQ/PSTCT/Pictures/PSTCT_Meas_Stages.png){:height="500px" width="700px"}


In this tab the step specification for an automatic area scan are given. The dx, dy and dz movements specify the step size in um, Nx, Ny and Nz specify the number of steps to be taken. For an area scan, the z value remains the same (as in the picture above) and the x and y axis are scanned through. For a focus scan, usually x and z are scanned. The y value should be chosen such that the x values run from an area without signal into an area with signal, at the edge of the metal opening at the sensor surface. Then scanning through the z-axis will give the sharpest edge when the focal point is on the sensor top. 

To find the area or the focus point usually just one voltage well above full depletion is applied manually in the Voltage Source 1 tab. However, the scans can be also done automatically for various voltages by filling out the corresponding field as described before. If nothing is altered, the focus height (z-axis) will remain 7500). 

![BeamMon](DAQ/PSTCT/Pictures/PSTCT_BeamMonitor.png){:height="500px" width="700px"}

The "BeamMon" tab controls the beam monitor, in case it is used. This is interesting mostly for long term measurements, to assure the stability of the laser beam. Either the Integral over the puls or the maximum amplitude of it can be used. The start and end time need to be given for the correct integration of the pulse, and it can be specified whether it should be active in the data taking. 


 ## Compact TCT

The compact TCT software is a LabView based software provided by Particulars as well. In contrast to the PSTCT software, it does not control the motor stages and allows for measurements only at one position within the sensor. Therefore it allows to choose the amount of single waveforms recorded and produced the corresponding output files for each voltage. 

The Compact TCT program is a LabView program provided by Particulars to do charge collection measurements utilising a laser or a radioactive source. 
The program has several pages to structure the different parts - a general page, a voltage source page, an oscilloscope page, one for additional settings and on with informations. Once opened, it displays the general page first. The display of the oscilloscope is always visible, as well as the last recorded current and the current voltage applied. A screenshot of the first page is shown below. 

![General](DAQ/Compact-TCT/Pictures/CTCT_General.png){:height="500px" width="700px"}

Before initialising, the correct parameters have to be chosen. 

First, on the tab "General", several things have to be adapted. Top left one can choose how the data is stored. The options are "Average WF TCT", "All WF TCT" and "All WF separate files". In general, the latter should be chosen as in the picture above. 
Below, the number of waveforms to be recorded can be specified. The No.Points/WF is automatically filled depending on the oscilloscope settings. 
On the right of this, the oscilloscope is specified. There the driver Tektronix MSO 5x needs to be chosen as well as the correct instrument (TCPIP0:"128.141.104.139::inst0::INSTR). 
Below that, the recorded channels can be specified. One can record only the DUT signal (usually Ch1) or additionally the signal from the beam monitor photodiode (usually Ch2). 

On the far right, more details can be specified: The user, the sample name, the temperature and the type of source that is used. With the sample name a folder will be automatically created during once the measurement starts, the sample name and the temperature are automatically added in the file names as well. 

![Voltage](DAQ/Compact-TCT/Pictures/CTCT_Voltage.png){:height="400px" width="700px"} 

In the second tab, the voltage source is specified, shown in the picture above. Before initialising, the bias source button should be turned on, initialise at start should be "YES". Select "Ke 2410" for Voltage Source and give the correct GPIB address (usually it is 4, if it is not 4, check if the device is really turned on or check the program NI MAX to find the correct address). Set the Current Compliance to a reasonable value (depending on the used sensor) and change the Inc.bias to 1 (size of steps taken during ramping up/down). The delay after bias should be at least 5 seconds. 
Before a measurement the start and stop level can be specified here as well, along with the number of steps. Note that the first voltage does *not* count as a step. Different step sizes in different voltage ranges can be chosen: click on the up-arrow next to the zero to get to layer 1 one and add another start and stop level with a different amount of steps. CAREFUL: Don't forget to delete higher layers before taking a new measurement, it is always just one layer displayed. 
With the field on the lower left, the voltage can be applied manually before a measurement is started. 

After specifying the voltage source on the second tab, and the oscilloscope in the general tab, the devices can be initialised with the corresponding button in the general tab. It will write out there in the field on the right if the initialisation worked. 

![Osci](DAQ/Compact-TCT/Pictures/CTCT_Osci.png){:height="500px" width="700px"}


On the third page the oscilloscope specifications are shown. Due to the chosen model, not much needs to be done here. One can select the channels displayed (*not* recorded!) and run the oscilloscope to check the signal before starting a measurement. This works only after initialising. As for the PSTCT, the length of the recorded waveforms needs to be manually specified. For the pre-saved settings in the oscilloscope used for the TCT measurements, this is 1250 bins. 

![Info](DAQ/Compact-TCT/Pictures/CTCT_Info.png){:height="500px" width="700px"}


In the next tab, the additional settings are specified for the measurements. The standard settings there are NO for the Manually Controlled Voltage Source to allow for the program to automatically measure all voltages, and YES for the Slow Acquisition and the Automatic file name generator. 

In the lines further done, additional text in the file names can be specified - you should state the Laser settings there, as it is *not* saved within the file. All other information is optional and should be stated according to the measurement purpose. Please note: If the file you want to create already exists, it will just continue writing on the existing file, usually corrupting them in a way to be not useable any more. 
In the base path the location of where the files should be saved can be specified. In this folder, the dedicated folder for the given DUT name will be created. If that DUT name already exists, the new files are just added into the existing folder. The measurement date is included in the file names as well, thus if measurements are taken on different days, the rest of the specifications can be the same. 




 ## IVCV

The IV and CV measurements are run in the same AXIOM workspace as the temperature control. Before running the measurements, one has to adapt the parameters to be measured in testMD_simpleIV/CV. 
For IV, this is done via adapting
```javascript=101
([-i*X for i in range(Y,Z)])
```
and setting the correct compliance in lines 101/102. 
For the CV, the compliance is set in line 107, the frequency (for now 2kHz) in line 104 and the voltages in
```javascript=110
([-i*X for i in range(Y,Z)])
```
The measurements can be run then in the terminal of Visual Studio the through
``` Code
run .\main.py SENSORNAME testMD_simple_IV
run .\main.py SENSORNAME testMD_simple_CV
```

For both measurements, a window is opened displaying the ongoing measurement, where one can crosscheck if everything is running well. 
Note: The current displayed there for the CV measurements is taken from the Keithley 2410 and thus is not necessarily accurate especially for unirradiated sensors with very low leakage currents. 


# Analysis



 ## IVCV Analysis

The data is stored in easily accessible data files. There are two easy scripts (IV_analysis, CV_analysis) available currently for plotting the current, the capacitance or 1/C^2 are plotted. They can be run with python. 
One needs only to add a line to turn the measurement file into a data frame, which then can further be used to call the plots automatically. 

For the IV analysis, the calculation of volume normalised leakage current can be called, included as an example for an Alpha plot and an Arrhenius plot. Temperature scaling is possible as well.

The CV analysis automatically runs through all CV files to do the depletion voltage fits. The program asks first if the measurement is good/ if depletion voltage fits can be applied - otherwise it puts the measurement on an exclusion list. If fits are applicable, it asks for the fit limits, then applies the fits and extracts the depletion voltage. It asks if the fits are fine and offers the possibility to correct the limits. 


 ## TCT Analysis

The TCT analysis ist based on the analysis software package provided from Particulars. It is based on ROOT and puts the data into easy accessible form. 
How to download and install the analysis is described in the corresponding [subfolder](https://gitlab.cern.ch/CLICdp/HGCAL/particulars_setup/-/tree/dev/Analysis/TCTAnalyse.V2.2) of this repository. 
This description focuses on how to use it. 

 ### PSTCT Measurements 
 

To analyse TopTCT-Scans in order to find the focus (Focusscans) or to find the open area of the diodes (Areascans) the Get-Scanning-TCT_Basic.C script is available. 
It plots the maximum amplitude or the collected charge as a function of the x- and y- axis (for an areascan) or the x- and z-axis (for a focusscan). 

To run a quick analysis you need to adapt the following things: 
1.) File path and file name

2.) The CCE1=stct.Draw options. You can choose the correct measurement type (XZ for focus scan, XY for area scan), if amplitude or collected charge are plotted, and the correct integration window. The explanation for the stct.Draw options that are used is the following: 

```Code
TH2F * Draw(Int_t = 0, Int_t = 0, Int_t = 0, Int_t = 0, Int_t = 0, Int_t = 0, Float_t = 0, Float_t = 25)

      Int_t ch; channel number
      Int_t stype
        case: 0 -select x,y
        case: 1 - select x,z

        Int_t mode;
         mode =0 -> Integral
         mode =1 -> maximum signal
         mode =2 -> minimum signal
         
        Int_t v1,v2,v3; indexes of the remaining three parameters (order always follows x,y,z,U1,U2)
        Float_t tlow, thi; Time windows of the plots
     Example :
         //plot max. amplitude of channel 0 of the, xz plot (focus scan), with indexes x=0, U1=0, U2=0, in the time windows [0,20 ns]
         TH2F *plot=aa.Draw(0,4,1,0,0,0,0,20);
         plot->Draw("COLZ");
```


There are two other files available (Get-Scanning-TopTCT and Get-Scanning-TCT_Summary) where more plot options (collected charge plots, edge-TCT scans, voltage scans etc) are already implemented. Further explanations on the chosen options there can be found in the class index reference page of the TCT Analysis [**here**](http://www.particulars.si/TCTAnalyse/ClassIndex.html).

 ### Compact TCT Measurements 

The **Compact TCT analysis** is used to extract the amount of charge collected in the sensors. The DAQ software produces raw waveform files for each voltage measured. They include a header with all information about the measurement, as shown in the picture below. This information can be especially useful if old data is analysed. 

![Meas_Info](Analysis/Analysis_CompactTCT/Pictures/Meas_Infos.png){:height="400px" width="500px"}



The first part of this analysis is based on the standard TCT Analysis from Particulars, it also can be performed directly on the measurement computer (pcdttp04). It uses the TCTAnalysis.dll (.sl) file to extract the waveforms and put them into structured classes that can easily be used further on. 

If only the DUT information is needed, the file Waveforms.C can be run. If additionally the beam monitor was recorded and is of interest, the file Waveforms_BM.C can be used. 
The files are run with ROOT - the easiest way is to copy the scripts into the Results folder and run it directly there.

The file reads in the data of a sensor and loops over the different voltages. The file header and the file tail have to be specified, the voltages have to be given in a list. The number of voltages in total and the number of recorded events is specified as well. The software automatically loops over the voltage files then. For each file, it then loops over all events. It also adds an offset correction for the baseline, called common mode correction here.

For each event the maximum amplitude is found. If it is too low (possibly empty event) or too high (random pick up noise adding too much to the signal/ saturation of the amplifier) the events are discarded. 
For all chosen events the integral over the signal is calculated. 

**Important:**
The integration windows might need to be adapted. If the signal was shifted within the recorded oscilloscope frame, the bin windows need to be adapted accordingly. Additionally, for very low voltages in thicker sensors, a slightly longer recording window might be necessary to not cut off the slow tail of the signal. 
To find the integration window, it is best look at the average signal plot. This can be called after the script was run in ROOT by ahis1[#ofMeasurement].Draw(). A plot is shown exemplary below. The x-axis is given in nanoseconds, however the integration window has to be given in bins. They can easily be calculated using the time between points (time/bin) value given in the information about the measurement. 

![Ahis](Analysis/Analysis_CompactTCT/Pictures/Ahis_180V.png){:height="400px" width="600px"}


The extracted values (MPV, collected charge, noise) are filled into a histogram which are then fitted with a Gaussian function to extract the MPV of the distribution, as shown exemplary for the collected charge in the picture below. These values are defined as the maximum amplitude, the collected charge and the noise of the sensor at this voltage. The histograms can be drawn by calling cchis[#].Draw() (Charge), shis1[#].Draw() (max. Amplitude) and nhis1[#].Draw() (noise). 
As a crosscheck for the collected charge, the integral over the averaged signal of all events is calculated as well. 


![CCE](Analysis/Analysis_CompactTCT/Pictures/CCE_Example.png){:height="400px" width="600px"}


All values are then printed into a csv file for further analysis, but also into the terminal to have a first look and possibly correct integration windows or fits that did not work. This is shown exemplary in the picture below. It lists the number of measurement, the voltage, the leakage current read out from the Keithley (for non irradiated sensors often not accurate due to low values), the collected charge extracted from the integral over the averaged signal, the collected charge extracted from the Gaussian of the histogram and the average noise value. In the csv file additionally some errors are listed. 

![Table_Example](Analysis/Analysis_CompactTCT/Pictures/Table_Example.png){:height="300px" width="600px"}

The produced csv file can be used then for further analysis. This is done using a python script, exemplary CCE_vs_Volt.py. 
The script reads in the csv file and uses pandas data frames to allow easy processing of the data. Some commonly used plots are already pre-defined. The script includes the conversion factor accounting for the amplifier to get the collected charge in fC. 

There also exists a Calibration python script which can be used if a new laser calibration was performed. There, instead of looping over voltages in the first step of the analysis, one can loop over the different laser intensities. The python script plots then the collected charge vs laser intensity and fits a linear function to the data. The intensity which results in 140fC (40 MIP equivalent in 300um silicon) extracted from this fit is then chosen as the correct laser intensity. 
