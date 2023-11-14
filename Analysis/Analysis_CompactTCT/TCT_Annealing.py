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

#import prettypyplot as pplt

#font = {'family' : 'normal',
#        'weight' : 'normal',
 #       'size'   : 18}

plt.style.use('seaborn-dark-palette')
#plt.rc('font', **font)
fs = 21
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


    
def makeDataFrame(filename, skiprows=1):

    read = pd.read_csv(filename, 
                       names=['Time','Time_err','CC400','CC400_err', 'CCE400','CC600','CC600_err', 'CCE600','CC800','CC800_err', 'CCE800'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter=';')

    return read
   
       
def plot_CC(frame, label, voltage, color,marker):
        x = np.linspace(1, 600, 100)
        plt.axhline(y = 138.308191940752, color = 'red', linestyle = '--')#, label= "140fC")
        plt.fill_between(x, 138.308191940752- 3.917055, 138.308191940752+3.917055,facecolor= 'mistyrose')
        plt.axhline(y =  97.669853, color = 'blue', linestyle = '--')#, label= "93fC")
        plt.fill_between(x, 97.669853-3.010992, 97.669853+3.010992,facecolor= 'lightcyan')
        plt.axhline(y = 55.480395, color = 'black', linestyle = '--')#, label= "56fC")
        plt.fill_between(x, 55.480395- 1.880653,55.480395+ 1.880653,facecolor= 'whitesmoke')
        plt.ylabel(r'Collected Charge [fC]',loc="top", fontsize = fs)
        plt.minorticks_on()
        if voltage==400:
           plt.errorbar(frame['Time'], frame['CC400'], yerr=(frame['CC400_err']), xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            marker=marker,
            color=color,
            markersize = 13, 
            capsize = 8)
        elif voltage==600:
           plt.errorbar(frame['Time'], frame['CC600'], yerr=(frame['CC600_err']), xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            color=color,
            marker=marker,
            markersize = 13, 
            capsize = 8)
        elif voltage==800:
           plt.errorbar(frame['Time'], frame['CC800'], yerr=(frame['CC800_err']), xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            marker=marker,
            color=color,
            markersize = 13, 
            capsize = 8)   
        
        plt.xscale('log')
        plt.legend(frameon = False, fontsize = 14, ncol=2)
        plt.tick_params(axis="both", which="major", labelsize=15)
        plt.tight_layout()    
        
        
def plot_CCE(frame,label,voltage,color,marker):
    plt.ylabel(r'Collected Charge  Efficiency[%]',loc="top", fontsize = fs)
    plt.axhline(y = 50, color = 'red', linestyle = '--')
    plt.ylim(0,100)
    plt.minorticks_on()
    if voltage==400:
        plt.errorbar(frame['Time'], frame['CCE400'], yerr=(frame['CCE400']*0.03), xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            marker=marker,
            color=color,
            markersize = 13, 
            capsize = 8)
        
    if voltage==600:
        plt.errorbar(frame['Time'], frame['CCE600'], yerr=(frame['CCE600']*0.03), xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            color=color,
            marker=marker,
            markersize = 13, 
            capsize = 8)    
        
    if voltage==800:
        plt.errorbar(frame['Time'], frame['CCE800'], yerr=(frame['CCE800']*0.03), xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            color=color,
            marker=marker,
            markersize = 13, 
            capsize = 8)
    plt.xscale('log')
    plt.legend(frameon = False, fontsize = 14, ncol=2)
    plt.tick_params(axis="both", which="major", labelsize=15)
    plt.tight_layout()


    
df_2e15_300um_60C= makeDataFrame('Annealing_Data/60CAnn_2e15_300um.txt')       
df_4e15_300um_60C= makeDataFrame('Annealing_Data/60CAnn_4e15_300um.txt')       
df_4e15_200um_60C= makeDataFrame('Annealing_Data/60CAnn_4e15_200um.txt')       
df_6e15_200um_60C= makeDataFrame('Annealing_Data/60CAnn_6e15_200um.txt')       
df_8e15_200um_60C= makeDataFrame('Annealing_Data/60CAnn_8e15_200um.txt')       
df_6e15_120um_60C= makeDataFrame('Annealing_Data/60CAnn_6e15_120um.txt')       
df_15e15_120um_60C= makeDataFrame('Annealing_Data/60CAnn_15e15_120um.txt')       
        
df_2e15_300um_RT= makeDataFrame('Annealing_Data/RTAnn_2e15_300um.txt')       
df_4e15_300um_RT= makeDataFrame('Annealing_Data/RTAnn_4e15_300um.txt')       
df_4e15_200um_RT= makeDataFrame('Annealing_Data/RTAnn_4e15_200um.txt')       
df_6e15_200um_RT= makeDataFrame('Annealing_Data/RTAnn_6e15_200um.txt')       
df_8e15_200um_RT= makeDataFrame('Annealing_Data/RTAnn_8e15_200um.txt')       
df_6e15_120um_RT= makeDataFrame('Annealing_Data/RTAnn_6e15_120um.txt')       
df_15e15_120um_RT= makeDataFrame('Annealing_Data/RTAnn_15e15_120um.txt')      

df_2e15_300um_LT= makeDataFrame('Annealing_Data/LTAnn_2e15_300um.txt')       
df_4e15_300um_LT= makeDataFrame('Annealing_Data/LTAnn_4e15_300um.txt')       
df_4e15_200um_LT= makeDataFrame('Annealing_Data/LTAnn_4e15_200um.txt')       
df_6e15_200um_LT= makeDataFrame('Annealing_Data/LTAnn_6e15_200um.txt')       
df_8e15_200um_LT= makeDataFrame('Annealing_Data/LTAnn_8e15_200um.txt')       
df_6e15_120um_LT= makeDataFrame('Annealing_Data/LTAnn_6e15_120um.txt')       
df_15e15_120um_LT= makeDataFrame('Annealing_Data/LTAnn_15e15_120um.txt')     
     
     
        
fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_60C,"300um, 2e15",400, 'red', '*')
plot_CC(df_4e15_300um_60C,"300um, 4e15",400, 'lightcoral','x')
plot_CC(df_4e15_200um_60C,"200um, 4e15",400, 'blue','.')
plot_CC(df_6e15_200um_60C,"200um, 6e15",400, 'lightblue','v')
plot_CC(df_8e15_200um_60C,"200um, 8e15",400, 'lightskyblue',',')
plot_CC(df_6e15_120um_60C,"120um, 6e15",400, 'black','<')
plot_CC(df_15e15_120um_60C,"120um, 1.5e16",400, 'grey','>')
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN400V_60C.pdf", format='pdf', dpi=1200,bbox_inches="tight")    
  
fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_60C,"300um, 2e15",600, 'red', '*')
plot_CC(df_4e15_300um_60C,"300um, 4e15",600, 'lightcoral','x')
plot_CC(df_4e15_200um_60C,"200um, 4e15",600, 'blue','.')
plot_CC(df_6e15_200um_60C,"200um, 6e15",600, 'lightblue','v')
plot_CC(df_8e15_200um_60C,"200um, 8e15",600, 'lightskyblue',',')
plot_CC(df_6e15_120um_60C,"120um, 6e15",600, 'black','<')
plot_CC(df_15e15_120um_60C,"120um, 1.5e16",600, 'grey','>')
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN600V_60C.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_60C,"300um, 2e15",800, 'red', '*')
plot_CC(df_4e15_300um_60C,"300um, 4e15",800, 'lightcoral','x')
plot_CC(df_4e15_200um_60C,"200um, 4e15",800, 'blue','.')
plot_CC(df_6e15_200um_60C,"200um, 6e15",800, 'lightblue','v')
plot_CC(df_8e15_200um_60C,"200um, 8e15",800, 'lightskyblue',',')
plot_CC(df_6e15_120um_60C,"120um, 6e15",800, 'black','<')
plot_CC(df_15e15_120um_60C,"120um, 1.5e16",800, 'grey','>')
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN800V_60C.pdf", format='pdf', dpi=1200,bbox_inches="tight")     


fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_60C,"300um, 2e15",400, 'red', '*')
plot_CCE(df_4e15_300um_60C,"300um, 4e15",400, 'lightcoral','x')
plot_CCE(df_4e15_200um_60C,"200um, 4e15",400, 'blue','.')
plot_CCE(df_6e15_200um_60C,"200um, 6e15",400, 'lightblue','v')
plot_CCE(df_8e15_200um_60C,"200um, 8e15",400, 'lightskyblue',',')
plot_CCE(df_6e15_120um_60C,"120um, 6e15",400, 'black','<')
plot_CCE(df_15e15_120um_60C,"120um, 1.5e15",400, 'grey','>')
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN400V_60C.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_60C,"300um, 2e15",600, 'red', '*')
plot_CCE(df_4e15_300um_60C,"300um, 4e15",600, 'lightcoral','x')
plot_CCE(df_4e15_200um_60C,"200um, 4e15",600, 'blue','.')
plot_CCE(df_6e15_200um_60C,"200um, 6e15",600, 'lightblue','v')
plot_CCE(df_8e15_200um_60C,"200um, 8e15",600, 'lightskyblue',',')
plot_CCE(df_6e15_120um_60C,"120um, 6e15",600, 'black','<')
plot_CCE(df_15e15_120um_60C,"120um, 1.5e16",600, 'grey','>')
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN600V_60C.pdf", format='pdf', dpi=1200,bbox_inches="tight")  

fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_60C,"300um, 2e15",800, 'red', '*')
plot_CCE(df_4e15_300um_60C,"300um, 4e15",800, 'lightcoral','x')
plot_CCE(df_4e15_200um_60C,"200um, 4e15",800, 'blue','.')
plot_CCE(df_6e15_200um_60C,"200um, 6e15",800, 'lightblue','v')
plot_CCE(df_8e15_200um_60C,"200um, 8e15",800, 'lightskyblue',',')
plot_CCE(df_6e15_120um_60C,"120um, 6e15",800, 'black','<')
plot_CCE(df_15e15_120um_60C,"120um, 1.5e16",800, 'grey','>')
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN800V_60C.pdf", format='pdf', dpi=1200,bbox_inches="tight")  


fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_RT,"300um, 2e15",400, 'red', '*')
plot_CC(df_4e15_300um_RT,"300um, 4e15",400, 'lightcoral','x')
plot_CC(df_4e15_200um_RT,"200um, 4e15",400, 'blue','.')
plot_CC(df_6e15_200um_RT,"200um, 6e15",400, 'lightblue','v')
plot_CC(df_8e15_200um_RT,"200um, 8e15",400, 'lightskyblue',',')
plot_CC(df_6e15_120um_RT,"120um, 6e15",400, 'black','<')
plot_CC(df_15e15_120um_RT,"120um, 1.5e16",400, 'grey','>')
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN400V_RT.pdf", format='pdf', dpi=1200,bbox_inches="tight")    
 
 
fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_RT,"300um, 2e15",600, 'red', '*')
plot_CC(df_4e15_300um_RT,"300um, 4e15",600, 'lightcoral','x')
plot_CC(df_4e15_200um_RT,"200um, 4e15",600, 'blue','.')
plot_CC(df_6e15_200um_RT,"200um, 6e15",600, 'lightblue','v')
plot_CC(df_8e15_200um_RT,"200um, 8e15",600, 'lightskyblue',',')
plot_CC(df_6e15_120um_RT,"120um, 6e15",600, 'black','<')
plot_CC(df_15e15_120um_RT,"120um, 1.5e16",600, 'grey','>')
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN600V_RT.pdf", format='pdf', dpi=1200,bbox_inches="tight")  

fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_RT,"300um, 2e15",800, 'red', '*')
plot_CC(df_4e15_300um_RT,"300um, 4e15",800, 'lightcoral','x')
plot_CC(df_4e15_200um_RT,"200um, 4e15",800, 'blue','.')
plot_CC(df_6e15_200um_RT,"200um, 6e15",800, 'lightblue','v')
plot_CC(df_8e15_200um_RT,"200um, 8e15",800, 'lightskyblue',',')
plot_CC(df_6e15_120um_RT,"120um, 6e15",800, 'black','<')
plot_CC(df_15e15_120um_RT,"120um, 1.5e16",800, 'grey','>')
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN800V_RT.pdf", format='pdf', dpi=1200,bbox_inches="tight") 



fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_RT,"300um, 2e15",400, 'red', '*')
plot_CCE(df_4e15_300um_RT,"300um, 4e15",400, 'lightcoral','x')
plot_CCE(df_4e15_200um_RT,"200um, 4e15",400, 'blue','.')
plot_CCE(df_6e15_200um_RT,"200um, 6e15",400, 'lightblue','v')
plot_CCE(df_8e15_200um_RT,"200um, 8e15",400, 'lightskyblue',',')
plot_CCE(df_6e15_120um_RT,"120um, 6e15",400, 'black','<')
plot_CCE(df_15e15_120um_RT,"120um, 1.5e15",400, 'grey','>')
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN400V_RT.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_RT,"300um, 2e15",600, 'red', '*')
plot_CCE(df_4e15_300um_RT,"300um, 4e15",600, 'lightcoral','x')
plot_CCE(df_4e15_200um_RT,"200um, 4e15",600, 'blue','.')
plot_CCE(df_6e15_200um_RT,"200um, 6e15",600, 'lightblue','v')
plot_CCE(df_8e15_200um_RT,"200um, 8e15",600, 'lightskyblue',',')
plot_CCE(df_6e15_120um_RT,"120um, 6e15",600, 'black','<')
plot_CCE(df_15e15_120um_RT,"120um, 1.5e15",600, 'grey','>')
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN600V_RT.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_RT,"300um, 2e15",800, 'red', '*')
plot_CCE(df_4e15_300um_RT,"300um, 4e15",800, 'lightcoral','x')
plot_CCE(df_4e15_200um_RT,"200um, 4e15",800, 'blue','.')
plot_CCE(df_6e15_200um_RT,"200um, 6e15",800, 'lightblue','v')
plot_CCE(df_8e15_200um_RT,"200um, 8e15",800, 'lightskyblue',',')
plot_CCE(df_6e15_120um_RT,"120um, 6e15",800, 'black','<')
plot_CCE(df_15e15_120um_RT,"120um, 1.5e15",800, 'grey','>')
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN800V_RT.pdf", format='pdf', dpi=1200,bbox_inches="tight")     



fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_LT,"300um, 2e15",400, 'red', '*')
plot_CC(df_4e15_300um_LT,"300um, 4e15",400, 'lightcoral','x')
plot_CC(df_4e15_200um_LT,"200um, 4e15",400, 'blue','.')
plot_CC(df_6e15_200um_LT,"200um, 6e15",400, 'lightblue','v')
plot_CC(df_8e15_200um_LT,"200um, 8e15",400, 'lightskyblue',',')
plot_CC(df_6e15_120um_LT,"120um, 6e15",400, 'black','<')
plot_CC(df_15e15_120um_LT,"120um, 1.5e16",400, 'grey','>')
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN400V_LT.pdf", format='pdf', dpi=1200,bbox_inches="tight")    
 
 
fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_LT,"300um, 2e15",600, 'red', '*')
plot_CC(df_4e15_300um_LT,"300um, 4e15",600, 'lightcoral','x')
plot_CC(df_4e15_200um_LT,"200um, 4e15",600, 'blue','.')
plot_CC(df_6e15_200um_LT,"200um, 6e15",600, 'lightblue','v')
plot_CC(df_8e15_200um_LT,"200um, 8e15",600, 'lightskyblue',',')
plot_CC(df_6e15_120um_LT,"120um, 6e15",600, 'black','<')
plot_CC(df_15e15_120um_LT,"120um, 1.5e16",600, 'grey','>')
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN600V_LT.pdf", format='pdf', dpi=1200,bbox_inches="tight")  

fig = plt.figure(figsize=size)
plot_CC(df_2e15_300um_LT,"300um, 2e15",800, 'red', '*')
plot_CC(df_4e15_300um_LT,"300um, 4e15",800, 'lightcoral','x')
plot_CC(df_4e15_200um_LT,"200um, 4e15",800, 'blue','.')
plot_CC(df_6e15_200um_LT,"200um, 6e15",800, 'lightblue','v')
plot_CC(df_8e15_200um_LT,"200um, 8e15",800, 'lightskyblue',',')
plot_CC(df_6e15_120um_LT,"120um, 6e15",800, 'black','<')
plot_CC(df_15e15_120um_LT,"120um, 1.5e16",800, 'grey','>')
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/Charge_Vs_ANN800V_LT.pdf", format='pdf', dpi=1200,bbox_inches="tight") 



fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_LT,"300um, 2e15",400, 'red', '*')
plot_CCE(df_4e15_300um_LT,"300um, 4e15",400, 'lightcoral','x')
plot_CCE(df_4e15_200um_LT,"200um, 4e15",400, 'blue','.')
plot_CCE(df_6e15_200um_LT,"200um, 6e15",400, 'lightblue','v')
plot_CCE(df_8e15_200um_LT,"200um, 8e15",400, 'lightskyblue',',')
plot_CCE(df_6e15_120um_LT,"120um, 6e15",400, 'black','<')
plot_CCE(df_15e15_120um_LT,"120um, 1.5e15",400, 'grey','>')
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN400V_LT.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_LT,"300um, 2e15",600, 'red', '*')
plot_CCE(df_4e15_300um_LT,"300um, 4e15",600, 'lightcoral','x')
plot_CCE(df_4e15_200um_LT,"200um, 4e15",600, 'blue','.')
plot_CCE(df_6e15_200um_LT,"200um, 6e15",600, 'lightblue','v')
plot_CCE(df_8e15_200um_LT,"200um, 8e15",600, 'lightskyblue',',')
plot_CCE(df_6e15_120um_LT,"120um, 6e15",600, 'black','<')
plot_CCE(df_15e15_120um_LT,"120um, 1.5e15",600, 'grey','>')
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN600V_LT.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)
plot_CCE(df_2e15_300um_LT,"300um, 2e15",800, 'red', '*')
plot_CCE(df_4e15_300um_LT,"300um, 4e15",800, 'lightcoral','x')
plot_CCE(df_4e15_200um_LT,"200um, 4e15",800, 'blue','.')
plot_CCE(df_6e15_200um_LT,"200um, 6e15",800, 'lightblue','v')
plot_CCE(df_8e15_200um_LT,"200um, 8e15",800, 'lightskyblue',',')
plot_CCE(df_6e15_120um_LT,"120um, 6e15",800, 'black','<')
plot_CCE(df_15e15_120um_LT,"120um, 1.5e15",800, 'grey','>')
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/ChargeEff_Vs_ANN800V_LT.pdf", format='pdf', dpi=1200,bbox_inches="tight")     
