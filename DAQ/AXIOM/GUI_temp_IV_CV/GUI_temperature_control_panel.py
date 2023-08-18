from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, \
    QGroupBox, QPushButton, QSpinBox
from PySide6.QtCore import Qt

class TemperatureControlPanel(QWidget):
    def __init__(self, start_chiller):
        super().__init__()

        self.setFixedWidth(400)

        chiller_control = QGroupBox(title='Chiller Control')
        chiller_control.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        target_temp_box = QSpinBox()
        target_temp_box.setFixedSize(100, 25)
        toggle_chiller = QPushButton('Start Chiller')
        toggle_chiller.setFixedSize(80, 25)
        toggle_chiller.clicked.connect(start_chiller)
        chiller_layout = QHBoxLayout()
        chiller_layout.addWidget(target_temp_box)
        chiller_layout.addWidget(toggle_chiller)
        chiller_control.setLayout(chiller_layout)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, -1, 10, -1)
        layout.setSpacing(50)
        layout.addWidget(chiller_control)
        layout.addWidget(QLabel('Test 2'))
        layout.addWidget(QLabel('Test 3'))
        self.setLayout(layout)

# """
#         self.avail_measurements = avail_measurements
#         self.demo_curves = measure_data
#         self.demo_results = measurement_results
#         self.numb_of_measurements = 0
#
#         self.plot_index = 0
#         self.curve_to_plot = np.array([])
#
#         # -- Left Column --
#
#         self.live_plot = QChartView()
#         self.live_plot.setRenderHint(QPainter.RenderHint.Antialiasing)
#         self.live_plot.chart().layout().setContentsMargins(0, 0, 0, 0)
#         self.energy_curve = QLineSeries()
#         pen = self.energy_curve.pen()
#         pen.setColor(QColor(51, 103, 202))
#         pen.setWidth(2)
#         self.energy_curve.setPen(pen)
#         self.live_plot.chart().addSeries(self.energy_curve)
#         self.envelope_upper = QLineSeries()
#         pen.setColor(QColor(247, 197, 32))
#         self.envelope_upper.setPen(pen)
#         self.envelope_lower = QLineSeries()
#         self.envelope_lower.setPen(pen)
#         self.live_plot.chart().addSeries(self.envelope_upper)
#         self.live_plot.chart().addSeries(self.envelope_lower)
#         self.live_plot.chart().legend().setVisible(False)
#         self.axisX = QValueAxis()
#         self.axisY = QValueAxis()
#         self.live_plot.chart().addAxis(self.axisX, Qt.AlignmentFlag.AlignBottom)
#         self.live_plot.chart().addAxis(self.axisY, Qt.AlignmentFlag.AlignLeft)
#         self.energy_curve.attachAxis(self.axisX)
#         self.energy_curve.attachAxis(self.axisY)
#         self.envelope_upper.attachAxis(self.axisX)
#         self.envelope_upper.attachAxis(self.axisY)
#         self.envelope_lower.attachAxis(self.axisX)
#         self.envelope_lower.attachAxis(self.axisY)
#         self.axisX.setTitleText('Time (s)')
#         self.axisY.setTitleText('Acoustic Energy (a.u.)')
#         self.axisX.setRange(0, 1.6)
#         self.axisY.setRange(0, 8)
#         line_pen = self.axisX.linePen()
#         line_pen.setColor(QColor(0, 0, 0))
#         line_pen.setWidth(1)
#         self.axisX.setLinePen(line_pen)
#         self.axisY.setLinePen(line_pen)
#         self.axisX.setLabelFormat('%.1f')
#         self.axisY.setLabelFormat('%.0f')
#         self.axisX.setTickCount(9)
#         self.axisY.setTickCount(9)
#
#         self.boundary_left_line = QLineSeries()
#         self.boundary_left_line.setVisible(False)
#         self.live_plot.chart().addSeries(self.boundary_left_line)
#         self.boundary_left_line.append([QPointF(x_point, self.axisY.max()) for x_point in [self.axisX.min(), 0.1]])
#         self.boundary_left = QAreaSeries(self.boundary_left_line)
#         self.live_plot.chart().addSeries(self.boundary_left)
#         self.boundary_left.attachAxis(self.axisX)
#         self.boundary_left.attachAxis(self.axisY)
#         boundary_lightness = 200
#         self.boundary_left.setColor(QColor(boundary_lightness, boundary_lightness, boundary_lightness, 200))
#         self.boundary_left.setPen(Qt.PenStyle.NoPen)
#
#         self.boundary_right_line = QLineSeries()
#         self.boundary_right_line.setVisible(False)
#         self.live_plot.chart().addSeries(self.boundary_right_line)
#         self.boundary_right_line.append([QPointF(x_point, self.axisY.max()) for x_point in [1.45, self.axisX.max()]])
#         self.boundary_right = QAreaSeries(self.boundary_right_line)
#         self.live_plot.chart().addSeries(self.boundary_right)
#         self.boundary_right.attachAxis(self.axisX)
#         self.boundary_right.attachAxis(self.axisY)
#         self.boundary_right.setColor(QColor(boundary_lightness, boundary_lightness, boundary_lightness, 200))
#         self.boundary_right.setPen(Qt.PenStyle.NoPen)
#
#         self.live_plot.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
#         chart_palette = self.live_plot.palette()
#         chart_palette.setColor(QPalette.Window, QColor(255, 255, 255))
#         self.live_plot.setPalette(chart_palette)
#         self.live_plot.setContentsMargins(0, 0, 0, 0)
#
#         info_font = QFont()
#         info_font.setPointSize(12)
#         header_font = QFont()
#         header_font.setBold(True)
#
#         self.info_table = QTableWidget(1, 4)
#         self.info_table.verticalHeader().setVisible(False)
#         for i, content in enumerate(['Date', 'Workpiece Number', 'Dataset', 'Process']):
#             header_item = QTableWidgetItem(content)
#             header_item.setFont(header_font)
#             self.info_table.setHorizontalHeaderItem(i, header_item)
#         self.info_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
#         self.info_table.horizontalHeader().setMinimumHeight(30)
#         self.info_table.verticalHeader().setStretchLastSection(True)
#         self.info_table.setSelectionMode(QTableWidget.SelectionMode.NoSelection)
#         self.info_table.setFocusPolicy(Qt.FocusPolicy.NoFocus)
#         self.info_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
#         self.info_table.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
#         self.info_table.setFixedHeight(80)
#         for i, content in enumerate(['30.05.2023', '4959', 'Welding', '38']):
#             item = QTableWidgetItem(content)
#             item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#             item.setFont(info_font)
#             self.info_table.setItem(0, i, item)
#
#         layout_left = QVBoxLayout()
#         layout_left.setContentsMargins(30, -1, 80, -1)
#         layout_left.setSpacing(40)
#         layout_left.addWidget(self.live_plot)
#         layout_left.addWidget(self.info_table)
#         widget_left = QWidget()
#         widget_left.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
#         widget_left.setLayout(layout_left)
#
#         # -- Right Column --
#
#         result_font = QFont()
#         result_font.setPointSize(20)
#         result_font.setBold(True)
#         width_result_widgets = 300
#
#         self.result1 = QTableWidget(1, 1)
#         header_item = QTableWidgetItem('Inside Bounds')
#         header_item.setFont(header_font)
#         self.result1.setHorizontalHeaderItem(0, header_item)
#         self.result1.horizontalHeader().setMinimumHeight(30)
#         self.result1.setFocusPolicy(Qt.FocusPolicy.NoFocus)
#         self.result1.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
#         self.result1.setFixedHeight(90)
#         item = QTableWidgetItem('-')
#         item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#         item.setFont(result_font)
#         self.result1.setItem(0, 0, item)
#
#         self.result2 = QTableWidget(1, 1)
#         header_item = QTableWidgetItem('Short Term Score')
#         header_item.setFont(header_font)
#         self.result2.setHorizontalHeaderItem(0, header_item)
#         self.result2.horizontalHeader().setMinimumHeight(30)
#         self.result2.setFocusPolicy(Qt.FocusPolicy.NoFocus)
#         self.result2.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
#         self.result2.setFixedHeight(90)
#         item = QTableWidgetItem('-')
#         item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#         item.setFont(result_font)
#         self.result2.setItem(0, 0, item)
#
#         combo_result_font = QFont(result_font)
#         combo_result_font.setPointSize(30)
#
#         self.combined_result = QTableWidget(1, 1)
#         self.combined_result.setFocusPolicy(Qt.FocusPolicy.NoFocus)
#         self.combined_result.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
#         header_item = QTableWidgetItem('Combined Decision')
#         header_item.setFont(header_font)
#         self.combined_result.setHorizontalHeaderItem(0, header_item)
#         self.combined_result.horizontalHeader().setMinimumHeight(30)
#         self.combined_result.setFixedHeight(140)
#         item = QTableWidgetItem('-')
#         item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#         item.setFont(combo_result_font)
#         item.setBackground(QColor(265, 265, 265))
#         self.combined_result.setItem(0, 0, item)
#
#         for result in [self.result1, self.result2, self.combined_result]:
#             result.verticalHeader().setVisible(False)
#             result.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
#             result.verticalHeader().setStretchLastSection(True)
#             result.setSelectionMode(QTableWidget.SelectionMode.NoSelection)
#             result.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
#
#         self.measure_button = QPushButton('Ready')
#         self.measure_button.setFixedHeight(80)
#         self.measure_button.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
#         button_font = QFont()
#         button_font.setPointSize(16)
#         button_font.setBold(True)
#         self.measure_button.setFont(button_font)
#         self.measure_button.setStyleSheet(QPushButton {background-color: rgb(206, 240, 206); border-style: outset; border-width: 2px; border-radius: 10px; border-color: rgb(150, 180, 150);}
#                                              QPushButton:pressed {background-color: rgb(226, 250, 226); border-style: solid;})
#         self.measure_button.clicked.connect(self.demo_measurement)
#
#         xarion_logo = QLabel()
#         xarion_image = QPixmap('assets/XARION jpg-Logo_800x351.jpg').scaledToWidth(200, Qt.TransformationMode.SmoothTransformation)
#         xarion_logo.setPixmap(xarion_image)
#         xarion_logo.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
#
#         layout_right = QVBoxLayout()
#         layout_right.setSpacing(20)
#         layout_right.addWidget(self.result1)
#         layout_right.addWidget(self.result2)
#         layout_right.addWidget(self.combined_result)
#         layout_right.addWidget(self.measure_button)
#         layout_right.addWidget(xarion_logo)
#         layout_right.setAlignment(xarion_logo, Qt.AlignmentFlag.AlignHCenter)
#         layout_right.insertStretch(3, stretch=1)
#         layout_right.insertStretch(5, stretch=1)
#         widget_right = QWidget()
#         widget_right.setFixedWidth(350)
#         widget_right.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Preferred)
#         widget_right.setLayout(layout_right)
#
#         layout = QHBoxLayout()
#         layout.setContentsMargins(50, 50, 50, 50)
#         layout.addWidget(widget_left)
#         layout.addWidget(widget_right)
#
#         self.setLayout(layout)
#         page_palette = self.palette()
#         page_palette.setColor(QPalette.Window, QColorConstants.White)
#         self.setAutoFillBackground(True)
#         self.setPalette(page_palette)
#
#         idx = [1, 2, 3, 4]
#         envelope_curve = np.mean(self.demo_curves[idx, :], axis=0)
#         std_dev = np.std(self.demo_curves[idx, :], axis=0)
#
#         envelope_lower_curve = envelope_curve - 0.5 - 2 * std_dev
#         self.envelope_lower.append([QPointF(j * 0.002, envelope_lower_curve[j]) for j in range(len(envelope_lower_curve))])
#         envelope_upper_curve = envelope_curve + 0.5 + 2 * std_dev
#         self.envelope_upper.append([QPointF(j * 0.002, envelope_upper_curve[j]) for j in range(len(envelope_upper_curve))])
#
#     def demo_measurement(self):
#         self.measure_button.setText('Measuring')
#         self.measure_button.setEnabled(False)
#         self.measure_button.setStyleSheet(QPushButton {background-color: rgb(242, 216, 128); border-style: outset; border-width: 2px; border-radius: 10px; border-color: rgb(161, 126, 13);}
#                                              QPushButton:disabled {background-color: rgb(242, 216, 128); border-style: solid; border-color: rgb(227, 217, 184); color: rgb(0, 0, 0)})
#         self.result1.item(0, 0).setText('-')
#         self.result2.item(0, 0).setText('-')
#         self.combined_result.item(0, 0).setText('-')
#         self.combined_result.item(0, 0).setBackground(QColor(265, 265, 265))
#
#         self.energy_curve.clear()
#         self.curve_idx = self.numb_of_measurements % len(self.avail_measurements)
#         wp_number = self.avail_measurements[self.curve_idx]
#         self.numb_of_measurements += 1
#         self.info_table.item(0, 1).setText(str(wp_number))
#         self.plot_index = 0
#         self.curve_to_plot = self.demo_curves[self.curve_idx]
#         self.timer = QTimer(self)
#         self.timer.timeout.connect(self.draw_curve)
#         self.timer.start(40)
#
#     def draw_curve(self):
#         if self.plot_index < len(self.curve_to_plot):
#             self.energy_curve.append([QPointF(idx * 0.002, self.curve_to_plot[idx]) for idx in range(self.plot_index, self.plot_index + 8)])
#             self.plot_index += 8
#         else:
#             self.timer.stop()
#             del self.timer
#
#             self.result1.item(0, 0).setText(str(self.demo_results[self.curve_idx][0]) + ' %')
#             self.result2.item(0, 0).setText(str(self.demo_results[self.curve_idx][1]))
#             self.combined_result.item(0, 0).setText(self.demo_results[self.curve_idx][2])
#             if self.demo_results[self.curve_idx][2] == 'NOK':
#                 result_color = QColor(252, 40, 40)
#             else:
#                 result_color = QColor(46, 252, 40)
#             self.combined_result.item(0, 0).setBackground(result_color)
#
#             self.measure_button.setText('Ready')
#             self.measure_button.setEnabled(True)
#             self.measure_button.setStyleSheet(QPushButton {background-color: rgb(206, 240, 206); border-style: outset; border-width: 2px; border-radius: 10px; border-color: rgb(150, 180, 150);}
#                                                  QPushButton:pressed {background-color: rgb(226, 250, 226); border-style: solid;})
# """