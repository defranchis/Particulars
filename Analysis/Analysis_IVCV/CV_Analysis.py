# -*- coding: utf-8 -*-
"""
Created on Thu Mar 16 17:07:48 2023

@author: Leena
@modified: Matthias Kettner
"""

import numpy as np
import matplotlib.pyplot as plt
# % matplotlib inline
# plt.style.use('seaborn-whitegrid')
import pandas as pd
pd.set_option('display.max_rows', None, 'display.max_columns', None)
# from scipy.optimize import curve_fit
from typing import Optional
import os

os.makedirs('plots', exist_ok=True)

inpath = '/eos/user/h/hgsensor/HGCAL_test_results/Results_SSD/Particulars/Results/IVCV_Tests/Diodes'

plt.style.use('seaborn-dark-palette')
# plt.rc('font', **font)
font_size = 21
font_size_legend = 14
plot_size = (8, 6)

tick_size = 10
minor_size = 5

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


def makeDataFrame(filename, skiprows=11):
    read = pd.read_csv(filename,
                       names=['Volt_nom', 'volt_meas', 'freq', 'R', 'R_err', 'X', 'X_err',
                              'C_s', 'C_p', 'ileak'],
                       decimal='.',
                       skiprows=skiprows,
                       engine='python',
                       delimiter='\t')
    read['V'] = abs(read['volt_meas'])
    read['1/Cs2'] = (1/read['C_s'])**2
    read['1/Cs2_norm'] = read['1/Cs2'] / max(read['1/Cs2'])
    return read


def makeDataFrameSSD(filename, skiprows=70,skipfooter = 1):
    read = pd.read_csv(filename,
                       names=['V_det','C','Cond', 'V_bias','I'],
                       decimal='.',
                       skiprows=skiprows,
                       skipfooter = skipfooter,
                       engine='python',
                       delimiter='\t')
    read['V'] = abs(read['V_det'])
    #read['1/Cs2'] = (1/read['C'])**2
    #read['1/Cs2_norm'] = read['1/Cs2'] / max(read['1/Cs2'])
    read['1/Cs2']=(1/((read['Cond']**2 + (2000*2*np.pi)**2 * (read['C'])**2 )/((2000*2*np.pi)**2 * (read['C']))))**2
    read['1/Cs2_norm'] = read['1/Cs2'] / max(read['1/Cs2'])
    return read

def makeDataFrame_CVf(filename, frequency,skiprows=75,skipfooter=1):
    read = pd.read_csv(filename,
                       names=['v_nom', 'freq' ,'cp', 'cond', 'v_meas', 'i_tot'],
                       decimal='.',
                       skiprows=skiprows,
                       skipfooter=skipfooter,
                       engine='python',
                       delimiter='\t')
    read=read[read['freq'] == frequency]
    read['V']=abs(read['v_meas'])
    read['1/Cs2']=(1/((read['cond']**2 + (frequency*2*np.pi)**2 * (read['cp'])**2 )/((frequency*2*np.pi)**2 * (read['cp']))))**2
    read['1/Cs2_norm'] = read['1/Cs2'] / max(read['1/Cs2'])
    return read
    
def plotCV(frame,  label, color, marker):
    plt.plot(frame['V'], frame['C_s'],
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10, 
                 color = color)
    plt.xlabel(r'Voltage [V]', loc='right', fontsize=font_size)
    plt.ylabel(r'Capacitance [F]', loc='top', fontsize=font_size)
    
    
def plotCV2(frame,  label,  marker):
    plt.plot(frame['V'], frame['1/Cs2'],
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10)
    plt.xlabel(r'Voltage [V]', loc='right', fontsize=font_size)
    plt.ylabel(r'1/C^2[ 1/F^2]', loc='top', fontsize=font_size)

def plotCV2_norm(frame,  label='',  marker='.'):
    plt.plot(frame['V'], frame['1/Cs2_norm'],
                 label =label,
                 linestyle = '--',
                 marker = marker,
                 markersize = 10)
    plt.xlabel(r'Voltage [V]', loc='right', fontsize=font_size)
    plt.ylabel(r'norm 1/C^2[ 1/F^2]', loc='top', fontsize=font_size)
    
    
def testIrradiated():

    df_120um_neg20C = makeDataFrame ('data/cv_N4789_14_LR_120um_CV_neg16C_Diode.dat')
    df_200um_neg20C = makeDataFrame ('data/cv_N4792_13_LR_200um_CV_neg19C_Diode.dat')
    df_300um_neg20C = makeDataFrame ('data/cv_N4791_10_LR_300um_CV_neg20C_2_Diode.dat')
    #print (df_120um_23C)
    df_CVF455=makeDataFrame_CVf('dataSSD/N8738_1_UR1_2023-06-27_1.cvf', frequency=455)
    df_CVF1kHz=makeDataFrame_CVf('dataSSD/N8738_1_UR1_2023-06-27_1.cvf', frequency=1000)
    df_CVF2kHz=makeDataFrame_CVf('dataSSD/N8738_1_UR1_2023-06-27_1.cvf', frequency=2000)
    df_CVF10kHz=makeDataFrame_CVf('dataSSD/N8738_1_UR1_2023-06-27_1.cvf', frequency=10000)
    

    fig = plt.figure(figsize=plot_size)
    plotCV(df_120um_neg20C,'120um, -20°C', color='grey',marker = '.')
    plotCV(df_200um_neg20C,'200um, -20°C', color='lightblue',marker = '.')
    plotCV(df_300um_neg20C,'300um, -20°C', color='lightsalmon',marker = '.')

    plt.legend(frameon = False, fontsize = font_size_legend, ncol=2)

    #plt.ylim(0,150)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Cap_vs_Volt.pdf', format='pdf', dpi=1200)

    fig = plt.figure(figsize=plot_size)

    #plotCV2(df_120um_neg20C,'120um, -20°C',marker = '.')
    #plotCV2(df_200um_neg20C,'200um, -20°C',marker = '.')
    #plotCV2(df_300um_neg20C,'300um, -20°C',marker = '.')
    plotCV2(df_CVF455,label="455Hz",marker='*')
    plotCV2(df_CVF1kHz,label="1kHz",marker='x')
    plotCV2(df_CVF2kHz,label="2kHz",marker='o')
    plotCV2(df_CVF10kHz,label="10kHz",marker='v')
    plt.legend(frameon = False, fontsize = font_size_legend, ncol=2)
    #plt.yscale('log')
    #plt.ylim(5e19,2e21)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Cap2_vs_Volt.pdf', format='pdf', dpi=1200)


def testUnirradiated():

    df_test = makeDataFrame ('data/cv_N4789_14_LR_120um_CV_23C_Diode.dat')

    fig = plt.figure(figsize=plot_size)
    plotCV(df_test, '120um, 23°C', color='grey', marker='.')

    plt.legend(frameon=False, fontsize=font_size_legend, ncol=2)
    plt.tick_params(axis='both', which='major', labelsize=17)

    plt.savefig('plots/Cap_vs_Volt_unirr.pdf', format='pdf', dpi=1200)

    fig = plt.figure(figsize=plot_size)
    
    plotCV2(df_test,'120um, 23°C',marker = '.')
    plt.legend(frameon = False, fontsize = font_size_legend, ncol=2)
    plt.tick_params(axis='both', which='major', labelsize=17)
    plt.savefig('plots/Cap2_vs_Volt_unirr.pdf', format='pdf', dpi=1200)


def setFitRange(df_fit, outname):
    print('Enter C start')
    C_start = float(input())
    print('Enter C stop')
    C_stop = float(input())
    df_fit.loc[len(df_fit)] = [outname, C_start, C_stop]
    df_fit.to_csv(setupfile, index=False)


def fitOne(df_fit, blacklist, infile, second_attempt=False):

    outname = infile.split('/')[-1].replace('.dat', '')+'_'+infile.split('/')[-2]

    if outname in blacklist:
        print('\nsample {} in blacklist, nothing done\n'.format(outname))
        return

    if not second_attempt:
        print('processing\n', outname)
    else:
        print('\nre-processing {}, please enter new fit range\n'.format(outname))
    df = makeDataFrame(infile)

    first_fit = False
    if outname not in list(df_fit['sample']):
        first_fit = True
        fig = plt.figure(figsize=plot_size)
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

        setFitRange(df_fit, outname)
        plt.close()

    low_fit = df[df['1/Cs2_norm'].gt(df_fit[df_fit['sample']==outname]['C_start'].values[0])]
    low_fit = low_fit[low_fit['1/Cs2_norm'].lt(df_fit[df_fit['sample']==outname]['C_stop'].values[0])]
    high_fit = df[df['1/Cs2_norm'].ge(.999)]

    a_low, b_low = np.polyfit(low_fit['V'], low_fit['1/Cs2'], 1)
    a_high, b_high = np.polyfit(high_fit['V'], high_fit['1/Cs2'], 1)

    V_dep = (b_high-b_low)/(a_low-a_high)
    print('V_dep = {}\n'.format(V_dep))

    df['low_fit'] = a_low * df['V'] + b_low
    df['high_fit'] = a_high * df['V'] + b_high
    df_low = df[df['low_fit'].le(max(df['1/Cs2']))]

    fig = plt.figure(figsize=plot_size)

    plotCV2(df, outname.split('_Diode_')[0], marker='.')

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

    plt.legend(frameon = False, fontsize = font_size_legend)
    plt.savefig('plots/{}.pdf'.format(outname), format='pdf', dpi=1200)
    plt.close()

    return outname, V_dep


def plot_fit_diagram(sample_data: pd.DataFrame, fit_para_vert_a: float, fit_para_vert_b: float,
                     fit_para_hori_a: float, fit_para_hori_b: float, V_dep: float):
    plt.plot(sample_data['V'], sample_data['1/Cs2_norm'],
             linestyle='none', marker='.', markersize=10)
    plt.plot([0, (1 - fit_para_vert_b) / fit_para_vert_a],
             [fit_para_vert_b, 1])
    plt.plot([0, sample_data['V'].iloc[-1]],
             [fit_para_hori_b, fit_para_hori_a * sample_data['V'].iloc[-1] + fit_para_hori_b])
    plt.axvline(V_dep)
    plt.show(block=False)


def get_user_input_y_n(question: str) -> str:
    while True:
        print('\n' + question)
        decision = input().lower()
        if decision in ['y', 'n']:
            break
        print('Invalid input! Only "y" or "n" are accepted.')
    return decision


def get_user_input_numeric(question: str) -> float:
    print('\n' + question)
    while True:
        try:
            user_value = float(input())
        except ValueError:
            print('\nOnly numeric inputs are allowed!')
            continue
        break
    return user_value


def fitOneAutoRange(filename: str, blacklist: list,
                    manual_range: bool = False) -> Optional[tuple]:
    """
    This function reads in capacitance data over voltage from a CV-experiment and applies two linear fits to
    determine its depletion voltage. At first an automatic is attempted. If the automatic fit does not
    work, the user is asked to provide a manual value for the fitting range.

    :param filename: string; The name of the file which contains the voltage data.
    :param blacklist: list; A list of strings specifying files which shall be ignored.
    :param manual_range: boolean; If False, an automatic fit will be attempted. If True, the user
        is asked for a manual value.
    :return: tuple; If the fit was successful a tuple of the dataset name and the depletion voltage value
        is returned. If the fit failed, None is returned.
    """
    # ToDo: Find a version of fit residuals which are more independent of the number of fitted data points.
    # ToDo: Plot diagram with original y-axis.

    outname = filename.split('/')[-1].replace('.dat', '') + '_' + filename.split('/')[-2]

    if outname in blacklist:
        print('\nSample {} is in the blacklist. No analysis was performed on it.'.format(outname))
        return

    sample_data = makeDataFrame(filename)

    if not manual_range:
        print('\nProcessing sample (automatic range):\n', outname)

        fit_vert_len = 0
        for i in range(2, int(len(sample_data)/2)):
            _, res, _, _, _ = np.polyfit(x=sample_data['V'][:i+1], y=sample_data['1/Cs2_norm'][:i+1],
                                         deg=1, full=True)
            if res > 1e-3:
                fit_para_vert_a, fit_para_vert_b = np.polyfit(x=sample_data['V'][:i+1], y=sample_data['1/Cs2_norm'][:i+1],
                                                              deg=1, full=False)
                fit_vert_len = i
                break

        fit_hori_len = int(len(sample_data['V'])/4)
        fit_para_hori_a, fit_para_hori_b = np.polyfit(x=sample_data['V'][-fit_hori_len:],
                                                      y=sample_data['1/Cs2_norm'][-fit_hori_len:],
                                                      deg=1, full=False)

        if fit_vert_len == 0:
            print('The automatic fitting range could not be determined.')
        else:
            V_dep = (fit_para_hori_b-fit_para_vert_b) / (fit_para_vert_a-fit_para_hori_a)
            print('The determined depletion voltage is {:.2f} V.'.format(V_dep))

            plt.figure()
            plot_fit_diagram(sample_data=sample_data, fit_para_vert_a=fit_para_vert_a, fit_para_vert_b=fit_para_vert_b,
                             fit_para_hori_a=fit_para_hori_a, fit_para_hori_b=fit_para_hori_b, V_dep=V_dep)

            decision = get_user_input_y_n('Is the measurement and the automatic fit OK? [y/n]')
            plt.close()
            if decision == 'y':
                return outname, 0., sample_data['1/Cs2_norm'][fit_vert_len], V_dep

    print('\nProcessing sample (manual range):\n', outname)

    plt.figure()
    plt.plot(sample_data['V'], sample_data['1/Cs2_norm'],
             linestyle='none', marker='.', markersize=10)
    plt.show(block=False)

    decision = get_user_input_y_n('Do you want to keep this measurement? [y/n]')
    if decision == 'n':
        blacklist.append(outname)
        with open(blacklistfile, 'w') as obl:
            obl.write('\n'.join(blacklist))
        plt.close()
        return

    for i in range(100):
        for j in range(100):
            fitting_range = [get_user_input_numeric(question) for question in ['At which y-value does the vertical ascent start?',
                                                                               'At which y-value does the vertical ascent end?']]
            if fitting_range[0] < fitting_range[1]:
                break
            else:
                print('\n!! The end value must be greater than the start value !!')
        plt.close()

        fit_vert_start = np.argmax(sample_data['1/Cs2_norm'] > fitting_range[0])
        fit_vert_end = np.argmax(sample_data['1/Cs2_norm'] > fitting_range[1])
        fit_para_vert_a, fit_para_vert_b = np.polyfit(x=sample_data['V'][fit_vert_start:fit_vert_end],
                                                      y=sample_data['1/Cs2_norm'][fit_vert_start:fit_vert_end],
                                                      deg=1, full=False)

        fit_hori_len = int(len(sample_data['V'])/4)
        fit_para_hori_a, fit_para_hori_b = np.polyfit(x=sample_data['V'][-fit_hori_len:],
                                                      y=sample_data['1/Cs2_norm'][-fit_hori_len:],
                                                      deg=1, full=False)

        V_dep = (fit_para_hori_b-fit_para_vert_b) / (fit_para_vert_a-fit_para_hori_a)
        print('\nThe determined depletion voltage is {:.2f} V.'.format(V_dep))

        plt.figure()
        plot_fit_diagram(sample_data=sample_data, fit_para_vert_a=fit_para_vert_a, fit_para_vert_b=fit_para_vert_b,
                         fit_para_hori_a=fit_para_hori_a, fit_para_hori_b=fit_para_hori_b, V_dep=V_dep)

        decision = get_user_input_y_n('Is the fit OK? [y/n]')
        if decision == 'y':
            break
    plt.close()

    return outname, fitting_range[0], fitting_range[1], V_dep


def fitAll(rootdir):

    filenames = []
    for root, subdirs, files in os.walk(rootdir):
        fs = [f for f in files if f.startswith('cv_') and f.endswith('.dat') and 'neg20' in f]
        for f in fs:
            filenames.append(os.path.join(root, f))

    # if not os.path.isfile(setupfile):
    #     fit_ranges = pd.DataFrame(columns=['sample', 'C_start', 'C_stop'])
    # else:
    #     fit_ranges = pd.read_csv(setupfile)

    if os.path.isfile(blacklistfile):
        with open(blacklistfile, 'r') as ibl:
            blacklist = ibl.read().splitlines()
    else:
        blacklist = []

    df_dep = pd.DataFrame(columns=['sample', 'vertical_fitting_start', 'vertical_fitting_stop', 'V_dep'])

    for filename in filenames:
        # keep this, otherwise a problem in recursive function
        # if os.path.isfile(setupfile):
        #     fit_ranges = pd.read_csv(setupfile)

        # result = fitOne(fit_ranges, blacklist, infile)
        result = fitOneAutoRange(filename=filename, blacklist=blacklist, manual_range=False)
        if result is not None:
            df_dep.loc[len(df_dep)] = result

    df_dep.to_csv('results_Particulars.csv', index=False)


def fitOneSSD(df_fit,blacklist,infile,frequency,second_attempt=False):
    if infile.endswith('.cvf'):
        outname = infile.split('/')[-1].replace('.cvf', '')+'_'+infile.split('/')[-2]
    elif infile.endswith('.cv'):
        outname = infile.split('/')[-1].replace('.cv', '')+'_'+infile.split('/')[-2]
    else:
        outname = None

    if outname in blacklist:
        print('\nsample {} in blacklist, nothing done\n'.format(outname))
        return

    if not second_attempt: print('processing\n',outname)
    else: print('\nre-processing {}, please enter new fit range\n'.format(outname))
    if infile.endswith('.cv'):
        df = makeDataFrameSSD(infile, frequency=frequency)
    if infile.endswith('.cvf'):
        df = makeDataFrame_CVf(infile, frequency=frequency)

    first_fit = False
    if outname not in list(df_fit['sample']):
        first_fit = True
        fig = plt.figure(figsize=plot_size)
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
    high_fit = df[df['1/Cs2_norm'].ge(.99)]

    a_low, b_low = np.polyfit(low_fit['V'],low_fit['1/Cs2'],1)
    a_high, b_high = np.polyfit(high_fit['V'],high_fit['1/Cs2'],1)

    V_dep = (b_high-b_low)/(a_low-a_high)
    print('V_dep = {}\n'.format(V_dep))

    df['low_fit'] = a_low * df['V'] + b_low
    df['high_fit'] = a_high * df['V'] + b_high
    df_low = df[df['low_fit'].le(max(df['1/Cs2']))]

    fig = plt.figure(figsize=plot_size)

    plotCV2(df,outname.split('_Diode_')[0], marker = '.')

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
            df_fit.to_csv(setupfile, index=False)
            return fitOneSSD(df_fit, blacklist, infile, second_attempt=True)  # recursive
        else:
            break

    plt.legend(frameon = False, fontsize = font_size_legend)
    plt.savefig('plots/{}.pdf'.format(outname), format='pdf', dpi=1200)
    plt.close()

    return outname, V_dep


def fitAllSSD(rootdir, frequency):

    infiles = []
    for root, subdirs, files in os.walk(rootdir):
        fs = [f for f in files if f.endswith('.cv') and '2023' in f]
        fsCVF = [f for f in files if f.endswith('.cvf') and '2023' in f]
        for f in fs:
            infiles.append(os.path.join(root, f))
        for f in fsCVF:
            infiles.append(os.path.join(root, f))

    if not os.path.isfile(setupfile):
        df_fit = pd.DataFrame(columns=['sample', 'C_start', 'C_stop'])
    else: df_fit = pd.read_csv(setupfile)

    if os.path.isfile(blacklistfile):
        ibl = open(blacklistfile,'r')
        blacklist = ibl.read().splitlines()
    else: blacklist = []

    df_dep = pd.DataFrame(columns=['sample', 'V_dep'])
    print(infiles)
    for infile in infiles:

        #keep this, otherwise a problem in recursive function
        if os.path.isfile(setupfile):
            df_fit = pd.read_csv(setupfile)
 #       if infile.endswith('.cvf'):
  #       result = fitOneCVF(df_fit,blacklist,infile,frequency)
#     if infile.endswith('.cv'):
            result = fitOneSSD(df_fit, blacklist, infile, frequency)
        if result is not None:
            df_dep.loc[len(df_dep)] = result

    df_dep.to_csv('resultsSSD.csv', index=False)


def main():

    # testIrradiated()
    # testUnirradiated()
    fitAll(inpath)
    fitAllSSD(inpath,2000) ## CAREFUL: WORKS CURRENTLY ONLY CORRECTLY FOR 2kHz, OTHERWISE THE REGULAR CV SCAN(WHICH WERE DONE AT 2KHz) GET A WRONG CORRECTION


if __name__ == '__main__':
    main()
