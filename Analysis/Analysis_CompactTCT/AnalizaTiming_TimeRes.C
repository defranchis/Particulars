{
  gStyle->SetOptFit();
  TH1F lhis;
  TH1F *temp;
  TCanvas *TimRes=new TCanvas("Resolution","Resolution",800,1000);;
  Char_t label[100];
  TimRes->Divide(2,3);
  
   Float_t *Res=new Float_t [VoltageListNum];
   Float_t *ResDUT=new Float_t [VoltageListNum];
   Float_t *Jit1=new Float_t [VoltageListNum];
   Float_t *Jit2=new Float_t [VoltageListNum];
   Float_t *t1=new Float_t [VoltageListNum];
   Float_t *t2=new Float_t [VoltageListNum];
 Float_t VoltageListPos[200];

  for(int k=0;k< VoltageListNum; k++)
    {

       VoltageListPos[k]=VoltageList[k]*-1;
      TimRes->cd(1);
      if(k==0) sigma_t[k]->Draw(); else sigma_t[k]->Draw("SAME");
      TimRes->cd(2);
      if(k==0) 
	{
	  lhis.Draw(); 
	  lhis->GetXaxis()->SetLabelSize(0); 
	  lhis->GetYaxis()->SetLabelSize(0); 
	}
      sprintf(label,"V_{bias}=%d",VoltageList[k]);
      sigma_t[k]->GetFunction("gau")->SetLineColor(k+1);
      DrawLabel(0.3,0.9-k*0.05,label,0.055,k+1);
      Res[k]=sigma_t[k]->GetFunction("gau")->GetParameter(2); 

      TimRes->cd(3);
      sigma_j1[k]->GetFunction("gau")->SetLineColor(k+1);
      if(k==0) sigma_j1[k]->Draw(); else sigma_j1[k]->Draw("SAME");
      Jit1[k]=sigma_j1[k]->GetFunction("gau")->GetParameter(2); 

      TimRes->cd(4);
      sigma_j2[k]->GetFunction("gau")->SetLineColor(k+1);
      if(k==0) sigma_j2[k]->Draw(); else sigma_j2[k]->Draw("SAME");
      Jit2[k]=sigma_j2[k]->GetFunction("gau")->GetParameter(2); 

      TimRes->cd(5);
      sigma_t1[k]->GetFunction("gau")->SetLineColor(k+1);
      if(k==0) sigma_t1[k]->Draw(); else sigma_t1[k]->Draw("SAME");
      t1[k]=sigma_t1[k]->GetFunction("gau")->GetParameter(2); 

      TimRes->cd(6);
      sigma_t2[k]->GetFunction("gau")->SetLineColor(k+1);
      if(k==0) sigma_t2[k]->Draw(); else sigma_t2[k]->Draw("SAME");
      t2[k]=sigma_t2[k]->GetFunction("gau")->GetParameter(2); 
    }

 
  TCanvas *TimRes1=new TCanvas("resolution vs voltage","resolution vs voltage",800,1000);
  TimRes1->Divide(2,3);
 
   TimRes1->cd(1);
   TGraph *ResG=new TGraph(VoltageListNum,VoltageListPos,Res);
   SetStyle(ResG, 1, 1, 1, 20);
   ResG->SetTitle("Time resolution");
   ResG->GetXaxis()->SetTitle("V_{bias} [V]");   
   ResG->GetYaxis()->SetTitle("#sigma_{} [ns]");      
   ResG->GetYaxis()->SetTitleOffset(1.1);   
   ResG->Draw("APL");

   TimRes1->cd(2);
   for(int kk=0;kk<VoltageListNum;kk++) ResDUT[kk]=sqrt(Res[kk]*Res[kk]-0.026*0.026);
   TGraph *ResDUTG=new TGraph(VoltageListNum,VoltageListPos,ResDUT);
   ResDUTG->SetTitle("Time resolution DUT");
   ResDUTG->GetXaxis()->SetTitle("V_{bias} [V]");   
   ResDUTG->GetYaxis()->SetTitle("#sigma_{} [ns]");      
   ResDUTG->GetYaxis()->SetTitleOffset(1.1);   
   SetStyle(ResDUTG, 1, 1, 2, 21);
   ResDUTG->Draw("APL");


   TimRes1->cd(3);
   TGraph *Jit1G=new TGraph(VoltageListNum,VoltageListPos,Jit1);
   Jit1G->SetTitle("Jitter reference");
   Jit1G->SetTitle("Time resolution");
   Jit1G->GetXaxis()->SetTitle("V_{bias} [V]");   
   Jit1G->GetYaxis()->SetTitle("#sigma_{} [ns]");      
   Jit1G->GetYaxis()->SetTitleOffset(1.1);   
   SetStyle(Jit1G, 1, 1, 1, 20);
   Jit1G->Draw("APL");

   TimRes1->cd(4);
   TGraph *Jit2G=new TGraph(VoltageListNum,VoltageListPos,Jit2);
   SetStyle(Jit2G, 1, 1, 2, 21);
   Jit2G->SetTitle("Time resolution");
   Jit2G->GetXaxis()->SetTitle("V_{bias} [V]");   
   Jit2G->GetYaxis()->SetTitle("#sigma_{} [ns]");      
   Jit2G->GetYaxis()->SetTitleOffset(1.1);   
   Jit2G->SetTitle("Jitter DUT");
   Jit2G->Draw("APL");

   TimRes1->cd(5);
   TGraph *Tim1G=new TGraph(VoltageListNum,VoltageListPos,t1);
   Tim1G->SetTitle("Delta Time 1");
   SetStyle(Tim1G, 1, 1, 1, 20);
   Tim1G->Draw("APL");

   TimRes1->cd(6);
   TGraph *Tim2G=new TGraph(VoltageListNum,VoltageListPos,t2);
   SetStyle(Tim2G, 1, 1, 2, 21);
   Tim2G->SetTitle("Delta Time 2");
   Tim2G->Draw("APL");


}

