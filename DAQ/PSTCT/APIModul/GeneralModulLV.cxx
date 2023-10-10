#include "GeneralModulLV.h"


float GM_TestFunction()
{
    // Other Functions that are not called from PSTCT.exe can be defined 
    // without _declspec(dllexport) or even prototype. 
  return 3;
}


_declspec(dllexport) int GM_Init(int, float *);

_declspec(dllexport) int GM_Init(int num, float *data)
{
  //initialization of your code should be put here
  // int num; number of parameters
  // float *dat; array of initialization parameters
  //return:
  // 1 - successful
  // 0 - failed
  return 1;
  
}

_declspec(dllexport) void GM_ReadData(int, float *);

_declspec(dllexport) void GM_ReadData(int num, float *data)
  {
    // Program your data acquisition code here. There are only two mandatory 
    // functions in your code: GM_Init() and GM_ReadData() which are called 
    // from PSTCT.exe program. You can add/link anything, but make sure that when
    // you want to save in the measurements inside PSTCT.exe is fed from GM_ReadData. 
    // GM_Init() is called upon starting PSTCT.exe and does user  initialization.
    // Please note that up to 10 values/numbers can be transfered to the PSTCT.exe 

    if(data==NULL) data=new float [num];
    for(int i=0;i<num;i++) data[i]=i*GM_TestFunction();
    return;



  }



