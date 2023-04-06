

{
  #include "TGraph.h"
  
  gSystem->Load("TCTAnalyse.dll");
  /*
  * 
  ------------------------------------
  * Specify filenames, voltage lists, CFD fractions, cuts and plotting/fitting parameters
  * at the beginning of this document.
  * For specifying fit parameters for MPV determination scroll down to histogram fitting.
  * -----------------------------------
  * *_bin: number of bins for histogram
  * *_val: plotting range for histogram
  * *_lim: time windows for sampling
  * *_fit: fit range
  * ----------------------------------
  * Take into account the recommended bin/x-axis ratio in the comments
  * If the code doesn't work on first try, de-comment the last part
  * of this code (the printing to file and terminal) and try again.
  * Once most fits work properly the printing works as well!
  */


  //gSystem->Load("TCTAnalyse.dll");
  gStyle->SetFillColor(0);
  gStyle->SetOptFit(111);
  gROOT->SetStyle("Plain");

  Char_t *filehead = "N4791_10_LR_300um_400_253_230331_Laser";
  Char_t *filetail = "mV_1500ev.rwf";

  Char_t filename[100];

  // Voltage list, their number and number of recorded events
  // per voltage needs to be updated for each measurement



   Float_t VoltageList[] = {2640,2475,2310,2178,2079,1980,1914};
  Int_t VoltageListNum =7;
  Float_t event_num = 1500;

  // CFD fractions
  // constant fraction of the pulse height used for determining the signal threshold
        Float_t Frac1 = 0.3;


    // Pedestal correction - set area for determination (area w/o signal)
    Float_t cm_max = -2, cm_min = -10;

    // Cuts concerning signal height (determine lower cut using ahis)
    Float_t HARD_CH1_LO = 30, HARD_CH1_HI = 1300;

    // Signal Spectrum (100bins/0.5V)
    Float_t his1_bin = 200,  his1_val1 = 50, his1_val2 = 1200, his1_lim1 = -10, his1_lim2 = 20;

   // Collected Charge Spectrum 
    Float_t chis_bin = 500,  chis_val1 = 0, chis_val2 = 5000;

    // Noise (50bins/0.2ns or 50bins/0.02ns)
    Float_t n_bin = 100, n_val1 = 1, n_val2 = 50, n_lim1 = -10, n_lim2 = -2;
    Float_t n_fit1 = 2, n_fit2 = 40;


    //exit(0);
    ////////////////////////////////////////////////////////////////////////

    // General variables used in the script
    Float_t time1,tresh1, dt;
    Float_t time11, time21, time12, time22;
    Int_t Ch1=0, fbin1,   ok = 0;
    Float_t Ileak[100], Volt[100], CCE[100], CCE3[100];
    //Float_t MPV[]={0.75,0.4,0.4,0.3,0.3,0.3,0.4,0.2,0.2,0.2,0.15,0.15};
    Float_t MPV[]={800, 750, 200,200, 100, 500, 500, 400, 200, 300, 150, 150, 120, 100,50,50,100,100,100,100,100,100,100,100,100,100,100,100};

    // Book histograms ///
    TH1F *sigma_t1[20]; // ToA first
    TH1F *Dt1[20];
    TH1F *nhis1[20]; //noise spectrum first
    TH1F *shis1[20]; //signal spectrum sampled at Vmax for the first detector
    TH1F *ahis1[20]; //average singal shape from the first detector
    TH1F *cchis[20]; // Collected charge

    // Book Functions //
    TF1 *p2 = new TF1("p2", "pol2", 0, 18); //linear functions for jitter measurements
    TF1 *p1 = new TF1("p1", "pol1", 0, 18); //linear functions for jitter measurements
    TF1 *la = new TF1("la", langaufun, 0.02, 1, 4); //spectrum landau function
    TF1 *gau = new TF1("gau", "gaus", -5, 5); //spectrum gauss function

    // Book classes
    MultiWF *aa[20];

    TH1F *his1 = new TH1F();

    // Loop over many files
    for(int i = 0; i < VoltageListNum; i++)
    {
      //if(i < 4){HARD_CH2_LO = 0.15;}
      //else{HARD_CH2_LO = 0.06;}
      sprintf (filename, "%s%3.0f%s", filehead, VoltageList[i], filetail);

      printf ("Reading file: %s \n", filename);
      aa[i] = new MultiWF (filename, -10, 4);

      Ileak[i] = TMath::Abs(aa[i]->GetI());
      Volt[i] = TMath::Abs(VoltageList[i]);

      // Time of Arrival (ToA)
      sigma_t1[i] = new TH1F("ToA 1", "ToA 1", toa1_bin, toa1_val1, toa1_val2);
      sigma_t1[i]->GetXaxis()->SetTitle("Time [ns]");  sigma_t1[i]->GetYaxis()->SetTitle("entries");
      
      cchis[i] = new TH1F("CCE", "CCE", chis_bin, chis_val1, chis_val2);
      cchis[i]->GetXaxis()->SetTitle("Collected Charge [a.u.]");  cchis[i]->GetYaxis()->SetTitle("Entries");

      Dt1[i] = new TH1F("Dt1","Dt1",100,-1,1);
   
   // pedestal correction - offset signal scale to match 0 without signal
      aa[i]->CCmode = 1;
      aa[i]->Weight = 1;//0.001;
      aa[i]->cm_maxt = cm_max;
      aa[i]->cm_mint = cm_min;

      //if (i<3){HARD_CH1_LO = 0.2;}
      //else{HARD_CH1_LO = 0.1;}

      // Loop over all events
      for(int j=0;j<aa[i]->GetEvents();j++)
      {
        aa[i]->GetNextEvent();
        his1 = aa[i]->hisa[Ch1]; // all events for channel 1

        // Determination ToA - first
        tresh1 = his1->GetMaximum()*Frac1; //maximum of the values of the first channel times fraction
        fbin1 = (his1)->FindFirstBinAbove(tresh1);
        time11 = (his1)->GetXaxis()->GetBinCenter(fbin1);
        time12 = (his1)->GetXaxis()->GetBinCenter(fbin1-1);
        time1 = (time11 - time12)/(his1->GetBinContent(fbin1) - his1->GetBinContent(fbin1 - 1))*(tresh1 - his1->GetBinContent(fbin1 - 1)) + time12;
        //printf("%d,%d time1=%f(%f)  \n",i,j,time1,tresh1);

        if (tresh1/Frac1 > HARD_CH1_LO && tresh1/Frac1 < HARD_CH1_HI)
        { 
          /// Check if Bin number for integration window are correct. If the signal was shifted, adapt them accordingly!
          sigma_t1->Fill(time1)
          if (i==0){
          CCE1= his1->Integral(280,440);
          }
          elif (i>0 && i<=5){
            CCE1= his1->Integral(280,440);
          }
          elif (i>5){
             CCE1= his1->Integral(280,440);
          }
          cchis[i]->Fill(CCE1*0.08); /// Factor depends on oscilloscope settings, usually 0.08 ns/bin with 1250 bins on 100ns
          ok=1;
         // printf("%d,%d CCE=%f  \n",i,j,CCE1);
        } else ok=0;


      }
      printf("-------------------------------------------------------------------\n");
      int c=i+1;
      if (c > 9){c++;} //graph colours

      // noise histogram
      nhis1[i]=aa[i]->PHSpecter(1, n_bin, n_val1, n_val2, n_lim1, n_lim2);

      gau->SetRange(n_fit1, n_fit2);
      nhis1[i]->SetLineColor(c);
      nhis1[i]->Fit("gau", "R");

      // signal spectrum histogram fitting - MPV
      shis1[i]=aa[i]->PHSpecter(1,his1_bin,his1_val1,his1_val2,his1_lim1,his1_lim2);
      shis1[i]->SetTitle("Spectrum 1");
      shis1[i]->SetLineColor(c);


      ////////////////////// HISTOGRAM FITTING ///////////////////////
      //////////////////Change Fit Parameters here//////////////////
      // Start Parameters

      la->SetParameter(0, 0.057);
      la->SetParameter(2, 62);
      la->SetParameter(3, -0.009);

      // shis1

      la->SetParameter(1, 250);
      la->SetRange(20, 1000);

      shis1[i]->Fit("la","R");
    
      gau->SetRange(200, 5000);
      cchis[i]->Fit("gau","R");

      // average histograms
      aa[i]->SelectPlot(0);
      ahis1[i]=aa[i]->Average(1,event_num);
      CCE[i]=ahis1[i]->Integral(280,440)*0.08;
      ahis1[i]->SetTitle("Average histogram 1");
      printf("here");
     // Int_t n=ahis1[i]->GetNbinsX();
      //printf("Nbins %d \n", n);

/*
  /// For printing out the average waveform into txt files for further analysis
      Int_t n = ahis1[i]->GetNbinsX();
      for (Int_t j=1; j<=n; j++) {
       // printf("%g %g\n",
         //       (ahis1[i]->GetBinLowEdge(j)+ahis1[i]->GetBinWidth(j))/2,
           //     ahis1[i]->GetBinContent(j));
        gInterpreter->ProcessLine(Form("((TH1F *)0x%lx)->Print(\"all\"); >ahisDUT_%3.0f.txt", ahis1[i], VoltageList[i]));
      }
*/
    
    }
    // de-comment here
    //

    // print to terminal
    printf("Num\tVoltage\tIleak[nA]\tCCE[a.u.]\tCCE2[a.u.]\tMPV[mV]\t\tNoise[mV]\n");
    for(int ii=0;ii<VoltageListNum;ii++) printf("%d\t%d\t%e\t%e\t%f\t%f\t%f\n",ii,Volt[ii],Ileak[ii],CCE[ii],cchis[ii]->GetFunction("gau")->GetParameter(1),shis1[ii]->GetFunction("la")->GetParameter(1),nhis1[ii]->GetFunction("gau")->GetParameter(2));


//print to file

    char buf[0x100];
    Float_t nam = Frac1 * 100;
    snprintf(buf, sizeof(buf), "file300um_CFD_%2.0f.csv", nam);
    FILE *f = fopen(buf, "w+");
     if (f == NULL)
    {
      printf("Error opening file!\n");
      exit(1);
    }
       fprintf(f,"Num;Voltage;Ileak[nA];CCE[a.u.];CCE2[a.u.];CCE2err[a.u.];MPV[mV];Noise[mV]\n");
    for(int ii=0;ii<VoltageListNum;ii++) fprintf(f,"%d;%d;%e;%e;%f;%f;%f;%f\n",ii,Volt[ii],Ileak[ii],CCE[ii],cchis[ii]->GetFunction("gau")->GetParameter(1),cchis[ii]->GetFunction("gau")->GetParError(1),shis1[ii]->GetFunction("la")->GetParameter(1),nhis1[ii]->GetFunction("gau")->GetParameter(2));
    fclose(f);




}

