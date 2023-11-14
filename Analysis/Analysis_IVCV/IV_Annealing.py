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
fs = 19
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
                       names=['Time','Time_err','Alpha400','Alpha400_err1', 'Alpha400_err2','Alpha600','Alpha600_err1', 'Alpha600_err2','Alpha800','Alpha800_err1', 'Alpha800_err2'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter=';')

    return read
   
       
def plot_alpha(frame, label, voltage, color,marker):

        plt.minorticks_on()
        if voltage==400:
            plt.ylabel(r'I(400V)/V [mA/$cm^3$]',loc="top", fontsize = fs)
            plt.errorbar(frame['Time'], frame['Alpha400'], yerr=[abs(frame['Alpha400_err1']),frame['Alpha400_err2']], xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            marker=marker,
            color=color,
            markersize = 13, 
            capsize = 8)
        elif voltage==600:
            plt.ylabel(r'I(600V)/V [mA/$cm^3$]',loc="top", fontsize = fs)
            plt.errorbar(frame['Time'], frame['Alpha600'], yerr=[abs(frame['Alpha600_err1']),frame['Alpha600_err2']], xerr=frame['Time_err'],
            fmt = '--',
            label =label,
            color=color,
            marker=marker,
            markersize = 13, 
            capsize = 8)
        elif voltage==800:
            plt.ylabel(r'I(800V)/V [mA/$cm^3$]',loc="top", fontsize = fs)
            plt.errorbar(frame['Time'], frame['Alpha800'], yerr=[abs(frame['Alpha800_err1']),frame['Alpha800_err2']], xerr=frame['Time_err'],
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

plot_alpha(df_2e15_300um_60C,"300um, 2e15",400, 'red', '*')
plot_alpha(df_4e15_300um_60C,"300um, 4e15",400, 'lightcoral','x')
plot_alpha(df_4e15_200um_60C,"200um, 4e15",400, 'blue','.')
plot_alpha(df_6e15_200um_60C,"200um, 6e15",400, 'lightblue','v')
plot_alpha(df_8e15_200um_60C,"200um, 8e15",400, 'lightskyblue',',')
plot_alpha(df_6e15_120um_60C,"120um, 6e15",400, 'black','<')
plot_alpha(df_15e15_120um_60C,"120um, 1.5e16",400, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/60C_Annealing400V.pdf", format='pdf', dpi=1200,bbox_inches="tight")    
  
fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_60C,"300um, 2e15",600, 'red', '*')
plot_alpha(df_4e15_300um_60C,"300um, 4e15",600, 'lightcoral','x')
plot_alpha(df_4e15_200um_60C,"200um, 4e15",600, 'blue','.')
plot_alpha(df_6e15_200um_60C,"200um, 6e15",600, 'lightblue','v')
plot_alpha(df_8e15_200um_60C,"200um, 8e15",600, 'lightskyblue',',')
plot_alpha(df_6e15_120um_60C,"120um, 6e15",600, 'black','<')
plot_alpha(df_15e15_120um_60C,"120um, 1.5e16",600, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/60C_Annealing600V.pdf", format='pdf', dpi=1200,bbox_inches="tight")     

fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_60C,"300um, 2e15",800, 'red', '*')
plot_alpha(df_4e15_300um_60C,"300um, 4e15",800, 'lightcoral','x')
plot_alpha(df_4e15_200um_60C,"200um, 4e15",800, 'blue','.')
plot_alpha(df_6e15_200um_60C,"200um, 6e15",800, 'lightblue','v')
plot_alpha(df_8e15_200um_60C,"200um, 8e15",800, 'lightskyblue',',')
plot_alpha(df_6e15_120um_60C,"120um, 6e15",800, 'black','<')
plot_alpha(df_15e15_120um_60C,"120um, 1.5e16",800, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'60°C Annealing Time [min]', loc="right",fontsize = fs)
plt.savefig("plots/60C_Annealing800V.pdf", format='pdf', dpi=1200,bbox_inches="tight")     



fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_RT,"300um, 2e15",400, 'red', '*')
plot_alpha(df_4e15_300um_RT,"300um, 4e15",400, 'lightcoral','x')
plot_alpha(df_4e15_200um_RT,"200um, 4e15",400, 'blue','.')
plot_alpha(df_6e15_200um_RT,"200um, 6e15",400, 'lightblue','v')
plot_alpha(df_8e15_200um_RT,"200um, 8e15",400, 'lightskyblue',',')
plot_alpha(df_6e15_120um_RT,"120um, 6e15",400, 'black','<')
plot_alpha(df_15e15_120um_RT,"120um, 1.5e16",400, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/RT_Annealing400V.pdf", format='pdf', dpi=1200,bbox_inches="tight")    
 
 
fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_RT,"300um, 2e15",600, 'red', '*')
plot_alpha(df_4e15_300um_RT,"300um, 4e15",600, 'lightcoral','x')
plot_alpha(df_4e15_200um_RT,"200um, 4e15",600, 'blue','.')
plot_alpha(df_6e15_200um_RT,"200um, 6e15",600, 'lightblue','v')
plot_alpha(df_8e15_200um_RT,"200um, 8e15",600, 'lightskyblue',',')
plot_alpha(df_6e15_120um_RT,"120um, 6e15",600, 'black','<')
plot_alpha(df_15e15_120um_RT,"120um, 1.5e16",600, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/RT_Annealing600V.pdf", format='pdf', dpi=1200,bbox_inches="tight")  

fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_RT,"300um, 2e15",800, 'red', '*')
plot_alpha(df_4e15_300um_RT,"300um, 4e15",800, 'lightcoral','x')
plot_alpha(df_4e15_200um_RT,"200um, 4e15",800, 'blue','.')
plot_alpha(df_6e15_200um_RT,"200um, 6e15",800, 'lightblue','v')
plot_alpha(df_8e15_200um_RT,"200um, 8e15",800, 'lightskyblue',',')
plot_alpha(df_6e15_120um_RT,"120um, 6e15",800, 'black','<')
plot_alpha(df_15e15_120um_RT,"120um, 1.5e16",800, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'21°C Annealing Time [h]', loc="right",fontsize = fs)
plt.savefig("plots/RT_Annealing800V.pdf", format='pdf', dpi=1200,bbox_inches="tight") 



fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_LT,"300um, 2e15",400, 'red', '*')
plot_alpha(df_4e15_300um_LT,"300um, 4e15",400, 'lightcoral','x')
plot_alpha(df_4e15_200um_LT,"200um, 4e15",400, 'blue','.')
plot_alpha(df_6e15_200um_LT,"200um, 6e15",400, 'lightblue','v')
plot_alpha(df_8e15_200um_LT,"200um, 8e15",400, 'lightskyblue',',')
plot_alpha(df_6e15_120um_LT,"120um, 6e15",400, 'black','<')
plot_alpha(df_15e15_120um_LT,"120um, 1.5e16",400, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/LT_Annealing400V.pdf", format='pdf', dpi=1200,bbox_inches="tight")    
 
 
fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_LT,"300um, 2e15",600, 'red', '*')
plot_alpha(df_4e15_300um_LT,"300um, 4e15",600, 'lightcoral','x')
plot_alpha(df_4e15_200um_LT,"200um, 4e15",600, 'blue','.')
plot_alpha(df_6e15_200um_LT,"200um, 6e15",600, 'lightblue','v')
plot_alpha(df_8e15_200um_LT,"200um, 8e15",600, 'lightskyblue',',')
plot_alpha(df_6e15_120um_LT,"120um, 6e15",600, 'black','<')
plot_alpha(df_15e15_120um_LT,"120um, 1.5e16",600, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/LT_Annealing600V.pdf", format='pdf', dpi=1200,bbox_inches="tight")  

fig = plt.figure(figsize=size)

plot_alpha(df_2e15_300um_LT,"300um, 2e15",800, 'red', '*')
plot_alpha(df_4e15_300um_LT,"300um, 4e15",800, 'lightcoral','x')
plot_alpha(df_4e15_200um_LT,"200um, 4e15",800, 'blue','.')
plot_alpha(df_6e15_200um_LT,"200um, 6e15",800, 'lightblue','v')
plot_alpha(df_8e15_200um_LT,"200um, 8e15",800, 'lightskyblue',',')
plot_alpha(df_6e15_120um_LT,"120um, 6e15",800, 'black','<')
plot_alpha(df_15e15_120um_LT,"120um, 1.5e16",800, 'grey','>')
plt.tight_layout() 
plt.xlabel(r'6.5°C Annealing Time [d]', loc="right",fontsize = fs)
plt.savefig("plots/LT_Annealing800V.pdf", format='pdf', dpi=1200,bbox_inches="tight") 

