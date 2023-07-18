import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Qt5Agg')
from time import time


# ToDo: Set maximum time which is displayed

class LivePlot:
    def __init__(self, labels: list):
        self.labels = labels
        self.start_time = None
        self.time_axis = []
        self.data = [[] for _ in range(len(labels))]
        self.lines = None

        # To run GUI event loop
        plt.ion()

        # Here we are creating subplots
        figure = plt.figure(figsize=(8, 6))
        self.axes = [figure.add_subplot(111) for _ in range(len(labels))]

        # Setting title
        plt.title('Temperature Monitoring')

        # Setting x-axis label and y-axis label
        plt.xlabel('Time (s)')
        plt.ylabel('Temperature (°C)')

    def update(self, new_temperatures: list):
        if len(new_temperatures) != len(self.labels):
            raise ValueError('There must be as many temperature values as labels!')

        # Appending data
        for i, new_temp in enumerate(new_temperatures):
            self.data[i].append(new_temp)

        if self.start_time is None:
            self.start_time = time()
        self.time_axis.append(time() - self.start_time)

        # Plot lines or update plot if it already exists
        if self.lines is None:
            self.lines = []
            for i in range(len(new_temperatures)):
                self.lines.append(self.axes[i].plot(self.time_axis, self.data[i], label=self.labels[i])[0])
                self.axes[i].set_xlim([0, 1])
                self.axes[i].set_ylim([-35, 35])
                self.axes[i].legend()
            plt.show(block=False)
        else:
            # if not -50. < y_vec[-1] < 100.:
            #     line.set_label('{n}: OFF'.format(n=whichSignal.replace('pt_', 'PT ')))
            # else:
            #     line.set_label('{n}: {a:.2f}'.format(n=whichSignal.replace('pt_', 'PT '), a=y_vec[-1]))
            # ax.legend(loc='upper left')

            for i in range(len(self.lines)):
                self.lines[i].set_data(self.time_axis, self.data[i])
                self.axes[i].set_xlim(min(self.time_axis), max(self.time_axis))


if __name__ == '__main__':
    live_plot = LivePlot(labels=['Chiller Temperature', 'Pt1000 Temperature', 'Peltier Temperature'])
    print('Plot was initialized.')
    while True:
        live_plot.update(new_temperatures=[4, 6, 2])
        print('Plot updated.')
        plt.pause(1)
