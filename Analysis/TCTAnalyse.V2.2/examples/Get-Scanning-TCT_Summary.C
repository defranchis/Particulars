{
  gSystem->Load("TCTAnalyse.dll"); // load the dll library
   PSTCT stct("C:/eos/user/f/frdetdev/Timing/Measurements/TCT_Tests/UIRAD_Standard/FocusScan_Top_W628_IRL42_400V_TDS_2",8,2); // measurement file
      // 1st parameter : file_name is the name of the file
      // 2nd parameter : set the scale such that signal start at t=0;
      // 3rd parameter : Byte order (little/big endian), default  =2
  stct.CorrectBaseLine();   // Correction for the DC offset, uses the data before t=0
  stct.PrintInfo();           // Information about the read data

 TCanvas res1("Example","Example",1200,800);
  wf.DrawMode=true;
 // res.Divide(1,2);

  //res.cd(1);
  stct.GetHA(0,50,0,0,0,0).Draw(); // plot the first waveform taken
                                  // parameters ch, x, y, z, U1, U2 - all indexes
  histo=stct.GetHA(0,20,0,0,0,0);
  histo->SetLineColor(2);
  histo->DrawCopy("SAME");             // plot the first waveform with x index =0

  //res.cd(2);

  // look at collected charge or Amp for Focusscan
  TCanvas res2("Focusscan","Focusscan",1200,800);
  wf.DrawMode=true;

  CCE=stct.Draw(0,1,0,0,0,0,60,80);
  CCE->Draw("COLZ");// Draw 2D plot of integral X,Z (0,1,... XZ, 0,0, ...XY), (0,0,0,... CCE; 0,0,1... max amp; 0,0,2,... min amp)
  CCE->GetXaxis()->SetTitle("Position across strips [#mum]");
  CCE->GetYaxis()->SetTitle("Laser Position [#mum]");
  CCE->GetZaxis()->SetTitle("Collected Charge [a.u.]");
  CCE->GetXaxis()->SetTitleSize(0.05);
  CCE->GetYaxis()->SetTitleSize(0.05);
  CCE->GetZaxis()->SetTitleSize(0.05);
  CCE->GetXaxis()->SetTitleOffset(0.95);
  CCE->GetYaxis()->SetTitleOffset(0.95);
  CCE->GetZaxis()->SetTitleOffset(0.95);
  CCE->SetTitle(" ");
 // CCE->SetMinimum(-5000);
  CCE->SetStats(0);
  // X=direction of metalization crossing during focus find
  // Z=distance of the laser to the sample
  // note the sharp transition when crossing the metal is where the focus is the best

 /*

/// Take a look at the individual pulses
 TCanvas res("Pulses","Pulses",1200,800);
  wf.DrawMode=true;
  //res.Divide(1,2);

  //res.cd(1);
  histo1=stct.GetHA(0,20,0,0,0,0);
  histo1->Draw(); // plot the first waveform taken
  histo2=stct.GetHA(0,30,0,0,0,0);
  histo2->SetLineColor(3);
  histo2->DrawCopy("SAME");
  histo3=stct.GetHA(0,40,0,0,0,0);
  histo3->SetLineColor(4);
  histo3->DrawCopy("SAME");                                  // parameters ch, x, y, z, U1, U2 - all indexes
  histo=stct.GetHA(0,50,0,0,0,0);
  histo->SetLineColor(2);
  histo->DrawCopy("SAME");             // plot the first waveform with x index =0
  histo3->GetXaxis()->SetTitle("Time [ns]");
  histo3->GetYaxis()->SetTitle("Amplitude [V]");
*/


/*
 //// Charge Collection as function of x & y plot
   TCanvas res4("CCE","CCE",1200,800);
  wf.DrawMode=true;
  //res.cd(2);
  CCE1=stct.Draw(0,0,0,0,0,0,20,40);
    const TH1F* CCE = dynamic_cast<TH1F*>(CCE1->Clone());
  CCE->Scale(1); //-1,0 for negative DUT signal

 // gStyle->SetPalette(56);
  CCE->Draw("COLZ");// Draw 2D plot of integral X,Z (0,1,... XZ, 0,0, ...XY), CCE
  CCE->GetXaxis()->SetTitle("Position across strips [#mum]");
  CCE->GetYaxis()->SetTitle("Position along strips [#mum]");
  CCE->GetZaxis()->SetTitle("Collected Charge [a.u.]");
  CCE->GetXaxis()->SetTitleSize(0.05);
  CCE->GetYaxis()->SetTitleSize(0.05);
  CCE->GetZaxis()->SetTitleSize(0.05);
  CCE->GetXaxis()->SetTitleOffset(0.95);
  CCE->GetYaxis()->SetTitleOffset(0.95);
  CCE->GetZaxis()->SetTitleOffset(0.95);
  CCE->SetMinimum(-50);
  //CCE->SetMaximum(3700);

 /// Amplitudes as function of x & y position
TCanvas res2("Amplitudes","Amplitudes",1200,800);
  wf.DrawMode=true;
  Amp1=stct.Draw(0,0,1,0,0,0,0,100);
  const TH1F* Amp = dynamic_cast<TH1F*>(Amp1->Clone());
  Amp->Scale(1.0); //-1,0 for negative DUT signal
  //gStyle->SetPalette(56);
  Amp->Draw("COLZ");// Draw 2D plot of integral X,Z (0,1,... XZ, 0,0, ...XY), max amp
  Amp->GetXaxis()->SetTitle("x-Position [#mum]");
  Amp->GetYaxis()->SetTitle("y-Position [#mum]");
  Amp->GetZaxis()->SetTitle("Maximum Amplitude [mV]");
  Amp->GetXaxis()->SetTitleSize(0.05);
  Amp->GetYaxis()->SetTitleSize(0.05);
  Amp->GetZaxis()->SetTitleSize(0.05);
  Amp->GetXaxis()->SetTitleOffset(0.95);
  Amp->GetYaxis()->SetTitleOffset(0.95);
  Amp->GetZaxis()->SetTitleOffset(0.95);
  Amp->SetMinimum(0);
  Amp->SetStats(0);
  Amp->SetTitle();
  */
/*
/// Plot pulses and Collected Charge in dependence of voltage
 MeasureWF *wf= stct->Projection(0,3,50,0,0,0,0, stct->NU1);
  wf->SetTemperatures(stct->T);

 TCanvas res3("Results","Results",1200,800);
 wf.DrawMode=true;
 res3.Divide(1,2);
 res3.cd(1);
 wf.DrawMulti(10,70,0, stct->NU1-1,1); //plot waveforms from -5 to 80 ns from voltage index 1 to 20 in steps of 3
 wf.GetXaxis().SetTitle("Time [ns]");
 wf.GetYaxis().SetTitle("Amplitude [V]");

 res3.cd(2);
 CCEV=wf.CCE(20,40); //plot current integral - charge integrated from 0 - 80 ns
 CCEV.GetXaxis().SetTitle("Voltage [V]");
 CCEV.GetYaxis().SetTitle("Collected Charge [a.u.]");
 CCEV.Draw();
*/

/*
//// For EDge-TCT- Scan: CCE vs Depth for different voltages


 TCanvas trial("CCEvsDepth","CCEvsDepth",1200,800);
 wf.DrawMode=true;


Int_t scanning_axis=0; 			//// 0=x; 1=y; 2=z;
Int_t channel=0;			/// used channel of oszi = channel+1
Int_t low=0;				/// limits for the integral of the waveform for collected charge
Int_t hi=80;
Int_t NU=stct->NU1-1;
Int_t numS=stct->Nx-1;
Int_t OS=stct->dx;
MeasureWF *wf[300];
TGraph *cc[300];
TLegend *legend=new TLegend(0.85,0.45,0.95,0.35);
Double_t U1[NU];

for(int j=0;j<=NU;j++)
 {
  wf[j]=stct->Projection(0,scanning_axis,0,0,0,j,0,numS);
  cc[j]=wf[j]->CCE(0,30);
  U1[j]=stct.U1.GetAt(j);
  legend->AddEntry(cc[j], Form("%d V",int(-U1[j])), "l");

 }

 for(int j=0;j<=NU;j++)
    {
      cc[j]->SetLineColor(j%8+1);
      if(j==0)
	{
	  cc[j].Draw("AL");
	  cc[j].GetHistogram()->GetXaxis()->SetTitle("Scanning distance [#mum]");
	  cc[j].GetHistogram()->GetYaxis()->SetTitle("Collected Charge [a.u.]");


	}
      else cc[j].Draw("L");
    }
legend->Draw();
*/


}


