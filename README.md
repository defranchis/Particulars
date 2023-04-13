Particulars Setup
===

The  **Particulars** setup is located in 28/2-026 and can be used to perform IV, CV and TCT measurements (irradiated) test structurs. 
This Git repository includes all software and analysis packages to perform measurement camapaigns with the setup (work in progress). The setup is still under construction/ improvements and currently runs only manually, no autmatic switching between measurement types is possible. 
There is a [_**Log**_](https://codimd.web.cern.ch/kpii-bL_TOuEeXpW3uj5Mw?both#) about the setup and measurement campaigns to be used for reference and planning. There will be an additional document featuring a more detailed How-To-Use and description of the setup soon. 

The Git repository is splitted in the DAQ software and the Analysis part. The code and software concerning the TCT measurements belongs in large parts to Particulars and is just collected here for a better overview. 

All necessary software and analysis is installed on the local computer (pcdttp04), which can be accessed remotely as well. The results are stored in a dedicated Particulars-folder within the SSD-results folder of HGSensor [**here**](https://cernbox.cern.ch/files/spaces/eos/user/h/hgsensor/HGCAL_test_results/Results_SSD/Particulars?items-per-page=1000&view-mode=resource-table&tiles-size=1&sort-by=mdate&sort-dir=desc). 