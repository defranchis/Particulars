Float_t ShiftScale(TH1F *his,Float_t Frac,Float_t Tresh)
{

  Float_t CFDt=TTime(his,Frac,0);
  Float_t CTt=TTime(his,Tresh,2);
  return CFDt-CTt;
}

Float_t TTime(TH1F *his,Float_t Frac, Int_t Type)
{
  Float_t time,time1,time2,tresh;
  Int_t fbin;
  if(Type==0) tresh=his->GetMaximum()*Frac; else tresh=Frac; 
  fbin=his->FindFirstBinAbove(tresh);
  time1=his->GetXaxis()->GetBinCenter(fbin);
  time2=his->GetXaxis()->GetBinCenter(fbin-1);
  time=(time1-time2)/(his->GetBinContent(fbin)-his->GetBinContent(fbin-1))*(tresh-his->GetBinContent(fbin-1))+time2;
  if(Type==2) time=time1;
  return time;
}

