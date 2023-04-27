
The Compact TCT program is a Labview program provided by Particulars to do charge collection measurements utilising a laser or a radioactive source. 
The program has several pages to structure the different parts - a general page, a voltage source page, an oscilloscope page, one for additional settings and on with informations. Once opened, it displays the general page first. The display of the oscilloscope is always visible, as well as the last recorded current and the current voltage applied. A screenshot of the first page is shown below. 

![General](Pictures/CTCT_General.png){:height="500px" width="700px"}

Before initialising, the correct parameters have to be chosen. 

First, on the tab "General", several things have to be adapted. Top left one can choose how the data is stored. The options are "Average WF TCT", "All WF TCT" and "All WF separate files". In general, the latter should be chosen as in the picture above. 
Below, the number of waveforms to be recorded can be specified. The No.Points/WF is automatically filled depending on the oscilloscope settings. 
On the right of this, the oscilloscope is specified. There the driver Tektronix MSO 5x needs to be chosen as well as the correct instrument (TCPIP0:"128.141.104.139::inst0::INSTR). 
Below that, the recorded channels can be specified. One can record only the DUT signal (usually Ch1) or additionally the signal from the beam monitor photodiode (usually Ch2). 

On the far right, more details can be specified: The user, the sample name, the temperature and the type of source that is used. With the sample name a folder will be automatically created during once the measurement starts, the sample name and the temperature are automatically added in the file names as well. 

![Voltage](Pictures/CTCT_Voltage.png){:height="400px" width="700px"} 

In the second tab, the voltage source is specified, shown in the picture above. Before initialising, the bias source button should be turned on, initialise at start should be "YES". Select "Ke 2410" for Voltage Source and give the correct GPIB address (usually it is 4, if it is not 4, check if the device is really turned on or check the program NI MAX to find the correct address). Set the Current Compliance to a reasonable value (depending on the used sensor) and change the Inc.bias to 1 (size of steps taken during ramping up/down). The delay after bias should be at least 5 seconds. 
Before a measurement the start and stop level can be specified here as well, along with the number of steps. Note that the first voltage does *not* count as a step. Different step sizes in different voltage ranges can be chosen: click on the up-arrow next to the zero to get to layer 1 one and add another start and stop level with a different amount of steps. CAREFUL: Don't forget to delete higher layers before taking a new measurement, it is always just one layer displayed. 
With the field on the lower left, the voltage can be applied manually before a measurement is started. 

After specifying the voltage source on the second tab, and the oscilloscope in the general tab, the devices can be initialised with the corresponding button in the general tab. It will write out there in the field on the right if the initialisation worked. 

![Osci](Pictures/CTCT_Osci.png){:height="500px" width="700px"}

On the third page the oscilloscope specifications are shown. Due to the chosen model, not much needs to be done here. One can select the channels displayed (*not* recorded!) and run the oscilloscope to check the signal before starting a measurement. This works only after initialising. Due to a bug  in the Tektronix Labview driver for all series 5 and 6 oscilloscopes, the length of the recorded waveforms needs to be manually specified. For the pre-saved settings in the oscilloscope used for the TCT measurements, this is 1250 bins. 

![Info](Pictures/CTCT_Info.png){:height="500px" width="700px"}

In the next tab, the additional settings are specified for the measurements. The standard settings there are NO for the Manually Controlled Voltage Source to allow for the program to automatically measure all voltages, and YES for the Slow Acquisition and the Automatic file name generator. 

In the lines further done, additional text in the file names can be specified - you should state the Laser settings there, as it is *not* saved within the file. All other information is optional and should be stated according to the measurement purpose. Please note: If the file you want to create already exists, it will just continue writing on the existing file, usually corrupting them in a way to be not useable any more. 
In the base path the location of where the files should be saved can be specified. In this folder, the dedicated folder for the given DUT name will be created. If that DUT name already exists, the new files are just added into the existing folder. 
