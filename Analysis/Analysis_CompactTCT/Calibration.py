# -*- coding: utf-8 -*-
"""
Created on Tue April 03 2023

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
    return v,  n,  m, c ,c2, c2err, I

def makeDataFrame(filename, skips):
    v, n, m, c , c2 ,c2err, I = readData(filename, skips)
    df = pd.DataFrame({'U':v,
                      'noise': n,
                      'MPV':m,
                      'CCE':c,
                      'CCE2':c2,
                      'CCE2err':c2err,
                      'ileak':I})
    return df




def plotCCE(frame,  label, color):
    plt.plot(frame['U'], frame['CCE'],
                 label =label,
                 linestyle = '--',
                 marker = '*',
                 markersize = 10, 
                 color = color)
    plt.xlabel(r'Voltage [V]', loc="right",fontsize = fs)
    plt.ylabel(r'Collected Charge [a.u.]', loc="top",fontsize = fs)
    

   
Conv = pow(10,3)/(50*pow(10,(53/20)))     
def plot(frame, label, plot):
    """ plot = 1: Noise
        plot = 2: Amplitude MPV
        plot = 3: Collected Charge
        plot = 4: Collected Charge from Av. Signal"""
    plt.xlabel(r'Laser intensity [a.u.]', loc="right",fontsize = fs)
   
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
    

df_DUT = makeDataFrame ('file300um_ColdCalib_CFD_30.csv', 1)
df_DUT2 = makeDataFrame ('300um_ColdCalibration.csv', 1)
df_DUT3 = makeDataFrame ('file300um_WarmCalib_CFD_30.csv', 1)

fsL=16
size = (8,6)


def LinFit(x,a,b): 
    y=a*x+b
    return y


fig = plt.figure(figsize=size)
plt.minorticks_on()

plt.errorbar(df_DUT['U'],df_DUT['CCE2']*Conv,(df_DUT['CCE2err'] *Conv)+(df_DUT['CCE2']*Conv*0.012),fmt = '--', markersize = 15, capsize = 8, label='Measurement', color = "black")
plt.xlabel(r'Laser Intensity [mV]',loc="right", fontsize = fs)
plt.ylabel(r'Charge [fC]',loc="top", fontsize = fs)

parameters, covariance = curve_fit(LinFit, df_DUT['U'], df_DUT['CCE2']*Conv)
fit_A = parameters[0]
fit_B = parameters[1]
print("par1 is ", fit_A, "par2 is", fit_B)
fit_y = LinFit(df_DUT['U'], fit_A, fit_B)
plt.plot(df_DUT['U'], fit_y, '-', color='orange', label='Fit')
plt.legend(frameon = False, fontsize = fsL, ncol=1)
plt.axhline(y = 140, color = 'red', linestyle = '--')
plt.tick_params(axis="both", which="major", labelsize=17)
plt.savefig("Calibration_Cold.pdf", format='pdf', dpi=1200,bbox_inches = "tight")



fig = plt.figure(figsize=size)
plt.minorticks_on()

plt.errorbar(df_DUT3['U'],df_DUT3['CCE2']*Conv,(df_DUT3['CCE2err'] *Conv)+(df_DUT3['CCE2']*Conv*0.012),fmt = '--', markersize = 15, capsize = 8, label='Measurement', color = "black")
plt.xlabel(r'Laser Intensity [mV]',loc="right", fontsize = fs)
plt.ylabel(r'Charge [fC]',loc="top", fontsize = fs)

parameters, covariance = curve_fit(LinFit, df_DUT3['U'], df_DUT3['CCE2']*Conv)
fit_A = parameters[0]
fit_B = parameters[1]
print("par1 is ", fit_A, "par2 is", fit_B)
fit_y = LinFit(df_DUT3['U'], fit_A, fit_B)
plt.plot(df_DUT3['U'], fit_y, '-', color='orange', label='Fit')
plt.legend(frameon = False, fontsize = fsL, ncol=1)
plt.axhline(y = 140, color = 'red', linestyle = '--')
plt.tick_params(axis="both", which="major", labelsize=17)
plt.savefig("Calibration_Warm.pdf", format='pdf', dpi=1200,bbox_inches = "tight")
