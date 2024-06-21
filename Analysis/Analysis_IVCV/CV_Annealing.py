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
pd.set_option('display.max_rows', None, 'display.max_columns', None)
import seaborn as sns
#import plotly.graph_objects as go
#import plotly.express as px
from matplotlib.font_manager import FontProperties
from collections import Counter
from itertools import groupby
from scipy.optimize import curve_fit
from cmath import pi
import os
os.makedirs('plots', exist_ok=True)

inpath = '/data_60C'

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

setupfile = 'fit_setup.csv'
blacklistfile = 'blacklist.txt'



def makeDataFrame(filename, openCorr, skiprows=1):
    read = pd.read_csv(filename,
                       names=['time','Volt_nom', 'volt_meas', 'C_s','1/c2','C_p','freq', 'R', 'R_err', 'X', 'X_err',
                                'ileak'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter=';')
    read['V'] = abs(read['volt_meas'])
    read['1/Cs2'] = (1/(read['C_s']-openCorr))**2
    read['1/Cs2_norm'] = read['1/Cs2'] / max(read['1/Cs2'])
    return read
##        w = freq*2*pi
#        Rp = 1/(cv.cond)
   #       cv['cs'] = (cv.cond**2 + w**2 * (cv.cp)**2 )/(w**2 * (cv.cp))

def makeAnnealingFrame(filename,skiprows=1):
     read = pd.read_csv(filename,
                        names = ['time','timeerr','V'],
                        decimal = '.',
                        skiprows=skiprows,
                        engine = 'python',
                        delimiter=',')
     read ['time']  = abs(read['time'])
     read ['V_sat'] = abs(read['V'])
     read ['timeerr'] = abs(read['timeerr'])
     return read
 
def plotVsat(frame, label, color, marker):
    plt.errorbar(frame['time'],frame['V_sat'], yerr=0.05*frame['V_sat'],xerr=frame['timeerr'],
             label=label,
             marker=marker,
             markersize=15,
             capsize=8,
             color=color,
             linestyle ='')
    plt.xscale('log')
    plt.ylabel(r'Saturation Voltage [V]', loc='top',fontsize=fs) 
def plotVsatEC(frame, label, color, marker):
    plt.errorbar(frame['time'],frame['V_sat'], yerr=0.1*frame['V_sat'],xerr=frame['timeerr'],
             label=label,
             marker=marker,
             markersize=15,
             capsize=8,
             color=color,
             linestyle ='')
    plt.xscale('log')
    plt.ylabel(r'Saturation Voltage [V]', loc='top',fontsize=fs) 
        
def plotCV(frame,  label, color, marker):
    plt.plot(frame['V'], frame['C_s'],
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10, 
                 color = color)
    plt.xlabel(r'Voltage [V]', loc='right',fontsize = fs)
    plt.ylabel(r'Capacitance [F]', loc='top',fontsize = fs)
    
    
def plotCV2(frame,  label, color,  marker):
    plt.plot(frame['V'], frame['1/Cs2'],
                 label =label,
                 color=color,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10)
    plt.xlabel(r'Voltage [V]', loc='right',fontsize = fs)
    plt.ylabel(r'1/C^2[ 1/F^2]', loc='top',fontsize = fs)

def plotCV2_norm(frame,  label='',  marker='.'):
    plt.plot(frame['V'], frame['1/Cs2_norm'],
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10)
    plt.xlabel(r'Voltage [V]', loc='right',fontsize = fs)
    plt.ylabel(r'norm 1/C^2[ 1/F^2]', loc='top',fontsize = fs)
  
 

    
def testIrradiated():
    openCorr2508=4.98322672988460E-11
    openCorr3008=4.98286945190806E-11
    openCorr1010=4.98418735E-11
    df_120_6e15_60C=makeAnnealingFrame('results60C_120um_6e15.csv')
    df_120_15e15_60C=makeAnnealingFrame('results60C_120um_15e15.csv')
    df_200_4e15_60C=makeAnnealingFrame('results60C_200um_4e15.csv')
    df_200_6e15_60C=makeAnnealingFrame('results60C_200um_6e15.csv')

    props = dict(boxstyle='square', facecolor='white', alpha=0.5)
    
    
    fig,ax = plt.subplots(figsize=size)

    plotVsat(df_200_4e15_60C, '200um, 4e15',color= 'blue', marker = 'x')
    plotVsat(df_200_6e15_60C, '200um, 6e15',color= 'lightblue', marker = 'x')
    plotVsat(df_120_6e15_60C, '120um, 6e15',color= 'black', marker = 'x')
    plotVsat(df_120_15e15_60C, '120um, 1.5e16',color= 'grey', marker = 'x')
    plt.axhline(y = 900, color = 'lightcoral', linestyle = '--')#, label= "93fC")
    
    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.xlabel(r'60°C Annealing Time [min]', loc='right', fontsize = fs)
    plt.ylim(0,1700)
    ax.text(0.05, 0.72, "CMS HGCAL Preliminary", transform=ax.transAxes,  fontsize=14,
        verticalalignment='top', bbox=props)

    plt.savefig('plots/Saturation_voltage.pdf', format='pdf', dpi=1200)
   
 
     
    fig, ax = plt.subplots(figsize=size)
    plt.errorbar(4e15,776.8832406758685,xerr=4e14,yerr=0.05*776.8832406758685,label='200um Batch 1', marker='*', markersize=15,capsize=8,color='blue')
    plt.errorbar(6e15,924.4058282549329,xerr=6e14,yerr=0.05*924.4058282549329, marker='*', markersize=15,capsize=8,color='blue')
    plt.errorbar(4e15,787.6774961359837,xerr=4e14,yerr=0.05*787.6774961359837,label='200um Batch 2 ', marker='x', markersize=15,capsize=8,color='lightblue')
    plt.errorbar(6e15,843.4259179930352,xerr=6e14,yerr=0.05*843.4259179930352, marker='x', markersize=15,capsize=8,color='lightblue')
    plt.errorbar(4e15,790.3465032168716,xerr=4e14,yerr=0.05*790.3465032168716,label='200um Batch 3', marker='.', markersize=15,capsize=8,color='lightskyblue')
    plt.errorbar(6e15,857.9750419242288,xerr=6e14,yerr=0.05*857.9750419242288, marker='.', markersize=15,capsize=8,color='lightskyblue')
    plt.errorbar(6e15,366.913166582695,xerr=6e14,yerr=0.05*366.913166582695,label='120um Batch 1', marker='*', markersize=15,capsize=8,color='black')
    plt.errorbar(1.5e16,589.2598885793734,xerr=1.5e15,yerr=0.05*589.2598885793734,marker='*', markersize=15,capsize=8,color='black')
    plt.errorbar(6e15,365.9376499466722,xerr=6e14,yerr=0.05*365.9376499466722,label='120um Batch 2', marker='x', markersize=15,capsize=8,color='grey')
    plt.errorbar(15e15,591.2725589973368,xerr=15e14,yerr=0.05*591.2725589973368, marker='x', markersize=15,capsize=8,color='grey')
    plt.errorbar(6e15,319.9419414546636,xerr=6e14,yerr=0.05*319.9419414546636,label='120um Batch 3', marker='.', markersize=15,capsize=8,color='lightgrey')
    plt.errorbar(15e15,605.1709798581492,xerr=15e14,yerr=0.05*605.1709798581492, marker='.', markersize=15,capsize=8,color='lightgrey')
    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.xlabel(r'Target Fluence [$n_{eq}/cm^2$]', loc="center",fontsize = fs)
    plt.ylim(0,1000)
    plt.ylabel(r'Saturation Voltage [V]', loc='top',fontsize=fs) 
    ax.text(0.05, 0.1, "CMS HGCAL Preliminary", transform=ax.transAxes,  fontsize=14,
        verticalalignment='top', bbox=props)
   
    plt.savefig('plots/Saturation_voltages_noadd.pdf', format='pdf', dpi=1200)
    
def testUnirradiated():

    openCorr1010=4.98418735E-11
    
    openCorr1611=5.02765972816667E-11
    #df_test = makeDataFrame ('data/cv_N4789_14_LR_120um_CV_23C_Diode.dat')

    df_Oldbox_200um = makeDataFrame('200um_UIRAD__oldbox_CV.csv',openCorr=openCorr1010)
    df_Newbox_200um = makeDataFrame('200um_UIRAD_newbox_CV.csv',openCorr=openCorr1611)
    fig = plt.figure(figsize=size)
    plotCV2(df_Oldbox_200um,'Old Decoupling box', color='grey',marker = '.')
    plotCV2(df_Newbox_200um,'New Decoupling box', color='black',marker = 'x')

    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tick_params(axis='both', which='major', labelsize=17)

    plt.savefig('plots/Box_Comparison.pdf', format='pdf', dpi=1200)

    """fig = plt.figure(figsize=size)
    
    plotCV2(df_test,'120um, 23°C',marker = '.')
    plt.legend(frameon = False, fontsize = fsL, ncol=2)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Cap2_vs_Volt_unirr.pdf', format='pdf', dpi=1200)
"""

def setFitRange(df_fit,outname):
        print('Enter C start')
        C_start = float(input())
        print('Enter C stop')
        C_stop = float(input())
        df_fit.loc[len(df_fit)] = [outname, C_start, C_stop]
        df_fit.to_csv(setupfile,index=False)

def fitOne(df_fit,blacklist,infile,second_attempt=False):
    openCorr1611=5.02765972816667E-11
    outname = infile.split('/')[-1].replace('.csv','')+'_'+infile.split('/')[-2]

    if outname in blacklist:
        print('\nsample {} in blacklist, nothing done\n'.format(outname))
        return

    if not second_attempt: print('processing\n',outname)
    else: print('\nre-processing {}, please enter new fit range\n'.format(outname))
    df = makeDataFrame(infile,openCorr=openCorr1611)

    first_fit = False
    if not outname in list(df_fit['sample']):
        first_fit = True
        fig = plt.figure(figsize=size)
        plotCV2_norm(df)
        plt.show(block=False)
        
        while True and not second_attempt:
            print('Keep this measurement? [y/n]')
            decision = input()
            if decision.lower() in ['y','n']:
                break

        if not second_attempt and decision.lower() == 'n':

            blacklist.append(outname)
            obl = open(blacklistfile,'w')
            obl.write('\n'.join(blacklist))
            obl.close()

            plt.close()
            print()

            return

        setFitRange(df_fit,outname)
        plt.close()

    low_fit = df[df['1/Cs2_norm'].gt(df_fit[df_fit['sample']==outname]['C_start'].values[0])]
    low_fit = low_fit[low_fit['1/Cs2_norm'].lt(df_fit[df_fit['sample']==outname]['C_stop'].values[0])]
    high_fit = df[df['1/Cs2_norm'].ge(.985)]

    a_low, b_low = np.polyfit(low_fit['V'],low_fit['1/Cs2'],1)
    a_high, b_high = np.polyfit(high_fit['V'],high_fit['1/Cs2'],1)

    V_dep = (b_high-b_low)/(a_low-a_high)
    print('V_dep = {}\n'.format(V_dep))

    df['low_fit'] = a_low * df['V'] + b_low
    df['high_fit'] = a_high * df['V'] + b_high
    df_low = df[df['low_fit'].le(max(df['1/Cs2']))]

    fig = plt.figure(figsize=size)

    plotCV2(df,outname.split('_Diode_')[0], marker = '.', color="black")

    plt.plot(df_low['V'], df_low['low_fit'])
    plt.plot(df['V'], df['high_fit'])


    while True and first_fit:

        plt.show(block=False)

        while True:
            print('Is fit OK? [y/n]')
            decision = input()
            if decision.lower() in ['y','n']:
                break

        if decision.lower() == 'n':
            plt.close()
            df_fit = df_fit.drop(len(df_fit)-1)
            df_fit.to_csv(setupfile,index=False)
            return fitOne(df_fit,blacklist,infile,second_attempt=True) #recursive
        else: break

    plt.legend(frameon = False, fontsize = fsL)
    plt.savefig('plots/{}.pdf'.format(outname), format='pdf', dpi=1200)
    plt.close()

    return outname, V_dep


def fitAll(rootdir):
    openCorr1611=5.02765972816667E-11
    infiles = []
    for root, subdirs, files in os.walk(rootdir):
        fs = [f for f in files if f.startswith('N8740_1') and f.endswith('.csv') and 'CV' in f]
        for f in fs:
            infiles.append(os.path.join(root,f))

    if not os.path.isfile(setupfile):
        df_fit = pd.DataFrame(columns=['sample','C_start','C_stop'])
    else: df_fit = pd.read_csv(setupfile)

    if os.path.isfile(blacklistfile):
        ibl = open(blacklistfile,'r')
        blacklist = ibl.read().splitlines()
    else: blacklist = []


    df_dep = pd.DataFrame(columns=['sample','V_dep'])

    for infile in infiles:

        #keep this, otherwise a problem in recursive function
        if os.path.isfile(setupfile):
            df_fit = pd.read_csv(setupfile)

        result = fitOne(df_fit,blacklist,infile)
        if not result is None:
            df_dep.loc[len(df_dep)] = result

    df_dep.to_csv('results_200um_4e15_60C_1.csv',index=False)



def main():

     testIrradiated()
     #testUnirradiated()
   # fitAll(inpath)
     #fitAllSSD(inpath,2000)
  

if __name__ == '__main__':
    main()
