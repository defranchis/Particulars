PSTCT is a Labview program provided by Particulars to perform laser measurements. It reads out the oscilloscope, controls he motor stages and the bias voltage supply. 

The program has several tabs to structure the different parts - however, not all of them are used in our case. 
The ones needed for our purpose are the general page, movement, voltage source 1, stage control, oscilloscope and possibly beam monitor. 
The display of the oscilloscope is always visible, as well as the position of the motor stages, the last recorded current and the currently applied voltage. A screenshot of the first page is shown below.


![General](Pictures/PSTCT_General.png){:height="500px" width="700px"}

Before initialising, the correct parameters for the connected devices have to be selected. 

In the general tab, the oscilloscope and the stage controllers are chosen. The used oscilloscope is a MSO 5 series oscilloscope from Tektronix, is the driver Tektronix MSO 5x needs to be chosen as well as the correct instrument address (TCPIP0:"128.141.104.139::inst0::INSTR). 
Below that, the recorded channels can be specified. One can record only the DUT signal (usually Ch1) or additionally the signal from the beam monitor photodiode (usually Ch2). 

Next to the oscilloscope, the motor stages are specified. There XIlab needs to be selected and the step factor needs to be set to 2 (important to have accurate movement of the motors). The button to switch off the motors should state no, while "Initialise SC at start" should display yes. 
The fields to the right give some options to give further information about the measurements - User, Sample name, temperature and type of generation. They can be given and will be saved within the produced data file, but are not mandatory. The laser in use is infrared with a wavelength of 1064nm. 

![Voltage](Pictures/PSTCT_Voltage.png){:height="400px" width="700px"} 

In the tab Voltage Source 1, the bias voltage source can be selected. The bias source 1 should be turned on, the "Initialise at start" button should display YES. Select "Ke 2410" for Voltage Source and give the correct GPIB address (usually it is 4, if it is not 4, check if the device is really turned on or check the program NI MAX to find the correct address). Set the Current Compliance to a reasonable value (depending on the used sensor) and change the Inc.bias to 1 (size of steps taken during ramping up/down). The delay after bias should be at least 5 seconds. 
Before a measurement the start and stop level can be specified here as well, along with the number of steps. Note that the first voltage does *not* count as a step. Different step sizes in different voltage ranges can be chosen: click on the up-arrow next to the zero to get to layer 1 one and add another start and stop level with a different amount of steps. CAREFUL: Don't forget to delete higher layers before taking a new measurement, it is always just one layer displayed. 
With the field on the lower left, the voltage can be applied manually before a measurement is started. 

After specifying the voltage source on the second tab, and the oscilloscope in the general tab, the devices can be initialised with the corresponding button in the general tab. It will write out there in the field on the right if the initialisation worked. 

![Osci](Pictures/PSTCT_Osci.png){:height="500px" width="700px"}

On the third page the oscilloscope specifications are shown. Due to the chosen model, not much needs to be done here. One can select the channels displayed (*not* recorded!) and run the oscilloscope to check the signal before starting a measurement. This works only after initialising. Due to a bug  in the Tektronix Labview driver for all series 5 and 6 oscilloscopes, the length of the recorded waveforms needs to be manually specified. For the pre-saved settings in the oscilloscope used for the TCT measurements, this is 1250 bins. 

![Stages](Pictures/PSTCT_Stages.png){:height="500px" width="700px"}

In the tab "Stage Control" the motor stages can be moved manually. This can be used if one just wants to go to a specific position or e.g. just move the laser to access the sensor box better. Swapping the axes (top right) just swaps the naming scheme of the motor stages. For the previous measurements Y<-->X was chosen to have the names fitting to x- and y- direction when looking at the chuck itself (x for left/ right movement, y for back/forth). Z should always remain the stage moving the laser. Optics. By clicking "Set as start", the current location of the motor stages is picked as the starting point for a scan. This values are then automatically filled into the "Movement" tab. 

![MeasStages](Pictures/PSTCT_Meas_Stages.png){:height="500px" width="700px"}

In this tab the step specification for an automatic area scan are given. The dx, dy and dz movements specify the step size in um, Nx, Ny and Nz specify the number of steps to be taken. For an area scan, the z value remains the same (as in the picture above) and the x and y axis are scanned through. For a focus scan, usually x and z are scanned. The y value should be chosen such that the x values run from an area without signal into an area with signal, at the edge of the metal opening at the sensor surface. Then scanning through the z-axis will give the sharpest edge when the focal point is on the sensor top. 

To find the area or the focus point usually just one voltage well above full depletion is applied manually in the Voltage Source 1 tab. However, the scans can be also done automatically for various voltages by filling out the corresponding field as described before. 

![BeamMon](Pictures/PSTCT_BeamMonitor.png){:height="500px" width="700px"}

The "BeamMon" tab controls the beam monitor, in case it is used. This is interesting mostly for long term measurements, to assure the stability of the laser beam. Either the Integral over the puls or the maximum amplitude of it can be used. The start and end time need to be given for the correct integration of the pulse, and it can be specified whether it should be active in the data taking. 
