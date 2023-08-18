import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg


class IV_CV_Plot(FigureCanvasQTAgg):
    def __init__(self, measurement_type: str = 'IV', y_axis_range: tuple = (-35, 35)):
        """
        This constructor initializes the live plot for the IV and CV measurements.

        :param y_axis_range: tuple; The minimum and maximum data value on the y-axis.
        """

        if measurement_type not in ['IV', 'CV']:
            raise ValueError('The measurement type for the live plot must be "IV" or "CV"!')

        self.y_axis_range = y_axis_range
        self.x_data = []
        self.y_data = []
        self.line = None

        # Here we are creating subplots
        self.figure, self.ax = plt.subplots(figsize=(8, 6))

        # Setting title and labels
        self.ax.set_title(measurement_type + ' Diagram')
        self.ax.set_xlabel('Voltage (V)')
        if measurement_type == 'IV':
            self.ax.set_ylabel('Current (A)')
        elif measurement_type == 'CV':
            self.ax.set_ylabel(r'$1/C^2$')

        # Setting alternative text
        self.ax.legend(loc='center', title='No data available at the moment', handles=[])

        self.figure.tight_layout()

        super().__init__(self.figure)

    def update_graph(self, new_voltage: float, new_data: float,
                     voltage_range: tuple = (0, -1000)):
        """
        This method updates the live plot by appending the given data values.

        :param new_voltage: float; The voltage value of a new data point.
        :param new_data: float; The data value of a new data point.
        :param voltage_range: tuple; The minimum and maximum voltage value on the x-axis.
        """

        # Appending data
        self.x_data.append(new_voltage)
        self.y_data.append(new_data)

        # Plot line or update plot if it already exists
        if self.line is None:
            if self.ax.get_legend():
                self.ax.get_legend().remove()
            self.line = self.ax.plot(self.x_data, self.y_data, color='blue', linestyle='none', marker='o')[0]
            self.ax.set_xlim((voltage_range[0]+10, voltage_range[1]-10))
            self.ax.grid(visible=True, axis='both', linestyle='--', alpha=0.7)
            self.figure.tight_layout()

        else:
            self.line.set_data(self.x_data, self.y_data)
            diff = max(self.y_data) - min(self.y_data)
            self.ax.set_ylim((min(self.y_data)-diff, max(self.y_data)+diff))
        self.figure.canvas.draw()

    def clear_graph(self):
        if self.line is not None:
            self.ax.cla()
            self.line = None
            self.x_data = []
            self.y_data = []
