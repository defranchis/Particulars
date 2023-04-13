{
  gSystem->Load("TCTAnalyse.dll"); // load the dll library
   PSTCT stct("C:/Users/pcdttp04/cernbox/Results/TCT_Tests/Final_Setup_Calibration/Areascan_N4791_10_300um_400V_1kHz_Laser2006mV",10,2); // measurement file
      // 1st parameter : file_name is the name of the file
      // 2nd parameter : set the scale such that signal start at t=0;
      // 3rd parameter : Byte order (little/big endian), default  =2
  stct.CorrectBaseLine();   // Correction for the DC offset, uses the data before t=0t
  stct.PrintInfo();           // Information about the read data

 TCanvas res1("Example","Example",1200,800);
  wf.DrawMode=true;
 // res.Divide(1,2);

  //res.cd(1);
  stct.GetHA(0,30,0,0,0,0).Draw(); // plot the first waveform takens
                                  // parameters ch, x, y, z, U1, U2 - all indexes
  histo=stct.GetHA(0,30,0,30,0,0);
  histo->SetLineColor(2);
  histo->DrawCopy("SAME");             // plot the first waveform with x index =0

  //res.cd(2);
  TCanvas res2("Focusscan","Focusscan",900,600);
  wf.DrawMode=true;
      const Int_t NRGBs = 5;
    const Int_t NCont = 255;

    Double_t stops[NRGBs] = { 0.00, 0.34, 0.61, 0.84, 1.00 };
    Double_t red[NRGBs]   = { 0.00, 0.00, 0.87, 1.00, 0.51 };
    Double_t green[NRGBs] = { 0.00, 0.81, 1.00, 0.20, 0.00 };
    Double_t blue[NRGBs]  = { 0.51, 1.00, 0.12, 0.00, 0.00 };
    TColor::CreateGradientColorTable(NRGBs, stops, red, green, blue, NCont);
    gStyle->SetNumberContours(NCont);
  CCE1=stct.Draw(0,0,2,0,0,0,14,26);// Draw 2D plot of integral  (0,1,... XZ, 0,0, ...XY), (0,0,0,... CCE; 0,0,1... max amp; 0,0,2,... min amp), last two numbers are integration windows
  // the numbers are: Int_t ch; channel number, Int_t stype (XZ or XY etc), Int_t mode (CCE, Ampl...), Int_t v1,v2,v3; indexes of the remaining three parameters (order always follows x,y,z,U1,U2), INt_t tlow, thi ;Integration window

    const TH1F* CCE = dynamic_cast<TH1F*>(CCE1->Clone());
  CCE->Scale(0.001); //-1,0 for negative DUT signal

  CCE->Draw("COLZ");
  CCE->GetXaxis()->SetTitle("Position along x-axis [#mum]");
  CCE->GetYaxis()->SetTitle("Position along z-axis [#mum]");
  CCE->GetZaxis()->SetTitle("Collected Charge [a.u.]");
  CCE->GetXaxis()->SetTitleSize(0.055);
  CCE->GetYaxis()->SetTitleSize(0.055);
  CCE->GetZaxis()->SetTitleSize(0.055);
  CCE->GetXaxis()->SetLabelSize(0.045);
  CCE->GetYaxis()->SetLabelSize(0.045);
  CCE->GetZaxis()->SetLabelSize(0.045);
  CCE->GetZaxis()->SetTitleOffset(0.6);
  CCE->GetXaxis()->SetTitleOffset(0.8);
  CCE->GetYaxis()->SetTitleOffset(1.);
  CCE->SetTitle(" ");
 // CCE->SetMinimum(-5000);
  CCE->SetStats(0);
  // X=direction of metalization crossing during focus find
  // Z=distance of the laser to the sample
  // note the sharp transition when crossing the metal is where the focus is the best


}


