{
  gStyle->SetOptFit();
  TH1F *temp;
   TCanvas *SigNoi=new TCanvas("signal","signal",800,1000);
   SigNoi->Divide(2,3);
   Float_t *MPV1=new Float_t [VoltageListNum];
   Float_t *MPV2=new Float_t [VoltageListNum];
   Float_t *Noi1=new Float_t [VoltageListNum];
   Float_t *Noi2=new Float_t [VoltageListNum];
   Float_t *RT1=new Float_t [VoltageListNum];
   Float_t *RT2=new Float_t [VoltageListNum];

   Float_t VoltageListPos[200];


  for(int k=0;k< VoltageListNum; k++)
    {
      VoltageListPos[k]=VoltageList[k]*-1;
      SigNoi->cd(1);
      shis1[k]->GetFunction("la")->SetLineColor(k+1);
      if(k==0) shis1[k]->Draw(); else shis1[k]->Draw("SAME");
      MPV1[k]=shis1[k]->GetFunction("la")->GetParameter(1);    

      SigNoi->cd(2);
      shis2[k]->GetFunction("la")->SetLineColor(k+1);
      if(k==0) shis2[k]->Draw(); else shis2[k]->Draw("SAME");
      MPV2[k]=shis2[k]->GetFunction("la")->GetParameter(1);    

      SigNoi->cd(3);
      nhis1[k]->GetFunction("gau")->SetLineColor(k+1);
      if(k==0) nhis1[k]->Draw(); else nhis1[k]->Draw("SAME");
      Noi1[k]=nhis1[k]->GetFunction("gau")->GetParameter(2);    

      SigNoi->cd(4);
      nhis2[k]->GetFunction("gau")->SetLineColor(k+1);
      if(k==0) nhis2[k]->Draw(); else nhis2[k]->Draw("SAME");
      Noi2[k]=nhis2[k]->GetFunction("gau")->GetParameter(2);    

      SigNoi->cd(5);
      if(k==0) ahis1[k]->Draw(); else ahis1[k]->Draw("SAME");

      SigNoi->cd(6);
      if(k==0) ahis2[k]->Draw(); else ahis2[k]->Draw("SAME");

      RT1[k]=rtime1[k]->GetMean();
      RT2[k]=rtime2[k]->GetMean();

    }

 TCanvas *SigNoi1=new TCanvas("signal vs voltage","signal vs voltage",800,1000);
 SigNoi1->Divide(2,3);
 
   SigNoi1->cd(1);
   TGraph *MPV1G=new TGraph(VoltageListNum,VoltageListPos,MPV1);
   SetStyle(MPV1G, 1, 1, 1, 20);
   MPV1G->SetTitle("MPV 1[V]");
   MPV1G->Draw("APL");

   SigNoi1->cd(2);
   TGraph *MPV2G=new TGraph(VoltageListNum,VoltageListPos,MPV2);
   SetStyle(MPV2G, 1, 1, 2, 21);
   MPV2G->SetTitle("MPV 2[V]");
   MPV2G->Draw("APL");

   SigNoi1->cd(3);
   TGraph *NOI1G=new TGraph(VoltageListNum,VoltageListPos,Noi1);
   SetStyle(NOI1G, 1, 1, 1, 20);
   NOI1G->SetTitle("Noise 1[V]");
   NOI1G->Draw("APL");

   SigNoi1->cd(4);
   TGraph *NOI2G=new TGraph(VoltageListNum,VoltageListPos,Noi2);
   SetStyle(NOI2G, 1, 1, 2, 21);
   NOI2G->SetTitle("Noise 2[V]");
   NOI2G->Draw("APL");

   SigNoi1->cd(5);
   TGraph *RT1G=new TGraph(VoltageListNum,VoltageListPos,RT1);
   SetStyle(RT1G, 1, 1, 1, 20);
   RT1G->SetTitle("rise time 1 [ns]");
   RT1G->Draw("APL");

   SigNoi1->cd(6);
   TGraph *RT2G=new TGraph(VoltageListNum,VoltageListPos,RT2);
   SetStyle(RT2G, 1, 1, 2, 21);
   RT2G->SetTitle("rise time 2 [ns]");
   RT2G->Draw("APL");

}
