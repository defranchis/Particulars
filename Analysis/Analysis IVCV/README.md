IV CV analysis
===


The IV output file is in the .dat data format and can be easily read in and plotted with the IVanalysis script on Gitlab. Currently it is just plotting the current at the measurement temperature.
The data is stored in easily accessible data files. There are two easy scripts (IV_analysis, CV_analysis) available currently just plotting the current, the capacitance or 1/C^2 are plotted. They can be run with python. 
One needs only to add a line to turn the measurement file into a data frame, which then can further be used to call the plots automatically. 

The IV/CV analysis is in a very early development stage, and does not include the fits to extract the depletion voltage from the CV measurements or temperature scaling of the current yet. 
