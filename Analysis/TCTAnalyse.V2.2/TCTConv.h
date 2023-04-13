#ifndef _TCTConv
#define _TCTConv

//////////////////////////////////////////////////////////////////////////
//                                                                      //
// TCTConv                                                           //
//                                                                      //
// Class managing reflections due to impedance missmatch                //
//                                                                      //
//////////////////////////////////////////////////////////////////////////

#include <stdio.h>
#include <stdlib.h>
#include "TH1F.h"
#include "TGraph.h"

class  TCTConv  {

private:
 public:
  Int_t Nfine;
  Double_t *TranF;
  Double_t *time;
  Double_t timestep;
  Double_t *measI,*indcI,*remI,*immI,*reqI,*imqI,*reendI,*imendI;

  Int_t FFTtf;

  TCTConv(Int_t=2000,Double_t=0.1);
  void Load(Char_t *);
  void Save(Char_t *);

  void SplineIt(Double_t *,TH1F *,Int_t=-1, Int_t=-1);
  //  void SplineIt(TH1F *meas,Int_t lo, Int_t hi) {SplineIt(measI,meas,lo,hi)};
  void FFT(Double_t *,Double_t *,Double_t *);
  void IFFT(Double_t *,Double_t *,Double_t *);
  void DivideFFT(Double_t *,Double_t *,Double_t *,Double_t *,Double_t *,Double_t *);
  void GetIndCur(TH1F *,Int_t, Int_t);
  TGraph *Draw(Int_t);
  TGraph *Convolute(TH1F *his, Bool_t mode);
  void GetTransferFuntion(TH1F *,TH1F *, Int_t=-1, Int_t=-1);
  void Reset(Int_t=0);
  ~TCTConv();

ClassDef(TCTConv,1) 
};


#endif
