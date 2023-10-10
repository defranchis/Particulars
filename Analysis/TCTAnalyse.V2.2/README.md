
TCT Analysis: Installation
===


All informations and downloads are from Particulars and collected from their [**homepage**](http://www.particulars.si/), copyright belongs to them. 

## Download
You can either download the necessary files through this GIT repository, or you can dowload the Analysis as a ZIP-file [**here**](http://particulars.si/TCTAnalyse/TCTAnalyse.V2.2.zip). 
Once downloaded extract it to the folder of your choice. The procedure of making a dll/sl library differs a little bit between different systems, thus there are two makefiles. One for windows makewin and the other for Linux and MacOS makeLinuxMac. Please follow the instuctions bellow to install and make it running. Please note that for Windows Visual Studio (Visual C++) is required, a free version can be found [**here**](http://www.microsoft.com/en-us/download/details.aspx?id=7873). For Linux and Mac the standard g++ compiler is used. 

## Compilation


 **Windows** 

1.) Extract the zip file to a folder where you want the software to reside.

2.) Compile with

     nmake -f makewin 

If you don't have a compiler a compiled version for Root 5.34.01 can be downloaded from [**here**](http://particulars.si/TCTAnalyse/examples/TCTAnalyse.dll).

3.) It should compile and produce the library stored lib/TCTAnalyse.dll . The library can be invoked inside root CINT as

     gSystem->Load("TCTAnalyse.dll");

It is recommended to put this line in the rootlogon.C file for auto-loading when starting root.

4.) Run examples for introduction

    gSystem->Load("TCTAnalyse.dll"); 
    .x examples/Get-TCT.C 

**Linux & MacOS**


1.) Extract the zip file to a folder where you want the software to reside.

2.) Compile with

      make -f makeLinuxMac_Root5 

for Root 5 or

      make -f makeLinuxMac_Root6 

for Root 6.

3.) It should compile and produce the library stored lib/TCTAnalyse.sl. The rest is the same as for Windows.


## Analysis

In order to run the analysis you need to have a running version of ROOT, you can find the installation including instructions [**here**](https://root.cern/install/).
To analyse TopTCT-Scans in order to find the focus (Focusscans) or to find the open area of the diodes (Areascans) the Get-Scanning-TCT_Basic.C script is available. 
It plots the maximum amplitude or the collected charge as a function of the x- and y- axis (for an areascan) or the x- and z-axis (for a focusscan). 
To run a quick analysis you need to adapt the following things: 
1.) File path and file name

2.) The CCE1=stct.Draw options. You can choose the correct measurement type (XZ for focus scan, XY for area scan), if amplitude or collected charge are plotted, and the correct integration window. The class index for the stct.Draw option is the following: 

TH2F * Draw(Int_t = 0, Int_t = 0, Int_t = 0, Int_t = 0, Int_t = 0, Int_t = 0, Float_t = 0, Float_t = 25)

      Int_t ch; channel number
      Int_t stype
        case: 0 -select x,y
         case: 1 - select x,z
         case: 2 - select x,U1
         case: 3 - select x,U2
         case: 4 - select y,z
         case: 5 - select y,U1
         case: 6 - select y,U2
         case: 7 - select z,U1
         case: 8 - select z,U2
         case: 9 - select U1,U2
        Int_t mode;
         mode =0 -> Integral
         mode =1 -> maximum signal
         mode =2 -> minimum signal
         mode =3 -> width of the signal
        Int_t v1,v2,v3; indexes of the remaining three parameters (order always follows x,y,z,U1,U2)
        Float_t tlow, thi; Time windos of the plots
     Example :
         //plot channel 0 of the, yz plot, with indexes x=0, U1=0, U2=0, in the time windows [0,20 ns]
         TH2F *plot=aa.Draw(0,4,0,0,0,0,0,20);
         plot->Draw("COLZ");



There are two other files available (Get-Scanning-TopTCT and Get-Scanning-TCT_Summary) where more plot options (collected charge plots, edge-TCT scans, voltage scans etc) are already implemented. Further explanations on the chosen options there can be found in the class index reference page of the TCT Analysis [**here**](http://www.particulars.si/TCTAnalyse/ClassIndex.html).

For the further CompactTCT analysis you only need the TCTAnalyse.sl/dll file, the analysis is described in the corresponding folder. 
