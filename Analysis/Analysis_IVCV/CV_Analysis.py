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

import os
os.makedirs('plots', exist_ok=True)


#import prettypyplot as pplt

#font = {'family' : 'normal',
#        'weight' : 'normal',
 #       'size'   : 18}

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
plt.rcParams['xtick.top'] = True
plt.rcParams['xtick.direction'] = 'in'
plt.rcParams['ytick.right'] = True
plt.rcParams['ytick.direction'] = 'in'
plt.rcParams['xtick.labelsize'] = 17
plt.rcParams['ytick.labelsize'] = 17
plt.rcParams['xtick.minor.visible'] = True
plt.rcParams['ytick.minor.visible'] = True
plt.rcParams['figure.autolayout'] = True
    
def makeDataFrame(filename, skiprows=11):
    read = pd.read_csv(filename, 
                       names=["Volt_nom","volt_meas","freq","R","R_err","X","X_err",
                              "C_s","C_p", "ileak"],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter='\t')
    return read

    
def plotCV(frame,  label, color, marker):
    plt.plot(abs(frame['volt_meas']), frame['C_s'],
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10, 
                 color = color)
    plt.xlabel(r'Voltage [V]', loc="right",fontsize = fs)
    plt.ylabel(r'Capacitance [F]', loc="top",fontsize = fs)
    
    
def plotCV2(frame,  label,  marker):
    plt.plot(abs(frame['volt_meas']), 1/(frame['C_s']**2),
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10)
    plt.xlabel(r'Voltage [V]', loc="right",fontsize = fs)
    plt.ylabel(r'1/C^2[ 1/F^2]', loc="top",fontsize = fs)
    
    
def testIrradiated():

    df_120um_neg20C = makeDataFrame ('data/cv_N4789_14_LR_120um_CV_neg16C_Diode.dat')
    df_200um_neg20C = makeDataFrame ('data/cv_N4792_13_LR_200um_CV_neg19C_Diode.dat')
    df_300um_neg20C = makeDataFrame ('data/cv_N4791_10_LR_300um_CV_neg20C_2_Diode.dat')
    #print (df_120um_23C)


    fig = plt.figure(figsize=size)
    plotCV(df_120um_neg20C,"120um, -20°C", color='grey',marker = '.')
    plotCV(df_200um_neg20C,"200um, -20°C", color='lightblue',marker = '.')
    plotCV(df_300um_neg20C,"300um, -20°C", color='lightsalmon',marker = '.')

    plt.legend(frameon = False, fontsize = fsL, ncol=2)

    #plt.ylim(0,150)
    plt.tick_params(axis="both", which="major", labelsize=17)
    plt.savefig("plots/Cap_vs_Volt.pdf", format='pdf', dpi=1200)

    fig = plt.figure(figsize=size)

    plotCV2(df_120um_neg20C,"120um, -20°C",marker = '.')
    plotCV2(df_200um_neg20C,"200um, -20°C",marker = '.')
    plotCV2(df_300um_neg20C,"300um, -20°C",marker = '.')
    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    #plt.yscale('log')
    #plt.ylim(5e19,2e21)
    plt.tick_params(axis="both", which="major", labelsize=17)
    plt.savefig("plots/Cap2_vs_Volt.pdf", format='pdf', dpi=1200)


def testUnirradiated():

    df_test = makeDataFrame ('data/cv_N4789_14_LR_120um_CV_23C_Diode.dat')

    fig = plt.figure(figsize=size)
    plotCV(df_test,"120um, 23°C", color='grey',marker = '.')

    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tick_params(axis="both", which="major", labelsize=17)

    plt.savefig("plots/Cap_vs_Volt_unirr.pdf", format='pdf', dpi=1200)

    fig = plt.figure(figsize=size)
    
    plotCV2(df_test,"120um, 23°C",marker = '.')
    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tick_params(axis="both", which="major", labelsize=17)
    plt.savefig("plots/Cap2_vs_Volt_unirr.pdf", format='pdf', dpi=1200)
    

def main():

    # testIrradiated()
    testUnirradiated()


if __name__ == '__main__':
    main()
