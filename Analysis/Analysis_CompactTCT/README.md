The **Compact TCT analysis** is used to extract the amount of charge collected in the sensors. The DAQ software produces raw waveform files for each voltage measured. They include a header with all information about the measurement, as shown in the picture below (to be added). This information can be especially useful if old data is analysed. 

The first part of this analysis is based on the standard TCT Analysis from Particulars, it also can be performed directly on the measurement computer (pcdttp04). It uses the TCTAnalysis.dll (.sl) file to extract the waveforms and put them into structured classes that can easily be used further on. 

If only the DUT information is needed, the file Waveforms.C can be run. If additionally the beam monitor was recorded and is of interest, the file Waveforms_BM.C can be used. 
The files are run with ROOT within the analysis folder. 

The file reads in the data of a sensor and loops over the different voltages. The file header and the file tail have to be specified, the voltages have to be given in a list. The number of voltages in total and the number of recorded events is specified as well. The software automatically loops over the voltage files then. For each file, it then loops over all events. It also adds an offset correction for the baseline, called common mode correction here.

For each event the maximum amplitude is found. If it is too low (possibly empty event) or too high (random pick up noise adding too much to the signal/ saturation of the amplifier) the events are discarded. 
For all chosen events the integral over the signal is calculated. 

**Important:**
The integration windows might need to be adapted. If the signal was shifted within the recorded oscilloscope frame, the bin windows need to be adapted accordingly. Additionally, for very low voltages in thicker sensors, a slightly longer recording window might be necessary to not cut off the slow tail of the signal. 

The extracted values (MPV, collected charge, noise) are filled into a histogram which are then fitted with a Gaussian function to extract the MPV of the distribution. These values are defined as the maximum amplitude, the collected charge and the noise of the sensor at this voltage. 
As a crosscheck for the collected charge, the integral over the averaged signal of all events is calculated as well. 

All values are then printed into a csv file for further analysis, but also into the terminal to have a first look and possibly correct integration windows or fits that did not work. This is shown exemplary in the picture below. 


The produced csv file can be used then for further analysis. This is done using a python script, exemplary CCE_vs_Volt.py. 
The script reads in the csv file and uses pandas data frames to allow easy processing of the data. Some commonly used plots are already pre-defined. The script includes the conversion factor accounting for the amplifier to get the collected charge in fC. 

There also exists a Calibration.py script which can be used if a new laser calibration was performed. There, instead of looping over voltages in the first step of the analysis, one can loop over the different laser intensities. The python script plots then the collected charge vs laser intensity and fits a linear function to the data. The intensity which results in 140fC (40 MIP equivalent in 300um silicon) extracted from this fit is then chosen as the correct laser intensity. 