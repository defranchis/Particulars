import matplotlib.pyplot as plt
import numpy as np
import datetime as dt
# from matplotlib.animation import FuncAnimation
import matplotlib.lines
import sys
import datetime
import pyvisa
from ke2001 import *
from sympy import Symbol
from sympy.solvers import solve
from softcheck.logic import Com
from softcheck.pp_commands import PpCom
import argparse
import json
import time

# matplotlib.use("Qt4agg")
plt.style.use('ggplot')
# matplotlib.rc('font',family='Arial')
pause_time = 2.000

sys.path.append("C:\\Users\\pcdttp04\\AXIOM")
sys.path.append("C:\\Users\\pcdttp04\\AXIOM\\devices")
sys.path.append("C:\\Users\\pcdttp04\\AXIOM\\utils")

from devices.tsic306to92 import TSIC306TO92
from devices.tsx3510P import tsx3510P

from utils import logging
from utils.pid import PID
from utils.io_tools import Protocol


def turn_off_devices(excludes=[]):
    # turn off all GPIB devices, except the ones given in excludes

    rm = pyvisa.ResourceManager()
    # list all devices:
    devices = rm.list_resources()
    # filter GPIB devices
    devices = list(filter(lambda x: x.startswith("GPIB0") and x.endswith("INSTR"), devices))
    for device in devices:
        # turn off device
        log.debug(f"Found device {device}")
        if device in [f"GPIB0::{a}::INSTR" for a in excludes]:
            continue

        ctrl = rm.open_resource(device)
        log.info(ctrl.query("*IDN?"))
        log.info(f"Turn off device output")
        ctrl.write("OUTP OFF")

def init_pid(targetT=-20, O=0, P=-3, I=-0.05, D=-3, output_dir="Test"):

    # settings
    target_voltage = 12 # use constant voltage and regulate via current
    max_voltage = 12
    max_current = 5

    info = Protocol(output_dir,
        metadata={
        "O": O,
        "P": P,
        "I": I,
        "D": D,
        "start_integration": False,
        "target_temperature":targetT,
        "target_voltage":target_voltage,
        "max_current":max_current,
        "max_voltage":max_voltage,
        "voltage_output_on": False
    },
    override=True)

    # load devices
    temp = TSIC306TO92("COM7")

    tsx = tsx3510P(6)
    tsx.set_voltage(target_voltage)
    tsx.set_current(0)

    temp.create_figure()

    pid = PID(P, I, D)
    pid.SetPoint = targetT
    pid.setSampleTime(1)

    return info, pid, tsx, temp

def run_pid(info, pid, tsx, temp):


    log.info(f"Start PID")
    try:
        i=0
        output_on = False
        while 1:
            log.debug(f"Now at: {i}")
            i += 1
            info.update_pid_config(pid)
            #read temperature data
            temperature = temp.read_temperature()
            metadata = info.get_metadata()

            max_current = metadata["max_current"]
            offset_current = metadata["O"]
            targetT = metadata["target_temperature"]

            pTerm, iTerm, dTerm = pid.update(temperature)
            temp.update_figure(temperature, targetT, pid_terms=(pTerm, iTerm, dTerm))

            # only turn on Peltier if temperature below 0 (for protection)
            if metadata["voltage_output_on"] and temperature < 0.0:
                if not output_on:
                    output_on = True
                    tsx.set_output_on()
            elif output_on:
                output_on = False
                tsx.set_output_off()
                turn_off_devices(excludes=[6])

            target_current = pid.output + offset_current
            target_current_cap = max(min( target_current, max_current), 0.01)

            log.info(f"Target: {targetT} C | Temperature: {temperature} C | Target current: {target_current} | Actual current: {target_current_cap}")

            # save information every 10 seconds
            if i%20 == 0:
                info.write({
                    "time": dt.datetime.now().strftime('%H:%M:%S'),
                    "temperature": temperature,
                    "target_current": target_current_cap,
                    "voltage": tsx.read_voltage(),
                    "current": tsx.read_current(),
                })

            # Set PWM expansion channel 0 to the target setting
            tsx.set_current(target_current_cap)
            time.sleep(1.0)

    except:
        log.warning("Except")

        turn_off_devices(excludes=[6])

        tsx.set_output_off()


def mypause(interval):
    backend = plt.rcParams['backend']
    if backend in matplotlib.rcsetup.interactive_bk:
        figManager = matplotlib._pylab_helpers.Gcf.get_active()
        if figManager is not None:
            canvas = figManager.canvas
            if canvas.figure.stale:
                canvas.draw()
            canvas.start_event_loop(interval)
            return


def init_liveplot():
    plt.ion()
    fig = plt.figure(figsize=(15, 5))
    ax0 = fig.add_subplot(131)
    ax1 = fig.add_subplot(132)
    ax2 = fig.add_subplot(133)

    return fig, ax0, ax1, ax2


def live_plotter(x_vec, y_vec, ax, line, identifier='', color='k', pause_time=0.001, title='', whichSignal=''):
    if line == []:
        if whichSignal == 'internal':
            line, = ax.plot(x_vec, y_vec, color='green', alpha=0.8, label='internal: %.02f C' % internal_temp)
            ax.legend(loc='upper left')
            # ax.text(5,3,'Internal Temp: %.02f' %internal_temp,fontsize=12)
        elif whichSignal == 'external':
            line, = ax.plot(x_vec, y_vec, color='orange', alpha=0.8, label='external: %.02f C' % external_temp)
            ax.legend(loc='upper left')
            # ax.text(5, 4,'External Temp Temp: %.02f' %external_temp,fontsize = 12)
        elif whichSignal == 'setpoint':
            line, = ax.plot(x_vec, y_vec, color='yellow', alpha=0.8, label='setpoint: %.02f C' % setpoint_temp)
            ax.legend(loc='upper left')
            # ax.text(5,5,'Setpoint: %.02f' %setpoint_temp,fontsize = 12)
        else:
            line, = ax.plot(x_vec, y_vec, color='blue', alpha=0.8, label='pt1000: %.02f C' % pt1000_temp)
            ax.legend(loc='upper left')
            # ax.text(5,7,'PT1000 Temp: %.02f' %pt1000_temp,fontsize=12)
        # update plot label/title
        ax.set_ylabel('Temperature (Celsius)')
        ax.set_xlabel('time (seconds)')
        ax.set_title(title)
        plt.show(block=False)

    else:
        if not -50. < y_vec[-1] < 100.:
            line.set_label('{n}: OFF'.format(n=whichSignal.replace('pt_', 'PT ')))
        else:
            line.set_label('{n}: {a:.2f}'.format(n=whichSignal.replace('pt_', 'PT '), a=y_vec[-1]))
        ax.legend(loc='upper left')

    line.set_xdata(x_vec)
    line.set_ydata(y_vec)
    ax.set_xlim([x_vec.min(), x_vec.max()])
    ax.set_ylim([-35, 35])

    ##    if whichSignal == 'internal':
    ##        ax.legend('internal: %.02f C'%internal_temp,loc='upper left')
    ##    elif whichSignal == 'external':
    ##        ax.legend('external: %.02f C'%external_temp,loc='upper left')
    ##    elif whichSignal == 'setpoint':
    ##        ax.legend('setpoint: %.02f C'%setpoint_temp,loc='upper left')
    ##    else:
    ##        ax.legend('pt1000: %.02f C'%pt1000_temp,loc='upper left')

    # adjust limits if new data goes beyond bounds
    '''
    if np.min(y_vec)<=line.axes.get_ylim()[0] or np.max(y_vec)>=line.axes.get_ylim()[1]:
        ax.set_ylim([np.min(y_vec)-np.std(y_vec),np.max(y_vec)+np.std(y_vec)])
    '''
    '''
    if np.min(x_vec)<=line.axes.get_xlim()[0] or np.max(x_vec)>=line.axes.get_xlim()[1]:
        ax.set_xlim([np.min(x_vec)-np.std(x_vec),np.max(x_vec)+np.std(x_vec)])
    '''
    # this pauses the data so the figure/axis can catch up - the amount of pause can be altered above

    # plt.pause(pause_time)
    return line


# orange external green internal


def R2T_PTX_ITS90(R, R0):
    # PTX (X=R0) calibration with ITS-90 standard
    t = Symbol('t')
    A = 3.9083E-3
    B = -5.7750E-7
    C = 0.
    if R > R0: C = -4.183E-12
    T = solve(R - R0 * (1 + A * t + B * t * t + C * (t - 100) * t * t * t), t)
    return T[0]


def set_point_chiller(setpoint_temperature: float, com: Com):
    com.send('SP@{temp}\r\ni'.format(temp=int(setpoint_temperature * 100)))
    com.send('TM@+0001\r\n')
    com.send('SP?\r\n')
    com.recv()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument("-v", "--verbose", type=int, choices=[0, 1, 2, 3, 4], default=3, help="Verbosity level for terminal printouts")

    args = parser.parse_args()

    log = logging.setup_logger(__file__, args.verbose)

    com = Com("serial", 2.1, 3)
    com.open("COM6", 9600)  # open COMX with 9600 (address not defined)
    pp = PpCom(com)

    x = np.array([])
    maximumStepsBefore = 600
    y = np.array([])
    y2 = np.array([])
    y3 = np.array([])
    y4 = np.array([])
    line = []
    line2 = []
    line3 = []
    line4 = []
    fig = plt.figure(figsize=(10, 5))
    ax = fig.add_subplot(111)
    ax2 = fig.add_subplot(111)
    ax3 = fig.add_subplot(111)
    ax4 = fig.add_subplot(111)
    pt1000_connected = True
    try:
        multimeter = ke2001(16)
        multimeter.reset()
        multimeter.set_sense('resistance')
        multimeter.set_terminal('rear')
        multimeter.set_nplc(10)
    except:
        multimeter = 0
        pt1000_connected = False

    # if not pt1000_connected:
    #    inp = input('PT 1000 not found ... check your setup or type "yes" to move on without it.')

    i = 0
    plt.ion()
    toggle_var = True

    initialTimeSec = time.time()
    today = datetime.datetime.now().strftime('%Y-%m-%d-%H-%M-%S')
    logfile = open('temperatureLogs/temperatureLog-{today}.dat'.format(today=today), 'w')  # , buffering=1)
    logfile.write('\t\t\tpt1000 - external - setpoint - internal\n')
    logfile.flush()
    while True:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open('tempteratureControl/metadata_chiller_test.json', 'r') as meta_file:
            setpoint = json.load(meta_file)['setpoint']
        set_point_chiller(setpoint_temperature=setpoint, com=com)

        try:
            if multimeter:
                R = float(multimeter.read_resistance().split(',')[0].replace('OHM', '').replace('N', ''))
                pt1000_temp = R2T_PTX_ITS90(R, 1000)
            else:
                print('PT 1000 not connected!')
                pt1000_temp = -999.
            internal_temp = pp.request_echo("TI")
            external_temp = pp.request_echo("TE")
            setpoint_temp = pp.request_echo('SP')
            internal_temp /= 100
            external_temp /= 100
            setpoint_temp /= 100

            if not i % 20:
                logfile.write('{n}:\t{pt:.2f}\t{ex:.2f}\t{sp:.2f}\t{it:.2f}\n'.format(n=now, pt=pt1000_temp, ex=external_temp, sp=setpoint_temp, it=internal_temp))
                logfile.flush()

            if (i % maximumStepsBefore) == 0:
                if toggle_var:
                    toggle_var = False
                    # pp.send("SP",2000)
                else:
                    toggle_var = True
                    # pp.send('SP',1600)

            if i < (maximumStepsBefore + 2):
                x = np.concatenate((x, np.array([time.time() - initialTimeSec])))
                y = np.concatenate((y, np.array([internal_temp])))
                y2 = np.concatenate((y2, np.array([external_temp])))
                y3 = np.concatenate((y3, np.array([setpoint_temp])))
                y4 = np.concatenate((y4, np.array([pt1000_temp])))
            else:
                x = np.concatenate((x, np.array([time.time() - initialTimeSec])))
                x = x[1:]
                y = np.concatenate((y, np.array([internal_temp])))
                y = y[1:]
                y2 = np.concatenate((y2, np.array([external_temp])))
                y2 = y2[1:]
                y3 = np.concatenate((y3, np.array([setpoint_temp])))
                y3 = y3[1:]
                y4 = np.concatenate((y4, np.array([pt1000_temp])))
                y4 = y4[1:]
            line = live_plotter(x, y, ax, line, pause_time=pause_time, title='Thermal Monitors', whichSignal='internal')
            line2 = live_plotter(x, y2, ax2, line2, pause_time=pause_time, title='Thermal Monitors', whichSignal='external')
            line3 = live_plotter(x, y3, ax3, line3, pause_time=pause_time, title='Thermal Monitors', whichSignal='setpoint')
            line4 = live_plotter(x, y4, ax4, line4, pause_time=pause_time, title='Thermal Monitors', whichSignal='pt_1000')
            mypause(1)
            i += 2
        except:
            logfile.write('\n END: Keyboard Interrupt (or some other exception)\n\n')
            break
    logfile.close()
