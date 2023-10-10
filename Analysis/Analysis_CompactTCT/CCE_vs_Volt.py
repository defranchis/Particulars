# -*- coding: utf-8 -*-
"""
Created on Tue Feb 20 2023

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


plt.style.use('seaborn-dark-palette')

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



Conv = pow(10,3)/(50*pow(10,(53/20)))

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

def plotCCE(frame,  label, color):
    plt.plot(frame['U'], frame['CCE'],
                 label =label,
                 linestyle = '--',
                 marker = '*',
                 markersize = 10, 
                 color = color)
    plt.xlabel(r'Voltage [V]', loc="right",fontsize = fs)
    plt.ylabel(r'Collected Charge [fC]', loc="top",fontsize = fs)
    
def plotNoise(frame, label):
        plt.errorbar(frame['U'], frame['noise'], frame['noise err'] ,
                 fmt = '-.',
                 label =label,
                 markersize = 10, 
                 capsize = 4)
        
def plot(frame, label, plot):
    """ plot = 1: Noise
        plot = 2: Amplitude MPV
        plot = 3: Collected Charge
        plot = 4: Collected Charge from Av. Signal"""
    plt.xlabel(r'Voltage [V]', loc="right",fontsize = fs)
   
    if plot == 1:
        plt.plot(frame['U'], frame['noise']*1000,
            fmt = '.--',
            label =label,
            markersize = 15)
        plt.ylabel(r'Noise [mV]',loc="top", fontsize = fs)
    elif plot == 2: 
        plt.plot(frame['U'], frame['MPV']*10**3,
            fmt = '.',
            label =label,
            capsize = 8)
        plt.ylabel(r'Signal [mV]',loc="top", fontsize = fs)
    elif plot == 3: 
        plt.errorbar(frame['U'], frame['CCE2']*Conv, (frame['CCE2err'] *Conv)+(frame['CCE2']*Conv*0.012),
            fmt = '--',
            label =label,
            markersize = 15, 
            capsize = 8)
        plt.ylabel(r'Collected Charge [fC]',loc="top", fontsize = fs)
    elif plot == 4: 
        plt.plot(frame['U'], frame['CCE']*Conv,
            linestyle = '--',
            marker = '*',
            label =label)
        plt.ylabel(r'Collected Charge [fC]',loc="top", fontsize = fs)
    
## Plot Charge Collection at certain voltage vs fluence    
def plotC_Fl(frame,fluence, voltage,marker,label,color):
    plt.errorbar(fluence,frame.loc[frame['U']==voltage]['CCE2']*Conv,(frame.loc[frame['U']==voltage]['CCE2err']*Conv)+(frame.loc[frame['U']==voltage]['CCE2']*Conv*0.02), xerr=[fluence*0.1], markersize=12,marker=marker, color=color, label=label)
    plt.xlabel(r'Fluence [$n_{eq}/cm^2$]', loc="right",fontsize = fs)
    plt.ylabel(r'Collected Charge [fC]', loc="top",fontsize = fs)
    plt.xscale('log')
    plt.legend(frameon = False, fontsize = 14, ncol=2, loc= (0.02,0.68))
    plt.tick_params(axis="both", which="major", labelsize=15)
    plt.tight_layout()
    
### Plot Charge Collection Efficiency at certain voltage vs fluence    
def plotCCE_Fl(frame,fluence, fullcharge, voltage,marker,label,color):
    plt.errorbar(fluence,frame.loc[frame['U']==voltage]['CCE2']*Conv/fullcharge,(frame.loc[frame['U']==voltage]['CCE2err']*Conv)+(frame.loc[frame['U']==voltage]['CCE2']*Conv*0.02)/fullcharge, xerr=[fluence*0.1], markersize=12,marker=marker, color=color, label=label)
    plt.ylabel(r'Collected Charge Efficiency [%]', loc="top",fontsize = fs)
    plt.xlabel(r'Fluence [$n_{eq}/cm^2$]', loc="right",fontsize = fs)
    plt.xscale('log')
    plt.tick_params(axis="both", which="major", labelsize=15)
    plt.tight_layout()
 ### Plot Charge Collection vs Annealing time at certain voltage
def plotC_Ann(frame,time, timeerr, voltage,marker,label,color):
    plt.errorbar(time,frame.loc[frame['U']==voltage]['CCE2']*Conv,(frame.loc[frame['U']==voltage]['CCE2err']*Conv)+(frame.loc[frame['U']==voltage]['CCE2']*Conv*0.02), xerr=[timeerr], markersize=12,marker=marker,color=color, label=label)
    plt.ylabel(r'Collected Charge [fC]', loc="top",fontsize = fs)
    plt.xscale('log')
    plt.legend(frameon = False, fontsize = 14, ncol=2, loc= (0.02,0.68))
    plt.tick_params(axis="both", which="major", labelsize=15)
    plt.tight_layout()
  ### Plot Charge Collection efficiency vs annealing time at certain voltage
def plotCCE_Ann(frame,time, timeerr, fullcharge, voltage,marker,label,color):
    plt.errorbar(time,frame.loc[frame['U']==voltage]['CCE2']*Conv/fullcharge,(frame.loc[frame['U']==voltage]['CCE2err']*Conv)+(frame.loc[frame['U']==voltage]['CCE2']*Conv*0.02)/fullcharge, xerr=[timeerr], markersize=12,marker=marker,color=color, label=label)
    plt.ylabel(r'Collected Charge Efficiency [%]', loc="top",fontsize = fs)
    plt.xscale('log')
    plt.tick_params(axis="both", which="major", labelsize=15)
    plt.tight_layout()
    

df_120um = makeDataFrame ('file120um_CFD_30.csv', 1)
df_200um = makeDataFrame ('file200um_CFD_30.csv', 1)
df_300um = makeDataFrame ('file300um_CFD_30.csv', 1)
df_120um_V1 = makeDataFrame ('file120um_V1_CFD_30.csv', 1)
df_200um_V1 = makeDataFrame ('file200um_V1_CFD_30.csv', 1)
df_300um_V1 = makeDataFrame ('file300um_V1_CFD_30.csv', 1)
df_300um_cold =  makeDataFrame ('file300um_ColdTest_CFD_30_2006.csv', 1)

#df_UIRAD.to_csv(r'C:/Users/leena/cernbox/Documents/PhD/TCT/TCT-Timing/UIRAD_Timing.txt', header=None, index=None, sep=';', mode='a')

fsL=14
size = (8,6)

fig = plt.figure(figsize=size)
plt.minorticks_on()

plot(df_300um_cold,"300um V2 sensor, -20°Ç", 3)
plt.legend(frameon = False, fontsize = fsL, ncol=2)

plt.axhline(y = 140, color = 'red', linestyle = '--', label= "140fC")
plt.ylim(0,150)
plt.tick_params(axis="both", which="major", labelsize=17)

plt.savefig("Charge_vs_Volt_Cold.pdf", format='pdf', dpi=1200)

fig = plt.figure(figsize=size)
plt.minorticks_on()

plot(df_120um,"120um V2 sensor", 3)
plot(df_200um,"200um V2 sensor", 3)
plot(df_300um,"300um V2 sensor", 3)
plot(df_120um_V1,"120um V1 sensor", 3)
plot(df_200um_V1,"200um V1 sensor", 3)
plot(df_300um_V1,"300um V1 sensor", 3)
plt.legend(frameon = False, fontsize = fsL, ncol=2)

plt.axhline(y = 140, color = 'red', linestyle = '--', label= "140fC")
plt.axhline(y = 93, color = 'blue', linestyle = '--', label= "93fC")
plt.axhline(y = 56, color = 'black', linestyle = '--', label= "56fC")

plt.ylim(0,150)
plt.tick_params(axis="both", which="major", labelsize=17)

plt.savefig("Charge_vs_Volt.pdf", format='pdf', dpi=1200)
