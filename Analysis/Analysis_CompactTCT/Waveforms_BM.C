{gSystem->Load("TCTAnalyse.dll");
  /*
  * TIMING ANALYSIS for TIMELESS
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

  // Choose if you want to loop through different CFD values or specify
  // CFD value below
  // 0: only one loop, fixed values
  // 1: loops same CFD values for both sensors
  // 2: loops through all combinations (caution - takes very long)
  Int_t loopyloop = 0;


	// Specify filename W1_type10_2x2_-200_295_220209
  //Char_t *filehead = "/media/monty/D/Timing/Measurements/LGAD_LGAD/W9_Se5_35um/W9_Se5_35um_-";
  //Char_t *filehead = "/disk1/DocumentsExtra/Timing/Measurements/LGAD_LGAD/Arrays/W1_type10_2x2/W1_type10_2x2_-";
  //gSystem->Load("TCTAnalyse.dll");
  gStyle->SetFillColor(0);
  gStyle->SetOptFit(111);
  gROOT->SetStyle("Plain");

  Char_t *filehead = "N4791_10_LR_300um_330_253_230320_Laser";
  Char_t *filetail = "mV_1500ev.rwf";

  Char_t filename[100];

  // Voltage list, their number and number of recorded events
  // per voltage needs to be updated for each measurement
  //Float_t VoltageList[] = {240,230,220,210,200};


   Float_t VoltageList[] = {1650,1749,1848,1851,1947,2046};
  Int_t VoltageListNum =6;
  Float_t event_num = 1500;


        Float_t Frac1 = 0.3, Frac2 = 0.3;
  
    // Pedestal correction - set area for determination (area w/o signal)
    Float_t cm_max = -2, cm_min = -10;

    // Cuts concerning signal height (determine lower cut using ahis) 
    Float_t HARD_CH1_LO = 20, HARD_CH1_HI = 1500, HARD_CH2_LO = 20, HARD_CH2_HI =1100;

    // Signal Spectrum (100bins/0.5V)
    Float_t his1_bin = 400,  his1_val1 = 0, his1_val2 = 1400, his1_lim1 = -10, his1_lim2 = 300;
    Float_t his2_bin = 300, his2_val1 = 0, his2_val2 = 1100, his2_lim1 = -10, his2_lim2 = 300;

    // Time of Arrival (ToA) - (250bins/1ns)
    // here the window should be narrowed to where the signals actually are (look @ ahis)
    Float_t toa1_val1 = 10, toa1_val2 = 200, toa1_bin = 250;
    Float_t toa2_val1 = 10, toa2_val2 = 200, toa2_bin = 250;

    // Noise (50bins/0.2ns or 50bins/0.02ns)
    Float_t n_bin = 100, n_val1 = 2, n_val2 = 100, n_lim1 = -10, n_lim2 = -3;
    Float_t n_fit1 = 2, n_fit2 =80;

   // Signal Spectrum (100bins/0.5V)
    Float_t chis1_bin = 500,  chis1_val1 = 0, chis1_val2 = 10000;
    Float_t chis2_bin = 500,  chis2_val1 = 0, chis2_val2 = 15000;

    //exit(0);
    ////////////////////////////////////////////////////////////////////////

    // General variables used in the script
    Float_t time1, time2, tresh1, tresh2, dt;
    Float_t time11, time21, time12, time22;
    Int_t Ch1=0, Ch2=1, fbin1, fbin2,  ok = 0;
    Float_t Ileak[100], Volt[100];

   //Float_t MPV[]={0.75,0.4,0.4,0.3,0.3,0.3,0.4,0.2,0.2,0.2,0.15,0.15};
    Float_t MPV[]={1500,1200,1000,800, 750, 200,200, 100, 500, 500, 400, 200, 300, 150, 150, 120, 100,50,50,100,100,100};

    // Book histograms ///
    TH1F *sigma_t1[20]; // ToA first
    TH1F *sigma_t2[20]; // ToA second
    TH1F *Dt1[20];
    TH1F *Dt2[20];
    TH1F *nhis1[20]; //noise spectrum first
    TH1F *nhis2[20]; //noise spectrum second
    TH1F *shis1[20]; //signal spectrum sampled at Vmax for the first detector
    TH1F *shis2[20]; //signal spectrum sampled at Vmax for the second detector
    TH1F *ahis1[20]; //average singal shape from the first detector
    TH1F *ahis2[20]; //average singal shape from the second detector
    TH1F *cchis1[20]; // Collected charge
    TH1F *cchis2[20]; // Collected charge

    // Book Functions //
    TF1 *p2 = new TF1("p2", "pol2", 0, 18); //linear functions for jitter measurements
    TF1 *p1 = new TF1("p1", "pol1", 0, 18); //linear functions for jitter measurements
    TF1 *la = new TF1("la", langaufun, 0.02, 1, 4); //spectrum landau function
    TF1 *gau = new TF1("gau", "gaus", -5, 5); //spectrum gauss function

    // Book classes
    MultiWF *aa[20];

    TH1F *his1 = new TH1F();
    TH1F *his2 = new TH1F();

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
      sigma_t1[i]->GetXaxis()->SetTitle("time [ns]");  sigma_t1[i]->GetYaxis()->SetTitle("entries");
      sigma_t2[i] = new TH1F("ToA 2", "ToA 2", toa2_bin, toa2_val1, toa2_val2);
      sigma_t2[i]->GetXaxis()->SetTitle("time [ns]");  sigma_t2[i]->GetYaxis()->SetTitle("entries");

      Dt1[i] = new TH1F("Dt1","Dt1",100,-1,1);
      Dt2[i] = new TH1F("Dt2","Dt2",100,-1,1);

      cchis1[i] = new TH1F("CCE1", "CCE1", chis1_bin, chis1_val1, chis1_val2);
      cchis1[i]->GetXaxis()->SetTitle("Collected Charge [mVns]");  cchis1[i]->GetYaxis()->SetTitle("Entries");
      cchis2[i] = new TH1F("CCE2", "CCE2", chis2_bin, chis2_val1, chis2_val2);
      cchis2[i]->GetXaxis()->SetTitle("Collected Charge [mVns]");  cchis2[i]->GetYaxis()->SetTitle("Entries");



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
        his2 = aa[i]->hisa[Ch2]; // all events for channel 2
        // Determination ToA - first
        tresh1 = his1->GetMaximum()*Frac1; //maximum of the values of the first channel times fraction
        fbin1 = (his1)->FindFirstBinAbove(tresh1);
        time11 = (his1)->GetXaxis()->GetBinCenter(fbin1);
        time12 = (his1)->GetXaxis()->GetBinCenter(fbin1-1);
        time1 = (time11 - time12)/(his1->GetBinContent(fbin1) - his1->GetBinContent(fbin1 - 1))*(tresh1 - his1->GetBinContent(fbin1 - 1)) + time12;


        if (tresh1/Frac1 > HARD_CH1_LO && tresh1/Frac1 < HARD_CH1_HI)
        { 
          sigma_t1->Fill(time1)
          if (i<3){
          CCE1= his1->Integral(280,440);
          }
          else {
            CCE1= his1->Integral(280,440);
          }
          cchis1[i]->Fill(CCE1*0.08);
          ok=1;
          printf("%d,%d CCE1=%f  \n",i,j,CCE1*0.08);
        } else ok=0;

        // Determination ToA - second
        tresh2 = (his2)->GetMaximum()*Frac2;
        fbin2 = (his2)->FindFirstBinAbove(tresh2);
        time21 = (his2)->GetXaxis()->GetBinCenter(fbin2);
        time22 = (his2)->GetXaxis()->GetBinCenter(fbin2 - 1);
        time2 = (time21 - time22)/(his2->GetBinContent(fbin2)-his2->GetBinContent(fbin2 - 1))*(tresh2 - his2->GetBinContent(fbin2 - 1)) + time22;

        // Determination jitter & risetime - second
        if (tresh2/Frac2 > HARD_CH2_LO && tresh2/Frac2 < HARD_CH2_HI)
        { 
          sigma_t2->Fill(time2)
          CCE2= his2->Integral(0,1250);
          cchis2[i]->Fill(CCE2*0.08);
          ok=1;
          printf("%d,%d CCE2=%f  \n",i,j,CCE2*0.08);
        } else ok=0;
      }
      printf("-------------------------------------------------------------------\n");
      int c=i+1;
      if (c > 9){c++;} //graph colours


      if (c+2>9){c++;c++;}


      // noise histogram
      // parameters(normalization, no.bins, next 2 histogram limits, next 2 time window of sampling)
      aa[i]->SelectPlot(0);
      nhis1[i]=aa[i]->PHSpecter(1, n_bin, n_val1, n_val2, n_lim1, n_lim2);
      aa[i]->SelectPlot(1);
      nhis2[i]=aa[i]->PHSpecter(1, n_bin, n_val1, n_val2, n_lim1, n_lim2);
      gau->SetRange(n_fit1, n_fit2);
      nhis1[i]->SetLineColor(c);
      nhis2[i]->SetLineColor(c+2);
      nhis1[i]->Fit("gau", "R");
      nhis2[i]->Fit("gau", "R");

      // signal spectrum histogram fitting - MPV
      aa[i]->SelectPlot(0);
      shis1[i]=aa[i]->PHSpecter(1,his1_bin,his1_val1,his1_val2,his1_lim1,his1_lim2);
      shis1[i]->SetTitle("Spectrum 1");
      aa[i]->SelectPlot(1);
      shis2[i]=aa[i]->PHSpecter(1,his2_bin,his2_val1,his2_val2,his2_lim1,his2_lim2);
      shis2[i]->SetTitle("Spectrum 2");
      shis1[i]->SetLineColor(c);
      shis2[i]->SetLineColor(c+2);




      ////////////////////// HISTOGRAM FITTING ///////////////////////
      //////////////////Change Fit Parameters here//////////////////
      // Start Parameters

      la->SetParameter(0, 0.057);
      la->SetParameter(2, 62);
      la->SetParameter(3, -0.029);

      // shis1

      gau->SetParameter(1, 300);
      gau->SetRange(20, 1200);

      shis1[i]->Fit("gau","R");

      // shis2
      la->SetParameter(0, 0.0083);
      la->SetParameter(2,100);
      la->SetParameter(3, -0.031);
      if (i<6){
      gau->SetRange(0, 600);
      gau->SetParameter(1,150);}

      else {
        gau->SetRange(0,60);
      gau->SetParameter(1,300);}
      //if (i<2){la->SetParameter(1,0.2);}
      //else{la->SetParameter(1,0.2);}


      /////////////////////////////////////////////////////////////////

     // shis2[i]->Rebin(2);
      shis2[i]->Fit("gau","R");

      gau->SetRange(0, 5000);
      cchis1[i]->Fit("gau","R");
      gau->SetRange(0,15000);
      cchis2[i]->Fit("gau","R");



      // average histograms
      aa[i]->SelectPlot(0);
      ahis1[i]=aa[i]->Average(1,event_num);
      ahis1[i]->SetTitle("Average histogram 1");
      aa[i]->SelectPlot(1);
      ahis2[i]=aa[i]->Average(1,event_num);
      ahis2[i]->SetTitle("Average histogram 2");
      ahis1[i]->SetLineColor(c);
      ahis2[i]->SetLineColor(c+2);

/*
      Int_t n = ahis2[i]->GetNbinsX();
      for (Int_t j=1; j<=n; j++) {
        printf("%g %g\n",
                (ahis2[i]->GetBinLowEdge(j)+ahis2[i]->GetBinWidth(j))/2,
                ahis2[i]->GetBinContent(j));
        gInterpreter->ProcessLine(Form("((TH1F *)0x%lx)->Print(\"all\"); >Waveforms/8e14/ahisDUT_8e14_%3.0f.txt", ahis2[i], VoltageList[i]));
      }*/

    }
    // de-comment here
    //
    
    // print to terminal
    TGraph *gIleak=new TGraph(VoltageListNum,Volt,Ileak);
    printf("DUT\n");
    printf("Num\tVoltage\tMPV[mV]\t\tNoise[mV]\tCCE[mVns]\n");
    for(int ii=0;ii<VoltageListNum;ii++) printf("%d\t%d\t%f\t%f\t%f\n",ii,Volt[ii],shis1[ii]->GetFunction("gau")->GetParameter(1),nhis1[ii]->GetFunction("gau")->GetParameter(2),
      cchis1[ii]->GetFunction("gau")->GetParameter(1));
    printf("Beam Monitor\n");
    printf("Num\tVoltage\tMPV[mV]\tNoise[mV]\tCCE[mVns]\n");
    for(int ii=0;ii<VoltageListNum;ii++) printf("%d\t%d\t%f\t%f\t%f\n",ii,Volt[ii],shis2[ii]->GetFunction("gau")->GetParameter(1),nhis2[ii]->GetFunction("gau")->GetParameter(2),
      cchis2[ii]->GetFunction("gau")->GetParameter(1));


    // print to file

    char buf[0x100];
    Float_t nam = Frac1 * 100;
    Float_t nam2 = Frac2 * 100;
    snprintf(buf, sizeof(buf), "file_SwDown_CFD_%2.0f_%2.0f_new2.csv", nam, nam2);
    FILE *f = fopen(buf, "w+");

    if (f == NULL)
    {
      printf("Error opening file!\n");
      exit(1);
    }
    //TGraph *gIleak=new TGraph(VoltageListNum,Volt,Ileak);
    fprintf(f,"DUT\n");
    fprintf(f,"Num;Voltage;Ileak;MPV[V];Noise[V];CCE[mVns];CCE_err[mVns]\n");
    for(int ii=0;ii<VoltageListNum;ii++)fprintf(f,"%d;%d;%e;%f;%f;%f;%f\n",ii,Volt[ii],Ileak[ii],shis1[ii]->GetFunction("gau")->GetParameter(1),nhis1[ii]->GetFunction("gau")->GetParameter(2),
      cchis1[ii]->GetFunction("gau")->GetParameter(1),cchis1[ii]->GetFunction("gau")->GetParError(1));

    fprintf(f,"Beam Monitor\n");
    fprintf(f,"Num;Voltage;MPV[V];MPVError[V];Noise[V];NoiseError[V];CCE[mVns];CCEError[mVns]\n");
    for(int ii=0;ii<VoltageListNum;ii++)fprintf(f,"%d;%d;%f;%f;%f;%f;%f;%f\n",ii,Volt[ii],
      shis2[ii]->GetFunction("gau")->GetParameter(1),
      shis2[ii]->GetFunction("gau")->GetParError(1),
      nhis2[ii]->GetFunction("gau")->GetParameter(2),
      nhis2[ii]->GetFunction("gau")->GetParError(2),
      cchis2[ii]->GetFunction("gau")->GetParameter(1),
      cchis2[ii]->GetFunction("gau")->GetParError(1)
);

    fclose(f);
    // de-comment here
    //
    




}

