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
import math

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

    df_200um_4e15_23_LL1_20 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_1.iv')
    df_200um_4e15_23_LL1_22 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_2.iv')
    df_200um_4e15_23_LL1_24 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_3.iv')
    df_200um_4e15_23_LL1_26 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_4.iv')
    df_200um_4e15_23_LL1_28 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_5.iv')
    df_200um_4e15_23_LL1_30 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_6.iv')
    df_200um_4e15_23_LL1_18 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_7.iv')
    df_200um_4e15_23_LL1_16 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_8.iv')
    df_200um_4e15_23_LL1_14 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_9.iv')
    df_200um_4e15_23_LL1_12 = makeDataFrameSSD ('data_IrradCampaign23/N8740_1_LL1_2023-07-26_10.iv')
    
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
    plt.plot(1e16,alpha(df_120um_1e16,120), label="120um sensors, Particulars", marker = 'x', color='black',markersize = 12)  
    plt.plot(4e15,alpha(df_200um_4e15,200), label="200um sensors, Particulars", marker = 'o', color='blue',markersize = 12)  
    plt.plot(2e15,alpha(df_300um_2e15,300), label="300um sensors, Particulars", marker = '*', color='red',markersize = 12)  
    plt.xlabel("Fluence [$n_{eq}/cm^2$]",fontsize = fs)
    plt.ylabel("I(600V)/V [mA/$cm^3$]", loc='top',fontsize = fs)
    plt.legend(frameon = False, fontsize = fsL, ncol=1)
    plt.tight_layout()
    #plt.ylim(0,150)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Alpha_plot.pdf', format='pdf', dpi=1200)

### ARRHENIUS PLOTS / TEMPERATURE STUDIES 
    def LinFit(x,a,b): 
     y=a*x+b
     return y

    k =8.617333262*10**(-5) 
    fig = plt.figure (figsize=size)
    plt.yscale('log')
      
    
    df_200um_4e15=[df_200um_4e15_23_LL1_12,df_200um_4e15_23_LL1_14,df_200um_4e15_23_LL1_16,df_200um_4e15_23_LL1_18,df_200um_4e15_23_LL1_20,df_200um_4e15_23_LL1_22,df_200um_4e15_23_LL1_24,df_200um_4e15_23_LL1_26,df_200um_4e15_23_LL1_28,df_200um_4e15_23_LL1_30]
    Temp=[1/(k*(273.5-12)),1/(k*(273.5-14)),1/(k*(273.5-16)),1/(k*(273.5-18)),1/(k*(273.5-20)),1/(k*(273.5-22)),1/(k*(273.5-24)),1/(k*(273.5-26)),1/(k*(273.5-28)),1/(k*(273.5-30))]
    
    data_dict = {
        '4e15_200um':df_200um_4e15
    }
    
    for label, dataframes in data_dict.items():
        
        x=[]
        alpha = []
        params = []
        
        for df in dataframes:
            x1=math.log(alpha_SSD(df,int(label[label.find('um')-3:label.find('um')])))
            x2=alpha_SSD(df,int(label[label.find('um')-3:label.find('um')]))
            x.append(x1)
            alpha.append(x2)
            parameters, covariance = curve_fit(LinFit, Temp,x)
            fit_A = parameters[0]
            fit_B = parameters[1]
            params.append(fit_A)
            print(label, "a is ", (abs(fit_A)), label, "b is", (fit_B), "cov is", np.sqrt(np.diag(covariance)))
            x_fitted = (np.linspace(np.min(Temp), np.max(Temp), 100))
            fit_y = np.exp(fit_A*x_fitted+fit_B)
            plt.plot(x_fitted ,fit_y, '--', color='red')
            plt.scatter(Temp,alpha, s=150,  label=label, marker='x') 
                   
    plt.xlabel("1/$k_B$T [1/$eV^{-1}$]",fontsize = fs)
    plt.ylabel("I(600V)/V [mA/$cm^3$]", loc='top',fontsize = fs)
    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tight_layout()
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Arrhenius_Fits.pdf', format='pdf', dpi=1200)
    
    plt.figure(figsize=size)
    plt.errorbar([6e15,6e15,6e15,6e15,1.5e16,1.5e16,1.5e16,1.5e16],[0.6138203331755958,0.6086850918977411,0.6031691034688939,0.6015730641016644,0.6038152066674692,0.5949417268754842,0.5999566793554552,0.6014468782849725], yerr=[0.00166852,0.00140106,0.00203856,0.00308844,0.0014652,0.00235618,0.00214782,0.00228036], xerr=[6e14,6e14,6e14,6e14,1.5e15,1.5e15,1.5e15,1.5e15] , color = 'red', fmt = 'o', label= '120um diodes', markersize= 12, capsize= 5)
    plt.errorbar(9.5e15,    0.5927179116397757, yerr= 0.003942954869349045, xerr=9.5e14, color= 'lightcoral',fmt = '.', label= '120um partial sensor', markersize= 12, capsize= 5)
    plt.errorbar([4e15,4e15,4e15,4e15,6e15,6e15,6e15,8e15, 8e15, 8e15], [0.6039468324487736,0.6020162072682652,0.6024913071302193,0.6053899195129735,0.6029427875476396,0.5939274816157926,0.5976522568540249,0.594565591800452,0.5990580075877328,0.5978120632883871], yerr=[0.00152837,0.00141203,0.00183168,0.00292538,0.00222338,0.00090496,0.00087064,0.00114817,0.00205393,0.00173852],xerr=[4e14,4e14,4e14,4e14,6e14,6e14,6e14,8e14, 8e14, 8e14], color = 'blue', fmt = '*', label= '200um diodes', capsize= 5, markersize= 12)
    plt.errorbar(4.93e15,0.6170385263023306, yerr=0.0052749662098548105, xerr=4.93e14, color = 'lightblue', fmt = '^', label= '200um full sensor', capsize= 5, markersize= 12)
    plt.errorbar([2e15,2e15,2e15,2e15,4e15,4e15,4e15],[0.6029495778667767,0.6049813549878783,0.6093397659747608,0.6108645292082256,0.6063110738633356,0.6036979114037627,0.6017044421036973],yerr=[0.00170509,0.00146585,0.00078185,0.00049234,0.0014662,0.00130583,0.00107386],xerr=[2e14,2e14,2e14,2e14,4e14,4e14,4e14], fmt='<', label='300um diodes', color = 'darkgreen',markersize= 12, capsize= 5)
    plt.legend(frameon = False, fontsize = fsL, ncol=1)
    plt.ylim(0.57,0.65)
    plt.xlabel("Fluence [$n_{eq}/cm^2$]",fontsize = fs)
    plt.ylabel("Activation Energy [eV]",fontsize=fs )
    plt.tight_layout()
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Activation_Energy.pdf', format='pdf', dpi=1200)
    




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
