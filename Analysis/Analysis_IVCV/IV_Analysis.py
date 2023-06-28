# -*- coding: utf-8 -*-
"""
Created on Thu Mar 16 17:07:48 2023

@author: Leena
"""


import matplotlib.colors as mcolors
import numpy as np
import matplotlib.pyplot as plt
#%matplotlib inline
#import seaborn.apionly as sns
#plt.style.use('seaborn-whitegrid')
import pandas as pd
pd.set_option("display.max_rows", None, "display.max_columns", None)
import seaborn as sns
#import plotly.graph_objects as go
#import plotly.express as px
from matplotlib.font_manager import FontProperties
from collections import Counter
from itertools import groupby
from scipy.optimize import curve_fit
from math import exp

#import prettypyplot as pplt

#font = {'family' : 'normal',
#        'weight' : 'normal',
 #       'size'   : 18}

import constants as cnst

import os
os.makedirs('plots', exist_ok=True)

plt.style.use('seaborn-dark-palette')
#plt.rc('font', **font)
fs = 21
size = (15,10)
fsL=14
size = (8,6)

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
plt.rcParams['xtick.minor.visible'] = True
plt.rcParams['ytick.minor.visible'] = True

    
def makeDataFrame(filename, skiprows=12):

    read = pd.read_csv(filename, 
                       names=['Volt_nom','volt_meas','I','I_err', 'ileak'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter='\t')

    return read
    
def makeDataFrameSSD(filename, skiprows=65,skipfooter = 1):

    read = pd.read_csv(filename, 
                       names=['Volt_nom','I','ipad'],
                       decimal='.',
                       skiprows=skiprows,
                       skipfooter=skipfooter,
                       engine='python',
                       delimiter='\t')

    return read    
    
def plotIV(frame,  label, marker, T_target = 20, T_meas = -20):
    convFactor = currentConvFactor(T_target, T_meas)
    plt.errorbar(abs(frame['volt_meas']), frame['I']*1E06 *convFactor, frame['I_err']*1E06 *convFactor,
                 label =label,
                 fmt = '--', capsize = 8,
                 marker = marker,
                 markersize = 12)
    plt.xlabel(r'Voltage [V]', loc='right',fontsize = fs)
    plt.ylabel(r'Current [uA]', loc='top',fontsize = fs)

def plotIV_SSD(frame,  label, marker, T_target = -20, T_meas = -20):
    convFactor = currentConvFactor(T_target, T_meas)
    plt.plot(abs(frame['Volt_nom']), abs(frame['ipad']*1E06 *convFactor),
                 label =label,
                 marker = marker,
                 markersize = 12)
    plt.xlabel(r'Voltage [V]', loc='right',fontsize = fs)
    plt.ylabel(r'Current [$\mu$A]', loc='top',fontsize = fs)
    
def toKelvin(T):
    return 273.15 + T

def currentConvFactor(T_target = 20, T_meas = -20):
    T1 = toKelvin(T_target)
    T0 = toKelvin(T_meas)
    return (T1/T0)**2 * exp(cnst.Eef/(2*cnst.KB) * (1/T0 - 1/T1))

def alpha (frame, thickness, T_target = -20, T_meas = -24):
    thickness=thickness
    convFactor = currentConvFactor(T_target, T_meas)
    I = frame.loc[frame['Volt_nom']== -600]['I']*1e3*convFactor
    Ierr = frame.loc[frame['Volt_nom']== -600]['I_err'] *1e3*convFactor
    area = 0.2595
    return (I)/(area*thickness*1e-4)
def alpha_SSD (frame, thickness):
    thickness=thickness
    I = frame.loc[frame['Volt_nom']== -600]['ipad']*-1e3
    Ierr = frame.loc[frame['Volt_nom']== -600]['ipad'] *-1e3
    area = 0.2595
    return (I)/(area*thickness*1e-4)



def testIrradiated():

    df_200um_4e15 = makeDataFrame ('data/iv_N4792_11_LL_200um_4e15_80min_neg20C_diode.dat')
    df_300um_2e15 = makeDataFrame ('data/iv_N4791_12_LL_300um_2e15_80min_neg20C_diode.dat')
    df_120um_1e16 = makeDataFrame ('data/iv_N4789_12_UL_120um_1e16_80min_neg20C_diode.dat')

    #print (df_120um_23C)

    fig = plt.figure(figsize=size)

    plotIV(df_120um_1e16,'120um, 1e16, 80min  -20°C', marker = 'x')
    plotIV(df_200um_4e15,'200um, 4e15, 80min  -20°C', marker = 'o')
    plotIV(df_300um_2e15,'300um, 2e15, 80min  -20°C', marker = 'v')

    plt.legend(frameon = False, fontsize = fsL, ncol=1)

    #plt.ylim(0,150)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Curr_vs_Volt_Irr.pdf', format='pdf', dpi=1200)
    
    
    fig = plt.figure (figsize=size)
    plt.plot(1e16,alpha_1(df_120um_1e16,120), label="120um sensors, Particulars", marker = 'x', color='black',markersize = 12)  
    plt.plot(4e15,alpha_1(df_200um_4e15,200), label="200um sensors, Particulars", marker = 'o', color='blue',markersize = 12)  
    plt.plot(2e15,alpha_1(df_300um_2e15,300), label="300um sensors, Particulars", marker = '*', color='red',markersize = 12)  
    plt.xlabel("Fluence [$n_{eq}/cm^2$]",fontsize = fs)
    plt.ylabel("I(600V)/V [mA/$cm^3$]", loc='top',fontsize = fs)
    plt.legend(frameon = False, fontsize = fsL, ncol=1)
    plt.tight_layout()
    #plt.ylim(0,150)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Alpha_plot.pdf', format='pdf', dpi=1200)

def testUnirradiated():

    df_test = makeDataFrame('data/iv_N4789_14_LR_120um_IV_23C_2_diode.dat')

    fig = plt.figure(figsize=size)
    plt.minorticks_on()

    plotIV(df_test,'120um,  +23°C', marker = 'x', T_target = 23, T_meas = 23)
    plotIV(df_test,'120um,  +20°C (conv)', marker = 'o', T_target = 20, T_meas = 23)

    plt.legend(frameon = False, fontsize = fsL, ncol=1)

    #plt.ylim(0,150)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Curr_vs_Volt_Unirr.pdf', format='pdf', dpi=1200)


def main():

    # testIrradiated()
    testUnirradiated()


if __name__ == '__main__':
    main()
