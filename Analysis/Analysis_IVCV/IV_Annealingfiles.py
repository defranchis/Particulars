# -*- coding: utf-8 -*-
"""
Created on Tue Dec 28 15:07:48 2021

@author: Leena
"""


import matplotlib.colors as mcolors
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
pd.set_option("display.max_rows", None, "display.max_columns", None)
import seaborn as sns
from matplotlib.font_manager import FontProperties
from collections import Counter
from itertools import groupby
from scipy.optimize import curve_fit
import constants as cnst
from math import exp

#import prettypyplot as pplt

#font = {'family' : 'normal',
#        'weight' : 'normal',
 #       'size'   : 18}

plt.style.use('seaborn-dark-palette')
#plt.rc('font', **font)
fs = 21
size = (15,10)

tick_size = 10
minor_size =5

plt.rcParams['xtick.major.size'] = tick_size
plt.rcParams['ytick.major.size'] = tick_size
plt.rcParams['xtick.minor.size'] = minor_size
plt.rcParams['ytick.minor.size'] = minor_size
plt.rcParams['xtick.top']=True
plt.rcParams['xtick.direction']='in'
plt.rcParams['ytick.right']=True
plt.rcParams['ytick.direction']='in'
plt.rcParams['xtick.labelsize'] = 17
plt.rcParams['ytick.labelsize'] = 17




def makeDataFrameNew(filename, skiprows=1):

    read = pd.read_csv(filename, 
                       names=['time','Volt_nom','volt_meas','I','I_err', 'ileak'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter=';')

    return read
       
def toKelvin(T):
    return 273.15 + T

def currentConvFactor(T_target = 20, T_meas = -20):
    T1 = toKelvin(T_target)
    T0 = toKelvin(T_meas)
    return (T1/T0)**2 * exp(cnst.Eef/(2*cnst.KB) * (1/T0 - 1/T1))
       
def alpha_1 (frame, thickness,voltage, T_target = -20, T_meas = -20):
    thickness=thickness
    convFactor = currentConvFactor(T_target, T_meas)
    I = (frame.loc[frame['Volt_nom']== -voltage,'I'].values[0])*1e3*convFactor
    Ierr = frame.loc[frame['Volt_nom']== -voltage,'I_err'].values[0]*1e3*convFactor
    area = 0.2595
    return (I)/(area*thickness*1e-4)
 
def alpha_err1 (frame,thickness,voltage):
    thickness=thickness
    convFactor2=currentConvFactor(-20,-21)
    Ierr = (frame.loc[frame['Volt_nom']== -voltage,'I'].values[0])*1e3*(1-convFactor2)
    #Ierr = frame.loc[frame['Volt_nom']== -voltage,'I_err'].values[0] *1e3*convFactor
    area = 0.2595
    return (Ierr)/(area*thickness*1e-4)

def alpha_err2 (frame,thickness,voltage):
    thickness=thickness
    convFactor2=currentConvFactor(-20,-19)
    Ierr = (frame.loc[frame['Volt_nom']== -voltage,'I'].values[0])*1e3*(1-convFactor2)
    #Ierr = frame.loc[frame['Volt_nom']== -voltage,'I_err'].values[0] *1e3*convFactor
    area = 0.2595
    return (Ierr)/(area*thickness*1e-4)

   
def createlist(time,timeerr,sensor_frame, thickness,temperature=-20):
    Alpha400=["Normalized Current 400V [uA]"] 
    Alphaerr1_400=["Normalized Current 400V error1 [uA]"]
    Alphaerr2_400=["Normalized Current 400V error2 [uA]"]
    Alpha600=["Normalized Current  600V [uA]"]
    Alphaerr1_600=["Normalized Current  600V error1[uA]"]
    Alphaerr2_600=["Normalized Current  600V error2[uA]"]
    Alpha800=["Normalized Current  800V [uA]"]
    Alphaerr1_800=["Normalized Current  800V error1[uA]"]
    Alphaerr2_800=["Normalized Current  800V error2[uA]"]
    
    for dataframes in sensor_frame:          
        a=alpha_1(dataframes,thickness,400,T_meas=temperature)
        b=alpha_err1(dataframes,thickness,400)
        c=alpha_err2(dataframes,thickness,400)
        d=alpha_1(dataframes,thickness,600,T_meas=temperature)
        e=alpha_err1(dataframes,thickness,600)
        f=alpha_err2(dataframes,thickness,600)
        g=alpha_1(dataframes,thickness,800,T_meas=temperature)
        h=alpha_err1(dataframes,thickness,800)
        i=alpha_err2(dataframes,thickness,800)

        Alpha400.append(a)
        Alphaerr1_400.append(b)
        Alphaerr2_400.append(c)
        Alpha600.append(d)
        Alphaerr1_600.append(e)
        Alphaerr2_600.append(f)
        Alpha800.append(g)
        Alphaerr1_800.append(h)
        Alphaerr2_800.append(i)
    lst=[time,timeerr,Alpha400,Alphaerr1_400,Alphaerr2_400,Alpha600,Alphaerr1_600,Alphaerr2_600,Alpha800,Alphaerr1_800,Alphaerr2_800] 
    return(lst) 
#300,1.17
#200,1.11
#120,1.22        

df_300um_2e15_3min_LT = makeDataFrameNew('data_LowT/N8738_1_UR2_2e15_noadd_IV.csv')
df_300um_4e15_6min_LT = makeDataFrameNew('data_LowT/N8738_2_UR1_4e15_noadd_IV.csv')
df_200um_4e15_6min_LT = makeDataFrameNew('data_LowT/N8740_1_UR1_4e15_noadd_IV.csv')
df_200um_6e15_9min_LT = makeDataFrameNew('data_LowT/N8740_2_UL_6e15_noadd_IV_2.csv')
df_200um_8e15_12min_LT = makeDataFrameNew('data_LowT/N8740_3_UR2_8e15_noadd_IV_3.csv')
df_120um_6e15_9min_LT = makeDataFrameNew('data_LowT/N8737_3_LL1_6e15_noadd_IV.csv')
df_120um_15e15_21min_LT = makeDataFrameNew('data_LowT/N8737_2_UR1_15e15_noadd_IV2.csv')
    
df_300um_2e15_33d_LT = makeDataFrameNew('data_LowT/N8738_1_UR2_2e15_33d_IV.csv')
df_300um_4e15_33d_LT = makeDataFrameNew('data_LowT/N8738_2_UR1_4e15_33d_IV.csv')
df_200um_4e15_33d_LT = makeDataFrameNew('data_LowT/N8740_1_UR1_4e15_33d_IV.csv')
df_200um_6e15_33d_LT = makeDataFrameNew('data_LowT/N8740_2_UL_6e15_33d_IV.csv')
df_200um_8e15_33d_LT = makeDataFrameNew('data_LowT/N8740_3_UR2_8e15_33d_IV.csv')
df_120um_6e15_33d_LT = makeDataFrameNew('data_LowT/N8737_3_LL1_6e15_33d_IV.csv')
df_120um_15e15_33d_LT = makeDataFrameNew('data_LowT/N8737_2_UR1_15e15_33d_IV.csv')
    
    
df_300um_2e15_3min_RT = makeDataFrameNew('data_RT/IV_log_3min.csv')
df_300um_2e15_3min_RT2 = makeDataFrameNew('data_RT/IV_log_3min_2.csv')
df_300um_4e15_6min_RT = makeDataFrameNew('data_RT/N8738_2_LL1_4e15_noadd_IV_2.csv')
df_200um_4e15_6min_RT = makeDataFrameNew('data_RT/N8740_1_LL2_4e15_noadd_IV.csv')
df_200um_6e15_9min_RT = makeDataFrameNew('data_RT/N8740_2_UR2_6e15_noadd_IV.csv')
df_200um_8e15_12min_RT = makeDataFrameNew('data_RT/N8740_3_LR_8e15_noadd_IV.csv')
df_120um_6e15_9min_RT = makeDataFrameNew('data_RT/N8737_3_UR1_6e15_noadd_IV.csv')
df_120um_15e15_21min_RT = makeDataFrameNew('data_RT/N8737_2_LR_15e15_noadd_IV.csv')

df_300um_2e15_6d_RT = makeDataFrameNew('data_RT/N8738_1_LL2_2e15_6d_IV.csv')
df_300um_4e15_6d_RT = makeDataFrameNew('data_RT/N8738_2_LL1_4e15_6d_IV_2.csv')
df_200um_4e15_6d_RT = makeDataFrameNew('data_RT/N8740_1_LL2_4e15_6d_IV.csv')
df_200um_6e15_6d_RT = makeDataFrameNew('data_RT/N8740_2_UR2_6e15_6d_IV.csv')
df_200um_8e15_6d_RT = makeDataFrameNew('data_RT/N8740_3_LR_8e15_6d_IV.csv')
df_120um_6e15_6d_RT = makeDataFrameNew('data_RT/N8737_3_UR1_6e15_6d_IV.csv')
df_120um_15e15_6d_RT = makeDataFrameNew('data_RT/N8737_2_LR_15e15_6d_IV.csv')

df_300um_2e15_13d_RT = makeDataFrameNew('data_RT/N8738_1_LL2_2e15_13d_IV.csv')
df_300um_4e15_13d_RT = makeDataFrameNew('data_RT/N8738_2_LL1_4e15_13d_IV.csv')
df_200um_4e15_13d_RT = makeDataFrameNew('data_RT/N8740_1_LL2_4e15_13d_IV.csv')
df_200um_6e15_13d_RT = makeDataFrameNew('data_RT/N8740_2_UR2_6e15_13d_IV.csv')
df_200um_8e15_13d_RT = makeDataFrameNew('data_RT/N8740_3_LR_8e15_13d_IV2.csv')
df_120um_6e15_13d_RT = makeDataFrameNew('data_RT/N8737_3_UR1_6e15_13d_IV.csv')
df_120um_15e15_13d_RT = makeDataFrameNew('data_RT/N8737_2_LR_15e15_13d_IV.csv')

df_300um_2e15_20d_RT = makeDataFrameNew('data_RT/N8738_1_LL2_2e15_20d_IV.csv')
df_300um_4e15_20d_RT = makeDataFrameNew('data_RT/N8738_2_LL1_4e15_20d_IV2.csv')
df_200um_4e15_20d_RT = makeDataFrameNew('data_RT/N8740_1_LL2_4e15_20d_IV.csv')
df_200um_6e15_20d_RT = makeDataFrameNew('data_RT/N8740_2_UR2_6e15_20d_IV.csv')
df_200um_8e15_20d_RT = makeDataFrameNew('data_RT/N8740_3_LR_8e15_20d_IV.csv')
df_120um_6e15_20d_RT = makeDataFrameNew('data_RT/N8737_3_UR1_6e15_20d_IV.csv')
df_120um_15e15_20d_RT = makeDataFrameNew('data_RT/N8737_2_LR_15e15_20d_IV.csv')

df_300um_2e15_30d_RT = makeDataFrameNew('data_RT/N8738_1_LL2_2e15_30d_IV.csv')
df_300um_4e15_30d_RT = makeDataFrameNew('data_RT/N8738_2_LL1_4e15_30d_IV2.csv')
df_200um_4e15_30d_RT = makeDataFrameNew('data_RT/N8740_1_LL2_4e15_30d_IV.csv')
df_200um_6e15_30d_RT = makeDataFrameNew('data_RT/N8740_2_UR2_6e15_30d_IV.csv')
df_200um_8e15_30d_RT = makeDataFrameNew('data_RT/N8740_3_LR_8e15_30d_IV.csv')
df_120um_6e15_30d_RT = makeDataFrameNew('data_RT/N8737_3_UR1_6e15_30d_IV.csv')
df_120um_15e15_30d_RT = makeDataFrameNew('data_RT/N8737_2_LR_15e15_30d_IV.csv')

    
df_300um_2e15_3min_60Cann = makeDataFrameNew('data_60C/IV_log_3min_PT1000_-21C.csv')
df_300um_4e15_6min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_6min_IV.csv')
df_200um_4e15_6min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_6min_IV.csv')
df_200um_6e15_9min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_9min_IV.csv')
df_200um_8e15_12min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_12min_IV.csv')
df_120um_6e15_9min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_9min_IV.csv')
df_120um_15e15_21min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_21min_IV.csv')

df_300um_2e15_30min_60Cann = makeDataFrameNew('data_60C/N8738_1_LL1_2e15_30min_IV.csv')
df_300um_4e15_30min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_4e15_30min_IV.csv')
df_200um_4e15_30min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_4e15_30min_IV.csv')
df_200um_6e15_30min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_6e15_30min_IV.csv')
df_200um_8e15_30min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_30min_IV.csv')
df_120um_6e15_30min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_30min_IV.csv')
df_120um_15e15_30min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_30min_IV.csv')
     

df_300um_2e15_60min_60Cann = makeDataFrameNew('data_60C/N8738_1_LL1_2e15_60min_IV2.csv')
df_300um_4e15_60min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_4e15_60min_IV.csv')
df_200um_4e15_60min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_4e15_60min_IV.csv') 
df_200um_6e15_60min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_6e15_60min_IV.csv')
df_200um_8e15_60min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_60min_IV2.csv')
df_120um_6e15_60min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_60min_IV.csv')
df_120um_15e15_60min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_60min_IV.csv')
     
     
df_300um_2e15_90min_60Cann = makeDataFrameNew('data_60C/N8738_1_LL1_2e15_90min_IV.csv')
df_300um_4e15_90min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_4e15_90min_IV.csv')
df_200um_4e15_90min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_4e15_90min_IV.csv')
df_200um_6e15_90min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_6e15_90min_IV.csv')
df_200um_8e15_90min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_90min_IV.csv')
df_120um_6e15_90min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_90min_IV.csv')
df_120um_15e15_90min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_90min_IV2.csv')
  
    
df_300um_2e15_120min_60Cann = makeDataFrameNew('data_60C/N8738_1_LL1_2e15_120min_IV.csv')
df_300um_4e15_120min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_4e15_120min_IV.csv')
df_200um_4e15_120min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_4e15_120min_IV.csv')
df_200um_6e15_120min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_6e15_120min_IV.csv')
df_200um_8e15_120min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_120min_IV.csv')
df_120um_6e15_120min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_120min_IV.csv')
df_120um_15e15_120min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_120min_IV.csv') 
        
df_300um_2e15_150min_60Cann = makeDataFrameNew('data_60C/N8738_1_LL1_2e15_150min_IV.csv')
df_300um_4e15_150min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_4e15_150min_IV.csv')
df_200um_4e15_150min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_4e15_150min_IV.csv')
df_200um_6e15_150min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_6e15_150min_IV.csv')
df_200um_8e15_150min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_150min_IV.csv')
df_120um_6e15_150min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_150min_IV.csv')
df_120um_15e15_150min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_150min_IV.csv') 
 
#df_300um_2e15_200min_60Cann = makeDataFrameNew('data_60C/N8738_1_LL1_2e15_200min_IV.csv')
#df_300um_4e15_200min_60Cann = makeDataFrameNew('data_60C/N8738_2_LR_4e15_200min_IV.csv')
#df_200um_4e15_200min_60Cann = makeDataFrameNew('data_60C/N8740_1_LL1_4e15_200min_IV.csv')
#df_200um_6e15_200min_60Cann = makeDataFrameNew('data_60C/N8740_2_LL1_6e15_200min_IV.csv')
#df_200um_8e15_200min_60Cann = makeDataFrameNew('data_60C/N8740_3_LL2_8e15_200min_IV.csv')
#df_120um_6e15_200min_60Cann = makeDataFrameNew('data_60C/N8737_3_UL_6e15_200min_IV.csv')
#df_120um_15e15_200min_60Cann = makeDataFrameNew('data_60C/N8737_2_LL1_15e15_200min_IV.csv') 
    
    

#df_UIRAD.to_csv(r'C:/Users/leena/cernbox/Documents/PhD/TCT/TCT-Timing/UIRAD_Timing.txt', header=None, index=None, sep=';', mode='a')
print(alpha_err1(df_300um_2e15_3min_60Cann,300,600))


## Create results files for 60C sensors
f_2e15_60C = open('Annealing_Data/60CAnn_2e15_300um.txt','w')
time_60C_2e15 = ["60°C Annealing [min]" ,3.2,29.9,55.7,85,122.4,152.7]
timeerr_60C_2e15= ["Annealing Uncertainty [min]" ,2.5,3,3.5,4,4.5,5]
df_300um_2e15_60C = [df_300um_2e15_3min_60Cann,df_300um_2e15_30min_60Cann,df_300um_2e15_60min_60Cann, df_300um_2e15_90min_60Cann, df_300um_2e15_120min_60Cann, df_300um_2e15_150min_60Cann]
l=createlist(time_60C_2e15,timeerr_60C_2e15,df_300um_2e15_60C,300)
for x in zip(*l):
        f_2e15_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))

f_4e15_300_60C = open('Annealing_Data/60CAnn_4e15_300um.txt','w')
time_60C_4e15 = ["60°C Annealing [min]" ,6.1,28,53.8,83.1,120.5,150.8]
timeerr_60C_4e15= ["Annealing Uncertainty [min]" ,5,5.5,6,6.5,7,7.5]
df_300um_4e15_60C = [df_300um_4e15_6min_60Cann,df_300um_4e15_30min_60Cann,df_300um_4e15_60min_60Cann, df_300um_4e15_90min_60Cann, df_300um_4e15_120min_60Cann, df_300um_4e15_150min_60Cann]
l=createlist(time_60C_4e15,timeerr_60C_4e15,df_300um_4e15_60C,300)
for x in zip(*l):
        f_4e15_300_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))
           
f_4e15_200_60C = open('Annealing_Data/60CAnn_4e15_200um.txt','w')
df_200um_4e15_60C = [df_200um_4e15_6min_60Cann,df_200um_4e15_30min_60Cann, df_200um_4e15_60min_60Cann, df_200um_4e15_90min_60Cann,df_200um_4e15_120min_60Cann, df_200um_4e15_150min_60Cann]
l=createlist(time_60C_4e15,timeerr_60C_4e15,df_200um_4e15_60C,200)
for x in zip(*l):
        f_4e15_200_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
            
f_6e15_200_60C = open('Annealing_Data/60CAnn_6e15_200um.txt','w')
time_60C_6e15 = ["60°C Annealing [min]" ,8.8,28.8,54.6,83.9,121.3, 151.7]
timeerr_60C_6e15= ["Annealing Uncertainty [min]" ,7,7.5,8,8.5,9, 9.5]
df_200um_6e15_60C = [df_200um_6e15_9min_60Cann,df_200um_6e15_30min_60Cann, df_200um_6e15_60min_60Cann, df_200um_6e15_90min_60Cann,df_200um_6e15_120min_60Cann,df_200um_6e15_150min_60Cann]
l=createlist(time_60C_6e15,timeerr_60C_6e15,df_200um_6e15_60C,200)
for x in zip(*l):
        f_6e15_200_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_8e15_200_60C = open('Annealing_Data/60CAnn_8e15_200um.txt','w')
time_60C_8e15 = ["60°C Annealing [min]" ,11.6,28.9,54.7,84,121.4, 151.7]
timeerr_60C_8e15= ["Annealing Uncertainty [min]" ,10,10.5,11,11.5,12, 12.5]
df_200um_8e15_60C = [df_200um_8e15_12min_60Cann,df_200um_8e15_30min_60Cann, df_200um_8e15_60min_60Cann, df_200um_8e15_90min_60Cann, df_200um_8e15_120min_60Cann, df_200um_8e15_150min_60Cann]
l=createlist(time_60C_8e15,timeerr_60C_8e15,df_200um_8e15_60C,200)
for x in zip(*l):
        f_8e15_200_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                
        
f_6e15_120_60C = open('Annealing_Data/60CAnn_6e15_120um.txt','w')
df_120um_6e15_60C =  [df_120um_6e15_9min_60Cann,df_120um_6e15_30min_60Cann, df_120um_6e15_60min_60Cann, df_120um_6e15_90min_60Cann, df_120um_6e15_120min_60Cann, df_120um_6e15_150min_60Cann]
l=createlist(time_60C_6e15,timeerr_60C_6e15,df_120um_6e15_60C,120)
for x in zip(*l):
        f_6e15_120_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_15e15_120_60C = open('Annealing_Data/60CAnn_15e15_120um.txt','w')
time_60C_15e15 = ["60°C Annealing [min]" ,20.9,28.5,54.3,83.4,121, 151.3]
timeerr_60C_15e15= ["Annealing Uncertainty [min]" ,17,17.5,18,18.5,19, 19.5]
df_120um_15e15_60C = [df_120um_15e15_21min_60Cann,df_120um_15e15_30min_60Cann, df_120um_15e15_60min_60Cann, df_120um_15e15_90min_60Cann, df_120um_15e15_120min_60Cann, df_120um_15e15_150min_60Cann]
l=createlist(time_60C_15e15,timeerr_60C_15e15,df_120um_15e15_60C,120)
for x in zip(*l):
        f_15e15_120_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                        
        
        
        
## Create results file for RT sensors
f_2e15_RT = open('Annealing_Data/RTAnn_2e15_300um.txt','w')
time_RT_2e15 = ["RT Annealing [h]" ,20.8,164.8,332.8,501.8,741.8]
timeerr_RT_2e15= ["Annealing Uncertainty [h]" ,15,16,16.5,17,17.5]
df_300um_2e15_RT = [df_300um_2e15_3min_RT,df_300um_2e15_6d_RT,df_300um_2e15_13d_RT, df_300um_2e15_20d_RT,df_300um_2e15_30d_RT]
l=createlist(time_RT_2e15,timeerr_RT_2e15,df_300um_2e15_RT,300)
for x in zip(*l):
        f_2e15_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))

f_4e15_300_RT = open('Annealing_Data/RTAnn_4e15_300um.txt','w')
time_RT_4e15 = ["RT Annealing [h]" ,39.25,183.25,351.25, 519.25, 750.25]
timeerr_RT_4e15= ["Annealing Uncertainty [h]" ,25,26,26.5,27,27.5]
df_300um_4e15_RT = [df_300um_4e15_6min_RT,df_300um_4e15_6d_RT,df_300um_4e15_13d_RT,df_300um_4e15_20d_RT, df_300um_4e15_30d_RT]
l=createlist(time_RT_4e15,timeerr_RT_4e15,df_300um_4e15_RT,300)
for x in zip(*l):
        f_4e15_300_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))
           
f_4e15_200_RT = open('Annealing_Data/RTAnn_4e15_200um.txt','w')
df_200um_4e15_RT = [df_200um_4e15_6min_RT,df_200um_4e15_6d_RT, df_200um_4e15_13d_RT, df_200um_4e15_20d_RT, df_200um_4e15_30d_RT]
l=createlist(time_RT_4e15,timeerr_RT_4e15,df_200um_4e15_RT,200)
for x in zip(*l):
        f_4e15_200_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
            
f_6e15_200_RT = open('Annealing_Data/RTAnn_6e15_200um.txt','w')
time_RT_6e15 = ["RT Annealing [h]" ,57,201,369, 527,768]
timeerr_RT_6e15= ["Annealing Uncertainty [h]" ,35,36,36.5,37,37.5]
df_200um_6e15_RT =[df_200um_6e15_9min_RT,df_200um_6e15_6d_RT,df_200um_6e15_13d_RT, df_200um_6e15_20d_RT, df_200um_6e15_30d_RT]
l=createlist(time_RT_6e15,timeerr_RT_6e15,df_200um_6e15_RT,200)
for x in zip(*l):
        f_6e15_200_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_8e15_200_RT = open('Annealing_Data/RTAnn_8e15_200um.txt','w')
time_RT_8e15 = ["RT Annealing [h]" ,75,319,387,545,785]
timeerr_RT_8e15= ["Annealing Uncertainty [h]" ,45,46,46.5,47,47.5]
df_200um_8e15_RT =[df_200um_8e15_12min_RT,df_200um_8e15_6d_RT, df_200um_8e15_13d_RT, df_200um_8e15_20d_RT, df_200um_8e15_30d_RT]
l=createlist(time_RT_8e15,timeerr_RT_8e15,df_200um_8e15_RT,200)
for x in zip(*l):
        f_8e15_200_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                
        
f_6e15_120_RT = open('Annealing_Data/RTAnn_6e15_120um.txt','w')
df_120um_6e15_RT = [df_120um_6e15_9min_RT,df_120um_6e15_6d_RT, df_120um_6e15_13d_RT, df_120um_6e15_20d_RT, df_120um_6e15_30d_RT]
l=createlist(time_RT_6e15,timeerr_RT_6e15,df_120um_6e15_RT,120)
for x in zip(*l):
        f_6e15_120_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_15e15_120_RT = open('Annealing_Data/RTAnn_15e15_120um.txt','w')
time_RT_15e15 = ["RT Annealing [h]" ,135.5,279.5, 447.5, 615.5, 855.5]
timeerr_RT_15e15= ["Annealing Uncertainty [h]" ,65,66,66.5,67,67.5]
df_120um_15e15_RT = [df_120um_15e15_21min_RT,df_120um_15e15_6d_RT, df_120um_15e15_13d_RT, df_120um_15e15_20d_RT, df_120um_15e15_30d_RT]
l=createlist(time_RT_15e15,timeerr_RT_15e15,df_120um_15e15_RT,120)
for x in zip(*l):
        f_15e15_120_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                        
        
        
        
## Create results file for LT sensors
f_2e15_LT = open('Annealing_Data/LTAnn_2e15_300um.txt','w')
time_LT_2e15 = ["6.5°C Annealing [d]" ,16.3,49.3]
timeerr_LT_2e15= ["Annealing Uncertainty [d]" ,10,11]
df_300um_2e15_LT = [df_300um_2e15_3min_LT, df_300um_2e15_33d_LT]
l=createlist(time_LT_2e15,timeerr_LT_2e15,df_300um_2e15_LT,300)
for x in zip(*l):
        f_2e15_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))

f_4e15_300_LT = open('Annealing_Data/LTAnn_4e15_300um.txt','w')
time_LT_4e15 = ["6.5°C Annealing [d]" ,30.6, 63.6]
timeerr_LT_4e15= ["Annealing Uncertainty [d]" ,20,21]
df_300um_4e15_LT = [df_300um_4e15_6min_LT, df_300um_4e15_33d_LT]
l=createlist(time_LT_4e15,timeerr_LT_4e15,df_300um_4e15_LT,300)
for x in zip(*l):
        f_4e15_300_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))
           
f_4e15_200_LT = open('Annealing_Data/LTAnn_4e15_200um.txt','w')
df_200um_4e15_LT = [df_200um_4e15_6min_LT, df_200um_4e15_33d_LT]
l=createlist(time_LT_4e15,timeerr_LT_4e15,df_200um_4e15_LT,200)
for x in zip(*l):
        f_4e15_200_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
            
f_6e15_200_LT = open('Annealing_Data/LTAnn_6e15_200um.txt','w')
time_LT_6e15 = ["6.5°C Annealing [d]" ,44.5, 77.5]
timeerr_LT_6e15= ["Annealing Uncertainty [d]" ,35,36]
df_200um_6e15_LT = [df_200um_6e15_9min_LT, df_200um_6e15_33d_LT]
l=createlist(time_LT_6e15,timeerr_LT_6e15,df_200um_6e15_LT,200)
for x in zip(*l):
        f_6e15_200_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_8e15_200_LT = open('Annealing_Data/LTAnn_8e15_200um.txt','w')
time_LT_8e15 = ["6.5°C Annealing [d]" ,58.5,91.5]
timeerr_LT_8e15= ["Annealing Uncertainty [d]" ,40,41]
df_200um_8e15_LT = [df_200um_8e15_12min_LT, df_200um_4e15_33d_LT]
l=createlist(time_LT_8e15,timeerr_LT_8e15,df_200um_8e15_LT,200)
for x in zip(*l):
        f_8e15_200_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                
        
f_6e15_120_LT = open('Annealing_Data/LTAnn_6e15_120um.txt','w')
df_120um_6e15_LT = [df_120um_6e15_9min_LT, df_120um_6e15_33d_LT]
l=createlist(time_LT_6e15,timeerr_LT_6e15,df_120um_6e15_LT,120)
for x in zip(*l):
        f_6e15_120_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_15e15_120_LT = open('Annealing_Data/LTAnn_15e15_120um.txt','w')
time_LT_15e15 = ["6.5°C Annealing [d]" ,105.8, 138.8]
timeerr_LT_15e15= ["Annealing Uncertainty [d]" ,75,76]
df_120um_15e15_LT = [df_120um_15e15_21min_LT, df_120um_15e15_33d_LT]
l=createlist(time_LT_15e15,timeerr_LT_15e15,df_120um_15e15_LT,120)
for x in zip(*l):
        f_15e15_120_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                        
        
