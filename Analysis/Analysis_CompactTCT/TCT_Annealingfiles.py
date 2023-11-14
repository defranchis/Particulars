# -*- coding: utf-8 -*-
"""
Created on Mon Nov 13 2023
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

Amp1 = pow(10,3)/(50*pow(10,(53/20)))

def readData(filename, skips):
    read = pd.read_csv(filename, 
                       names=["num","volt","ileak","CCE","CCE2","CCE2err","mpv",
                              "noise","dummy"],
                       decimal='.',
                       skiprows=skips,
                       engine='python',
                       sep = ';')
    v = read["volt"].values
    I = read["ileak"].values
    m = read["mpv"].values
    c = read["CCE"].values
    c2= read["CCE2"].values
    c2err=read["CCE2err"].values
    n = read["noise"].values
    return v,  n,  m, c ,c2, c2err

def makeDataFrame(filename, skips):
    v, n, m, c , c2 ,c2err = readData(filename, skips)
    df = pd.DataFrame({'U':v,
                      'noise': n,
                      'MPV':m,
                      'CCE':c,
                      'CCE2':c2,
                      'CCE2err':c2err})
    return df

def C_Fl(frame, voltage, Conv):
    a=(frame.loc[frame['U']==voltage,'CCE2'].values[0])*Conv
    return(a)
def C_Fl_err(frame, voltage, Conv):    
   b=(frame.loc[frame['U']==voltage,'CCE2err'].values[0]*Conv)+(frame.loc[frame['U']==voltage,'CCE2'].values[0]*Conv*0.02)
   return(b)
def CCE_Fl(frame, fullcharge, voltage, Conv):
    c=frame.loc[frame['U']==voltage,'CCE2'].values[0]*Conv/fullcharge
    return(c)
    
def createlist(time,timeerr,sensor_frame, fullcharge) :
    CC400=["Charge Collection 400V [fC]"] 
    CCerr400=["Charge Collection 400V error [fC]"]
    CCE400=["Charge Collection Efficiency 400V [%]"]
    CC600=["Charge Collection 600V [fC]"]
    CCerr600=["Charge Collection 600V error[fC]"]
    CCE600=["Charge Collection Efficiency 600V [%]"]
    CC800=["Charge Collection 800V [fC]"]
    CCerr800=["Charge Collection 800V error[fC]"]
    CCE800=["Charge Collection Efficiency 800V [%]"]
    for dataframes in sensor_frame:       
        a=C_Fl(dataframes,400,Amp1)
        b=C_Fl_err(dataframes,400,Amp1)
        c=CCE_Fl(dataframes,fullcharge,400,Amp1)
        d=C_Fl(dataframes,600,Amp1)
        e=C_Fl_err(dataframes,600,Amp1)
        f=CCE_Fl(dataframes,fullcharge,600,Amp1)
        g=C_Fl(dataframes,800,Amp1)
        h=C_Fl_err(dataframes,800,Amp1)
        i=CCE_Fl(dataframes,fullcharge,800,Amp1)
        CC400.append(a)
        CCerr400.append(b)
        CCE400.append(c)  
        CC600.append(d)
        CCerr600.append(e)
        CCE600.append(f) 
        CC800.append(g)
        CCerr800.append(h)
        CCE800.append(i)    
    lst=[time,timeerr,CC400,CCerr400,CCE400,CC600,CCerr600,CCE600,CC800,CCerr800,CCE800] 
    return(lst) 
#300,1.17
#200,1.11
#120,1.22

###Low Temperature Annealing Data
df_2e15_300um_LT_3min = makeDataFrame('LowTAnnealing/N8738_1_UR2_2e15_noadd.csv',1)
df_4e15_300um_LT_6min = makeDataFrame('LowTAnnealing/N8738_2_UR1_4e15_noadd.csv',1)
df_4e15_200um_LT_6min = makeDataFrame('LowTAnnealing/N8740_1_UR1_4e15_noadd.csv',1)
df_6e15_200um_LT_9min = makeDataFrame('LowTAnnealing/N8740_2_UL_6e15_noadd.csv',1)
df_8e15_200um_LT_12min = makeDataFrame('LowTAnnealing/N8740_3_UR2_8e15_noadd.csv',1)
df_6e15_120um_LT_9min = makeDataFrame('LowTAnnealing/N8737_3_LL1_6e15_noadd.csv',1)
df_15e15_120um_LT_21min = makeDataFrame('LowTAnnealing/N8737_2_UR1_15e15_noadd.csv',1)

df_2e15_300um_LT_33d = makeDataFrame('LowTAnnealing/N8738_1_UR2_2e15_33days.csv',1)
df_4e15_300um_LT_33d = makeDataFrame('LowTAnnealing/N8738_2_UR1_4e15_33days.csv',1)
df_4e15_200um_LT_33d = makeDataFrame('LowTAnnealing/N8740_1_UR1_4e15_33days.csv',1)
df_6e15_200um_LT_33d = makeDataFrame('LowTAnnealing/N8740_2_UL_6e15_33days.csv',1)
df_8e15_200um_LT_33d = makeDataFrame('LowTAnnealing/N8740_3_UR2_8e15_33days.csv',1)
df_6e15_120um_LT_33d = makeDataFrame('LowTAnnealing/N8737_3_LL1_6e15_33days.csv',1)
df_15e15_120um_LT_33d = makeDataFrame('LowTAnnealing/N8737_2_UR1_15e15_33days.csv',1)

##Room Temperature Annealing Data
df_2e15_300um_RT_3min = makeDataFrame('RTAnnealing/N8738_1_LL2_2e15_noadd.csv',1)
df_4e15_300um_RT_6min = makeDataFrame('RTAnnealing/N8738_2_LL1_4e15_noadd.csv',1)
df_4e15_200um_RT_6min = makeDataFrame('RTAnnealing/N8740_1_LL2_4e15_noadd.csv',1)
df_6e15_200um_RT_9min = makeDataFrame('RTAnnealing/N8740_2_UR2_6e15_noadd.csv',1)
df_8e15_200um_RT_12min = makeDataFrame('RTAnnealing/N8740_3_LR_8e15_noadd.csv',1)
df_6e15_120um_RT_9min = makeDataFrame('RTAnnealing/N8737_3_UR1_6e15_noadd.csv',1)
df_15e15_120um_RT_21min = makeDataFrame('RTAnnealing/N8737_2_LR_15e15_noadd.csv',1)

df_2e15_300um_RT_6d = makeDataFrame('RTAnnealing/N8738_1_LL2_2e15_6days.csv',1)
df_4e15_300um_RT_6d = makeDataFrame('RTAnnealing/N8738_2_LL1_4e15_6days.csv',1)
df_4e15_200um_RT_6d = makeDataFrame('RTAnnealing/N8740_1_LL2_4e15_6days.csv',1)
df_6e15_200um_RT_6d = makeDataFrame('RTAnnealing/N8740_2_UR2_6e15_6days.csv',1)
df_8e15_200um_RT_6d = makeDataFrame('RTAnnealing/N8740_3_LR_8e15_6days.csv',1)
df_6e15_120um_RT_6d = makeDataFrame('RTAnnealing/N8737_3_UR1_6e15_6days.csv',1)
df_15e15_120um_RT_6d = makeDataFrame('RTAnnealing/N8737_2_LR_15e15_6days.csv',1)

df_2e15_300um_RT_13d = makeDataFrame('RTAnnealing/N8738_1_LL2_2e15_13days.csv',1)
df_4e15_300um_RT_13d = makeDataFrame('RTAnnealing/N8738_2_LL1_4e15_13days.csv',1)
df_4e15_200um_RT_13d = makeDataFrame('RTAnnealing/N8740_1_LL2_4e15_13days.csv',1)
df_6e15_200um_RT_13d = makeDataFrame('RTAnnealing/N8740_2_UR2_6e15_13days.csv',1)
df_8e15_200um_RT_13d = makeDataFrame('RTAnnealing/N8740_3_LR_8e15_13days.csv',1)
df_6e15_120um_RT_13d = makeDataFrame('RTAnnealing/N8737_3_UR1_6e15_13days.csv',1)
df_15e15_120um_RT_13d = makeDataFrame('RTAnnealing/N8737_2_LR_15e15_13days.csv',1)

df_2e15_300um_RT_20d = makeDataFrame('RTAnnealing/N8738_1_LL2_2e15_20days.csv',1)
df_4e15_300um_RT_20d = makeDataFrame('RTAnnealing/N8738_2_LL1_4e15_20days.csv',1)
df_4e15_200um_RT_20d = makeDataFrame('RTAnnealing/N8740_1_LL2_4e15_20days.csv',1)
df_6e15_200um_RT_20d = makeDataFrame('RTAnnealing/N8740_2_UR2_6e15_20days.csv',1)
df_8e15_200um_RT_20d = makeDataFrame('RTAnnealing/N8740_3_LR_8e15_20days.csv',1)
df_6e15_120um_RT_20d = makeDataFrame('RTAnnealing/N8737_3_UR1_6e15_20days.csv',1)
df_15e15_120um_RT_20d = makeDataFrame('RTAnnealing/N8737_2_LR_15e15_20days.csv',1)

df_2e15_300um_RT_30d = makeDataFrame('RTAnnealing/N8738_1_LL2_2e15_30days.csv',1)
df_4e15_300um_RT_30d = makeDataFrame('RTAnnealing/N8738_2_LL1_4e15_30days.csv',1)
df_4e15_200um_RT_30d = makeDataFrame('RTAnnealing/N8740_1_LL2_4e15_30days.csv',1)
df_6e15_200um_RT_30d = makeDataFrame('RTAnnealing/N8740_2_UR2_6e15_30days.csv',1)
df_8e15_200um_RT_30d = makeDataFrame('RTAnnealing/N8740_3_LR_8e15_30days.csv',1)
df_6e15_120um_RT_30d = makeDataFrame('RTAnnealing/N8737_3_UR1_6e15_30days.csv',1)
df_15e15_120um_RT_30d = makeDataFrame('RTAnnealing/N8737_2_LR_15e15_30days.csv',1)

###60C Annealing Data
df_2e15_300um_60C_3min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_3min.csv',1)
df_2e15_300um_60C_3min_2 = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_3min_2.csv',1)
df_4e15_300um_60C_6min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_6min.csv',1)
df_4e15_200um_60C_6min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_6min.csv',1)
df_6e15_200um_60C_9min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_9min.csv',1)
df_8e15_200um_60C_12min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_12min.csv',1)
df_6e15_120um_60C_9min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_9min.csv',1)
df_15e15_120um_60C_21min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_21min.csv',1)

df_2e15_300um_60C_30min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_30min.csv',1)
df_4e15_300um_60C_30min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_30min.csv',1)
df_4e15_200um_60C_30min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_30min.csv',1)
df_6e15_200um_60C_30min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_30min.csv',1)
df_8e15_200um_60C_30min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_30min.csv',1)
df_6e15_120um_60C_30min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_30min.csv',1)
df_15e15_120um_60C_30min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_30min.csv',1)

df_2e15_300um_60C_60min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_60min.csv',1)
df_4e15_300um_60C_60min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_60min_3.csv',1)
df_4e15_200um_60C_60min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_60min.csv',1)
df_6e15_200um_60C_60min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_60min.csv',1)
df_8e15_200um_60C_60min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_60min.csv',1)
df_6e15_120um_60C_60min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_60min.csv',1)
df_15e15_120um_60C_60min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_60min.csv',1)

df_2e15_300um_60C_90min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_90min.csv',1)
df_4e15_300um_60C_90min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_90min.csv',1)
df_4e15_200um_60C_90min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_90min.csv',1)
df_6e15_200um_60C_90min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_90min.csv',1)
df_8e15_200um_60C_90min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_90min.csv',1)
df_6e15_120um_60C_90min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_90min.csv',1)
df_15e15_120um_60C_90min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_90min.csv',1)

df_2e15_300um_60C_120min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_120min.csv',1)
df_4e15_300um_60C_120min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_120min.csv',1)
df_4e15_200um_60C_120min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_120min.csv',1)
df_6e15_200um_60C_120min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_120min.csv',1)
df_8e15_200um_60C_120min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_120min.csv',1)
df_6e15_120um_60C_120min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_120min.csv',1)
df_15e15_120um_60C_120min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_120min.csv',1)

df_2e15_300um_60C_150min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_150min.csv',1)
df_4e15_300um_60C_150min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_150min.csv',1)
df_4e15_200um_60C_150min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_150min.csv',1)
df_6e15_200um_60C_150min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_150min.csv',1)
df_8e15_200um_60C_150min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_150min.csv',1)
df_6e15_120um_60C_150min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_150min.csv',1)
df_15e15_120um_60C_150min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_150min.csv',1)

#df_2e15_300um_60C_200min = makeDataFrame('60CAnnealing/N8738_1_LL1_2e15_200min.csv',1)
#df_4e15_300um_60C_200min = makeDataFrame('60CAnnealing/N8738_2_LR_4e15_200min.csv',1)
#df_4e15_200um_60C_200min = makeDataFrame('60CAnnealing/N8740_1_LL1_4e15_200min.csv',1)
#df_6e15_200um_60C_200min = makeDataFrame('60CAnnealing/N8740_2_LL1_6e15_200min.csv',1)
#df_8e15_200um_60C_200min = makeDataFrame('60CAnnealing/N8740_3_LL2_8e15_200min.csv',1)
#df_6e15_120um_60C_200min = makeDataFrame('60CAnnealing/N8737_3_UL_6e15_200min.csv',1)
#df_15e15_120um_60C_200min = makeDataFrame('60CAnnealing/N8737_2_LL1_15e15_200min.csv',1)



## Create results files for 60C sensors
f_2e15_60C = open('Annealing_Data/60CAnn_2e15_300um.txt','w')
time_60C_2e15 = ["60°C Annealing [min]" ,3.2,29.9,55.7,85,122.4,152.7]
timeerr_60C_2e15= ["Annealing Uncertainty [min]" ,2.5,3,3.5,4,4.5,5]
df_300um_2e15_60C = [df_2e15_300um_60C_3min_2, df_2e15_300um_60C_30min,df_2e15_300um_60C_60min, df_2e15_300um_60C_90min, df_2e15_300um_60C_120min,df_2e15_300um_60C_150min]
l=createlist(time_60C_2e15,timeerr_60C_2e15,df_300um_2e15_60C,1.38308191940752)
for x in zip(*l):
        f_2e15_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))

f_4e15_300_60C = open('Annealing_Data/60CAnn_4e15_300um.txt','w')
time_60C_4e15 = ["60°C Annealing [min]" ,6.1,28,53.8,83.1,120.5,150.8]
timeerr_60C_4e15= ["Annealing Uncertainty [min]" ,5,5.5,6,6.5,7,7.5]
df_300um_4e15_60C = [df_4e15_300um_60C_6min, df_4e15_300um_60C_30min,df_4e15_300um_60C_60min, df_4e15_300um_60C_90min, df_4e15_300um_60C_120min, df_4e15_300um_60C_150min]
l=createlist(time_60C_4e15,timeerr_60C_4e15,df_300um_4e15_60C,1.38308191940752)
for x in zip(*l):
        f_4e15_300_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))
           
f_4e15_200_60C = open('Annealing_Data/60CAnn_4e15_200um.txt','w')
df_200um_4e15_60C = [df_4e15_200um_60C_6min, df_4e15_200um_60C_30min,df_4e15_200um_60C_60min, df_4e15_200um_60C_90min, df_4e15_200um_60C_120min, df_4e15_200um_60C_150min]
l=createlist(time_60C_4e15,timeerr_60C_4e15,df_200um_4e15_60C,.98381424)
for x in zip(*l):
        f_4e15_200_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
            
f_6e15_200_60C = open('Annealing_Data/60CAnn_6e15_200um.txt','w')
time_60C_6e15 = ["60°C Annealing [min]" ,8.8,28.8,54.6,83.9,121.3, 151.7]
timeerr_60C_6e15= ["Annealing Uncertainty [min]" ,7,7.5,8,8.5,9, 9.5]
df_200um_6e15_60C = [df_6e15_200um_60C_9min, df_6e15_200um_60C_30min,df_6e15_200um_60C_60min, df_6e15_200um_60C_90min, df_6e15_200um_60C_120min, df_6e15_200um_60C_150min]
l=createlist(time_60C_6e15,timeerr_60C_6e15,df_200um_6e15_60C,.98381424)
for x in zip(*l):
        f_6e15_200_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_8e15_200_60C = open('Annealing_Data/60CAnn_8e15_200um.txt','w')
time_60C_8e15 = ["60°C Annealing [min]" ,11.6,28.9,54.7,84,121.4, 151.7]
timeerr_60C_8e15= ["Annealing Uncertainty [min]" ,10,10.5,11,11.5,12, 12.5]
df_200um_8e15_60C = [df_8e15_200um_60C_12min, df_8e15_200um_60C_30min,df_8e15_200um_60C_60min, df_8e15_200um_60C_90min, df_8e15_200um_60C_120min, df_8e15_200um_60C_150min]
l=createlist(time_60C_8e15,timeerr_60C_8e15,df_200um_8e15_60C,.98381424)
for x in zip(*l):
        f_8e15_200_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                
        
f_6e15_120_60C = open('Annealing_Data/60CAnn_6e15_120um.txt','w')
df_120um_6e15_60C = [df_6e15_120um_60C_9min, df_6e15_120um_60C_30min,df_6e15_120um_60C_60min, df_6e15_120um_60C_90min, df_6e15_120um_60C_120min,df_6e15_120um_60C_150min]
l=createlist(time_60C_6e15,timeerr_60C_6e15,df_120um_6e15_60C,.55480395)
for x in zip(*l):
        f_6e15_120_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_15e15_120_60C = open('Annealing_Data/60CAnn_15e15_120um.txt','w')
time_60C_15e15 = ["60°C Annealing [min]" ,20.9,28.5,54.3,83.4,121, 151.3]
timeerr_60C_15e15= ["Annealing Uncertainty [min]" ,17,17.5,18,18.5,19, 19.5]
df_120um_15e15_60C = [df_15e15_120um_60C_21min, df_15e15_120um_60C_30min,df_15e15_120um_60C_60min, df_15e15_120um_60C_90min, df_15e15_120um_60C_120min, df_15e15_120um_60C_150min]
l=createlist(time_60C_15e15,timeerr_60C_15e15,df_120um_15e15_60C,.55480395)
for x in zip(*l):
        f_15e15_120_60C.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                        
        
        
## Create results file for RT sensors
f_2e15_RT = open('Annealing_Data/RTAnn_2e15_300um.txt','w')
time_RT_2e15 = ["RT Annealing [h]" ,20.8,164.8,332.8,501.8,741.8]
timeerr_RT_2e15= ["Annealing Uncertainty [h]" ,15,16,16.5,17,17.5]
df_300um_2e15_RT = [df_2e15_300um_RT_3min, df_2e15_300um_RT_6d,df_2e15_300um_RT_13d, df_2e15_300um_RT_20d, df_2e15_300um_RT_30d]
l=createlist(time_RT_2e15,timeerr_RT_2e15,df_300um_2e15_RT,1.38308191940752)
for x in zip(*l):
        f_2e15_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))

f_4e15_300_RT = open('Annealing_Data/RTAnn_4e15_300um.txt','w')
time_RT_4e15 = ["RT Annealing [h]" ,39.25,183.25,351.25, 519.25, 750.25]
timeerr_RT_4e15= ["Annealing Uncertainty [h]" ,25,26,26.5,27,27.5]
df_300um_4e15_RT = [df_4e15_300um_RT_6min, df_4e15_300um_RT_6d,df_4e15_300um_RT_13d, df_4e15_300um_RT_20d, df_4e15_300um_RT_30d]
l=createlist(time_RT_4e15,timeerr_RT_4e15,df_300um_4e15_RT,1.38308191940752)
for x in zip(*l):
        f_4e15_300_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))
           
f_4e15_200_RT = open('Annealing_Data/RTAnn_4e15_200um.txt','w')
df_200um_4e15_RT = [df_4e15_200um_RT_6min, df_4e15_200um_RT_6d,df_4e15_200um_RT_13d, df_4e15_200um_RT_20d, df_4e15_200um_RT_30d]
l=createlist(time_RT_4e15,timeerr_RT_4e15,df_200um_4e15_RT,.98381424)
for x in zip(*l):
        f_4e15_200_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
            
f_6e15_200_RT = open('Annealing_Data/RTAnn_6e15_200um.txt','w')
time_RT_6e15 = ["RT Annealing [h]" ,57,201,369, 527,768]
timeerr_RT_6e15= ["Annealing Uncertainty [h]" ,35,36,36.5,37,37.5]
df_200um_6e15_RT = [df_6e15_200um_RT_9min, df_6e15_200um_RT_6d,df_6e15_200um_RT_13d, df_6e15_200um_RT_20d, df_6e15_200um_RT_30d]
l=createlist(time_RT_6e15,timeerr_RT_6e15,df_200um_6e15_RT,.98381424)
for x in zip(*l):
        f_6e15_200_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_8e15_200_RT = open('Annealing_Data/RTAnn_8e15_200um.txt','w')
time_RT_8e15 = ["RT Annealing [h]" ,75,319,387,545,785]
timeerr_RT_8e15= ["Annealing Uncertainty [h]" ,45,46,46.5,47,47.5]
df_200um_8e15_RT = [df_8e15_200um_RT_12min, df_8e15_200um_RT_6d,df_8e15_200um_RT_13d, df_8e15_200um_RT_20d, df_8e15_200um_RT_30d]
l=createlist(time_RT_8e15,timeerr_RT_8e15,df_200um_8e15_RT,.98381424)
for x in zip(*l):
        f_8e15_200_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                
        
f_6e15_120_RT = open('Annealing_Data/RTAnn_6e15_120um.txt','w')
df_120um_6e15_RT = [df_6e15_120um_RT_9min, df_6e15_120um_RT_6d,df_6e15_120um_RT_13d, df_6e15_120um_RT_20d, df_6e15_120um_RT_30d]
l=createlist(time_RT_6e15,timeerr_RT_6e15,df_120um_6e15_RT,.55480395)
for x in zip(*l):
        f_6e15_120_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_15e15_120_RT = open('Annealing_Data/RTAnn_15e15_120um.txt','w')
time_RT_15e15 = ["RT Annealing [h]" ,135.5,279.5, 447.5, 615.5, 855.5]
timeerr_RT_15e15= ["Annealing Uncertainty [h]" ,65,66,66.5,67,67.5]
df_120um_15e15_RT = [df_15e15_120um_RT_21min, df_15e15_120um_RT_6d,df_15e15_120um_RT_13d, df_15e15_120um_RT_20d, df_15e15_120um_RT_30d]
l=createlist(time_RT_15e15,timeerr_RT_15e15,df_120um_15e15_RT,.55480395)
for x in zip(*l):
        f_15e15_120_RT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                        
        
        
## Create results file for LT sensors
f_2e15_LT = open('Annealing_Data/LTAnn_2e15_300um.txt','w')
time_LT_2e15 = ["6.5°C Annealing [d]" ,16.3,49.3]
timeerr_LT_2e15= ["Annealing Uncertainty [d]" ,10,11]
df_300um_2e15_LT = [df_2e15_300um_LT_3min, df_2e15_300um_LT_33d]
l=createlist(time_LT_2e15,timeerr_LT_2e15,df_300um_2e15_LT,1.38308191940752)
for x in zip(*l):
        f_2e15_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))

f_4e15_300_LT = open('Annealing_Data/LTAnn_4e15_300um.txt','w')
time_LT_4e15 = ["6.5°C Annealing [d]" ,30.6, 63.6]
timeerr_LT_4e15= ["Annealing Uncertainty [d]" ,20,21]
df_300um_4e15_LT = [df_4e15_300um_LT_6min, df_4e15_300um_LT_33d]
l=createlist(time_LT_4e15,timeerr_LT_4e15,df_300um_4e15_LT,1.38308191940752)
for x in zip(*l):
        f_4e15_300_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))
           
f_4e15_200_LT = open('Annealing_Data/LTAnn_4e15_200um.txt','w')
df_200um_4e15_LT = [df_4e15_200um_LT_6min, df_4e15_200um_LT_33d]
l=createlist(time_LT_4e15,timeerr_LT_4e15,df_200um_4e15_LT,.98381424)
for x in zip(*l):
        f_4e15_200_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
            
f_6e15_200_LT = open('Annealing_Data/LTAnn_6e15_200um.txt','w')
time_LT_6e15 = ["6.5°C Annealing [d]" ,44.5, 77.5]
timeerr_LT_6e15= ["Annealing Uncertainty [d]" ,35,36]
df_200um_6e15_LT = [df_6e15_200um_LT_9min, df_6e15_200um_LT_33d]
l=createlist(time_LT_6e15,timeerr_LT_6e15,df_200um_6e15_LT,.98381424)
for x in zip(*l):
        f_6e15_200_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_8e15_200_LT = open('Annealing_Data/LTAnn_8e15_200um.txt','w')
time_LT_8e15 = ["6.5°C Annealing [d]" ,58.5,91.5]
timeerr_LT_8e15= ["Annealing Uncertainty [d]" ,40,41]
df_200um_8e15_LT = [df_8e15_200um_LT_12min, df_8e15_200um_LT_33d]
l=createlist(time_LT_8e15,timeerr_LT_8e15,df_200um_8e15_LT,.98381424)
for x in zip(*l):
        f_8e15_200_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                
        
f_6e15_120_LT = open('Annealing_Data/LTAnn_6e15_120um.txt','w')
df_120um_6e15_LT = [df_6e15_120um_LT_9min, df_6e15_120um_LT_33d]
l=createlist(time_LT_6e15,timeerr_LT_6e15,df_120um_6e15_LT,.55480395)
for x in zip(*l):
        f_6e15_120_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))        
        
f_15e15_120_LT = open('Annealing_Data/LTAnn_15e15_120um.txt','w')
time_LT_15e15 = ["6.5°C Annealing [d]" ,105.8, 138.8]
timeerr_LT_15e15= ["Annealing Uncertainty [d]" ,75,76]
df_120um_15e15_LT = [df_15e15_120um_LT_21min, df_15e15_120um_LT_33d]
l=createlist(time_LT_15e15,timeerr_LT_15e15,df_120um_15e15_LT,.55480395)
for x in zip(*l):
        f_15e15_120_LT.write("{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10}\n".format(*x))                        
        
