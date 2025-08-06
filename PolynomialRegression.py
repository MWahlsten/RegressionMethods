from PyQt6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QComboBox, QLineEdit
from PyQt6.QtCore import QTimer, Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np

from PolynomialRegressionPlot import PolynomialRegressionPlotWindow

class PolynomialRegressionWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.open_windows = []

        self.setWindowTitle("Option 1")
        self.setGeometry(300, 200, 600, 400)

        # Plot data buffer
        self.x_data = np.linspace(0, 10, 200)
        self.phase = 0  # for animated sine wave

        # Layout
        main_layout = QVBoxLayout()
        layout      = QVBoxLayout()
        layout2     = QHBoxLayout()
        layout3     = QVBoxLayout()

        title = QLabel("Option 1 Live Plot")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")

        self.plot_widget = FigureCanvas(Figure(figsize=(5, 3), facecolor="#1e1e1e"))
        self.ax = self.plot_widget.figure.add_subplot(111)
        self.ax.set_facecolor("#121212")
        self.ax.tick_params(colors='white')
        self.ax.spines[:].set_color("white")
        self.ax.title.set_color("white")
        self.line, = self.ax.plot([], [], color='cyan')
        self.ax.set_ylim(-1.5, 1.5)
        self.ax.set_xlim(0, 10)
        self.ax.set_title("Live Sine Wave")

        # Drop down menu
        self.combo = QComboBox()
        self.combo.addItems(["Option 1", "Option 2", "Option 3"])
        self.combo.setMinimumWidth(150)
        self.combo.setMaximumWidth(150)

        self.combo2 = QComboBox()
        self.combo2.addItems(["Option 4", "Option 5", "Option 6"])
        self.combo2.setMinimumWidth(150)
        self.combo2.setMaximumWidth(150)

        # Label to display selected option
        self.combo_label = QLabel("Select an option:")
        self.combo_label.setMinimumWidth(150)
        self.combo_label.setMaximumWidth(150)

        # Numeric input
        self.number_input  = QLineEdit()
        self.number_input2 = QLineEdit()
        self.number_input_label  = QLabel("Number of samples:")
        self.number_input2_label = QLabel("Input 2:")
        self.number_input.setMinimumWidth(150)
        self.number_input.setMaximumWidth(150)
        self.number_input.setText('100')
        self.number_input2.setMinimumWidth(150)
        self.number_input2.setMaximumWidth(150)
        self.number_input_label.setMinimumWidth(150)
        self.number_input_label.setMaximumWidth(150)
        self.number_input2_label.setMinimumWidth(75)
        self.number_input2_label.setMaximumWidth(75)

        # Start button
        self.start_button = QPushButton("Start Plot")
        self.start_button.clicked.connect(self.start_plotting)
        self.start_button.setMinimumWidth(150)
        self.start_button.setMaximumWidth(150)

        layout2.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        layout3.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)

        layout.addWidget(title)
        layout2.addWidget(self.combo)
        layout2.addWidget(self.combo2)
        layout2.addWidget(self.number_input_label)
        layout2.addWidget(self.number_input)
        layout2.addWidget(self.number_input2_label)
        layout2.addWidget(self.number_input2)
        layout3.addWidget(self.start_button)

        main_layout.addLayout(layout,  stretch=1)
        main_layout.addLayout(layout2, stretch=1)
        main_layout.addLayout(layout3, stretch=1)

        self.setLayout(main_layout)
        # Timer setup
        self.timer = QTimer()
        self.timer.setInterval(100)  # update every 100 ms
        self.timer.timeout.connect(self.update_plot)

        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #f0f0f0;
                font-family: Segoe UI;
                font-size: 16px;
            }
            QPushButton {
                background-color: #2a2a2a;
                border: 1px solid #3c3c3c;
                padding: 1px;
                border-radius: 1px;
            }
            QLineEdit {
                background-color: #2a2a2a;
            }
            QPushButton:hover {
                background-color: #444;
            }
        """)

    def start_plotting(self, n_samples):
        n_samples = int(self.number_input.text())
        win = PolynomialRegressionPlotWindow(n_samples)
        self.open_windows.append(win)
        win.show()
        
    def update_plot(self):
        # Create sine wave with shifting phase
        y_data = np.sin(self.x_data + self.phase)
        self.line.set_data(self.x_data, y_data)
        self.plot_widget.draw()
        self.phase += 0.1  # increment phase for animation
