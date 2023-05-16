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
plt.minorticks_on()

    
def makeDataFrame(filename, skiprows=12):

    read = pd.read_csv(filename, 
                       names=['Volt_nom','volt_meas','I','I_err', 'ileak'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter='\t')

    df = pd.DataFrame({'U':read['volt_meas'].values,
                       'ileak': read['ileak'].values,
                       'I':read['I'].values,
                       'I_err':read['I_err'].values,
                   })
    return df
    
    
    
def plotIV(frame,  label, marker, T_target = 20, T_meas = -20):
    convFactor = currentConvFactor(T_target, T_meas)
    plt.errorbar(abs(frame['U']), frame['I']*1E06 *convFactor, frame['I_err']*1E06 *convFactor,
                 label =label,
                 fmt = '--', capsize = 8,
                 marker = marker,
                 markersize = 12)
    plt.xlabel(r'Voltage [V]', loc='right',fontsize = fs)
    plt.ylabel(r'Current [uA]', loc='top',fontsize = fs)


def toKelvin(T):
    return 273.15 + T

def currentConvFactor(T_target = 20, T_meas = -20):
    T1 = toKelvin(T_target)
    T0 = toKelvin(T_meas)
    return (T1/T0)**2 * exp(cnst.Eef/(2*cnst.KB) * (1/T0 - 1/T1))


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
