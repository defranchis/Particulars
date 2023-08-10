from PySide6.QtWidgets import QWidget
from GUI_temp_hum_plot import TempHumPlot

class TemperatureMonitoring(QWidget):
    def __init__(self):
        super().__init__()

        self.temp_hum_plot = TempHumPlot(labels_temp=['Target (PCB) Temperature', 'Chiller Setpoint',
                                                      'Chiller Temperature (internal)', 'Housing Temperature',
                                                      'Sensor Box Temperature', 'PCB Temperature', 'Pt1000 Temperature'],
                                         labels_hum=['Housing Humidity', 'Sensor Box Humidity'],
                                         line_colors_temp=['green', 'black', 'cyan', 'red', 'blue', 'orange', 'purple'],
                                         line_colors_hum=['red', 'blue'])




class MainWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)

        # Create the maptlotlib FigureCanvas object,
        # which defines a single set of axes as self.axes.
        sc = MplCanvas(self, width=5, height=4, dpi=100)
        sc.axes.plot([0,1,2,3,4], [10,1,20,3,40])
        self.setCentralWidget(sc)

        self.show()
