// This class handels the voltage scans produced with TCT Labview software (".tct" files)!
// Waveform vectors are stored in the histograms on which the data manipultaion rutines work

#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include "TH1F.h"
#include "TMath.h"
#include "TCTConv.h"
#include "TVirtualFFT.h"
#include "TSpline.h"
#include "TComplex.h"

ClassImp(TCTConv)

TCTConv::TCTConv(Int_t n, Double_t t)
{
  FFTtf=0;
  Nfine=n;
  timestep=t;
  TranF=new Double_t [Nfine];
  time =new Double_t [Nfine];

 measI =new Double_t[Nfine];
 indcI =new Double_t[Nfine];
 remI  =new Double_t[Nfine];
 immI  =new Double_t[Nfine];
 reqI  =new Double_t[Nfine];
 imqI  =new Double_t[Nfine];
 reendI=new Double_t[Nfine];
 imendI=new Double_t[Nfine];

}

TCTConv::~TCTConv()
{
  delete [] TranF;
  delete [] time;
  delete [] measI;
  delete [] indcI;
  delete [] immI;
  delete [] reqI;
  delete [] imqI;
  delete [] reendI;
  delete [] imendI;
}

void TCTConv::Load(Char_t *filename)
{
 Float_t fir,sec,thi;
 FILE *out=fopen(filename,"r");
  for(int i=0;i<Nfine;i++)
    {
    time[i]=i*timestep;
    fscanf(out,"%e\n",&sec); 
    TranF[i]=sec;///    printf("%d %f\n",i,TranF[i]);
    }
 fclose(out);
}

void TCTConv::SplineIt(Double_t *values,TH1F *hism, Int_t lo, Int_t hi)
{
  TSpline5 *spline5;
  Double_t *xspl,*yspl;
  Int_t spln; 
  spln=hism->GetNbinsX();
  xspl=new Double_t [spln];
  yspl=new Double_t [spln];
  if(lo==-1) lo=0;
  if(hi==-1) hi=spln;


   for(int i=0; i<spln; i++) 
    { 
      xspl[i]=hism->GetBinCenter(i); 
       if(i<hi && i>lo)
      yspl[i]=hism->GetBinContent(i);  else	
	   yspl[i]=0;
 
    }
spline5 = new TSpline5("measspline",xspl,yspl,spln,"b1e1b2e2",0.,0.,0.,0.);

for (int i=0;i<Nfine;i++) 
  values[i]=spline5->Eval(hism->GetBinCenter(1)+i*timestep);

  delete spline5;
  delete [] xspl;
  delete [] yspl;
}

void TCTConv::FFT(Double_t *values, Double_t *rem,Double_t *imm)
{
  //if(values==NULL) delete values;  values=new Double_t [Nfine];
  //if(rem==NULL) delete rem;  rem=new Double_t [Nfine];
  //if(imm==NULL) delete imm;  imm=new Double_t [Nfine];
  for(Int_t i=0;i<Nfine;i++) { rem[i]=0.;  imm[i]=0.; }

TVirtualFFT *fftmeas = TVirtualFFT::FFT(1,&Nfine,"R2C EX K");
fftmeas->SetPoints(values);
fftmeas->Transform();
fftmeas->GetPointsComplex(rem,imm);
delete fftmeas;
}

void TCTConv::IFFT(Double_t *values, Double_t *reend,Double_t *imend)
{
  //  if(values==NULL) delete values;  values=new Double_t [Nfine];
  // if(reend==NULL) delete reend;  reend=new Double_t [Nfine];
  //if(imend==NULL) delete imend;  imend=new Double_t [Nfine];


TVirtualFFT *fft_back = TVirtualFFT::FFT(1,&Nfine,"C2R EX K");
fft_back->SetPointsComplex(reend,imend);
fft_back->Transform();
fft_back->GetPoints(values);
delete fft_back;
}


void TCTConv::DivideFFT(Double_t *reend,Double_t *imend, Double_t *req,Double_t *imq, Double_t *rem,Double_t *imm)
{
TComplex cores;
TComplex com;
TComplex coq;

//  if(reend==NULL) delete reend;  reend=new Double_t [Nfine];
//  if(imend==NULL) delete imend;  imend=new Double_t [Nfine];

// divide F(meas)/F(sim)

for (int i=0;i<Nfine;i++) {
  com(rem[i],imm[i]);
  coq(req[i],imq[i]);
  
  if (/*coq != 0.*/ req[i]!=0. || imq[i]!=0.) {
    cores = com/coq;
  } else {
    cores(0.,0.);
  }
  
  reend[i] = cores.Re();
  imend[i] = cores.Im();
 }
}

void TCTConv::GetIndCur(TH1F *his, Int_t lo, Int_t hi)
{
 printf("Splining ... ");
 SplineIt(measI,his, lo, hi);
 printf("FFT meas ... ");
 FFT(measI,remI,immI);
 if(FFTtf==0) {printf("FTT transf ..."); FFT(TranF,reqI,imqI); FFTtf=1;}
 printf("divide FT ... ");
 DivideFFT(reendI,imendI,reqI,imqI,remI,immI); 
 printf("inverse FFT \n ");
 IFFT(indcI,reendI,imendI);
 
}

TGraph *TCTConv::Draw(Int_t what)
{
  TGraph *gr;
  switch(what)
    {
    case 0: gr=new TGraph(Nfine,time,TranF);

      break;

    case 1: gr=new TGraph(Nfine,time,indcI);

      break;
    }
  return gr;
}


TGraph *TCTConv::Convolute(TH1F *his, Bool_t mode)
{
  // faster if size1<size2
//   double *result = new double[size2+1];
  
  // else use Iconv=FFT^-1(FFT(I)*FFT(Conv))
  //  int TimeSteps=2000;

  Int_t size1=Nfine;
  Int_t size2=Nfine;

  Double_t *val   =new Double_t [Nfine+1];
  Double_t *result=new Double_t [Nfine+1];

  if (mode) 
    {
      SplineIt(val,his);
    for (int i=0;i<=size2;i++) 
      {
	   result[i]=0.;
      	 for (int j=0; j<=i; j++) 
	   {
	    result[i]+=val[j]*TranF[i-j];
	   }

      }
    }

  return(new TGraph(Nfine,time,result));

}

void TCTConv::Save(Char_t *name)
{
  FILE *out;
  out=fopen(name,"w+");
  for(Int_t i=0;i<Nfine;i++)
         fprintf(out,"%f\n",TranF[i]);
  fclose(out);
  
}

void TCTConv::GetTransferFuntion(TH1F *hism,TH1F *hiss, Int_t lo, Int_t hi)
{  
  Reset();
  
  printf("Splining ... ");
  SplineIt(measI,hism,lo,hi);  //measurments
  SplineIt(indcI,hiss);  //simulations
 
  printf("FFT meas ... ");
  FFT(measI,remI,immI);

  printf("FFT sim ... ");
  FFT(indcI,reqI,imqI);

  printf("Divide FT ...");
  DivideFFT(reendI,imendI,reqI,imqI,remI,immI); 

  printf("inverse FFT \n ");
  IFFT(TranF,reendI,imendI);
}




void TCTConv::Reset(Int_t tf)
{
  for(Int_t i=0;i<Nfine;i++)
    {
      if(tf==0) 
	{
	TranF[i]=0;
	reqI[i]=0;
        imqI[i]=0;
	}
      measI[i]=0;
      indcI[i]=0;
      immI[i]=0;
      reendI[i]=0;
      imendI[i]=0;
    }
}
