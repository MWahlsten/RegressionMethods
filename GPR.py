from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QComboBox, QLineEdit, QGridLayout
from PyQt6.QtCore import QTimer, Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np

from GPRPlot import GPRPlotWindow

class GPRWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.open_windows = []

        self.setWindowTitle("Option 1")
        self.setGeometry(300, 200, 600, 400)

        # Layout
        main_layout   = QVBoxLayout()
        layout        = QVBoxLayout()
        layout_method = QGridLayout()
        layout_data   = QGridLayout()
        layout_button = QVBoxLayout()

        title = QLabel("Gaussian Process Regression")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")

        # Label to display selected option
        self.kernel_label = QLabel("Kernel:")
        self.kernel_label.setFixedWidth(150)

        # Drop down menu
        self.combo_kernel = QComboBox()
        self.combo_kernel.addItems(["RBF", "ExpSineSquared", "Matern", "RationalQuadratic", "DotProduct", "ConstantKernel"])
        self.combo_kernel.setFixedWidth(150)
        self.combo_kernel.currentTextChanged.connect(self.update_options)

        layout_method.addWidget(self.kernel_label, 0, 0)
        layout_method.addWidget(self.combo_kernel, 0, 1)

        # Add 2 rows of Label + Dropdown
        self.input_edit  = []
        self.input_label = []
        for row in range(1, 3):
            self.input_label.append(QLabel("Length scale:"))
            self.input_edit.append(QLineEdit())
            self.input_edit[-1].setFixedWidth(150)
            self.input_edit[-1].setFixedHeight(30)
            self.input_label[-1].setFixedWidth(150)
            self.input_label[-1].setFixedHeight(30)
            self.input_edit[-1].setText('1')

            layout_method.addWidget(self.input_label[-1], row, 0)   # (row, column)
            layout_method.addWidget(self.input_edit[-1],  row, 1)

        # Samples input
        self.number_input_label = QLabel("Number of samples:")
        self.number_input_label.setFixedWidth(150)

        self.number_input  = QLineEdit()
        self.number_input.setFixedWidth(150)
        self.number_input.setText('100')

        # Data
        self.data_noise_label = QLabel("Noise parameter:")
        self.data_noise_label.setFixedWidth(150)

        self.data_noise_input = QLineEdit()
        self.data_noise_input.setFixedWidth(150)
        self.data_noise_input.setText('0.1')

        # Plot button
        self.plot_button = QPushButton("Plot")
        self.plot_button.clicked.connect(self.start_plotting)
        self.plot_button.setFixedWidth(150)

        layout.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        layout_method.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        layout_data.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        layout_button.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)

        layout.addWidget(title)
        layout_data.addWidget(self.number_input_label)
        layout_data.addWidget(self.number_input)
        layout_data.addWidget(self.data_noise_label)
        layout_data.addWidget(self.data_noise_input)
        layout_button.addWidget(self.plot_button)

        main_layout.addLayout(layout,        stretch=1)
        main_layout.addLayout(layout_method, stretch=1)
        main_layout.addLayout(layout_data,   stretch=1)
        main_layout.addLayout(layout_button, stretch=1)

        self.setLayout(main_layout)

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

    def start_plotting(self):
        n_samples   = int(self.number_input.text())
        noise_param = float(self.data_noise_input.text())
        param_1     = float(self.input_edit[0].text())
        param_2     = float(self.input_edit[1].text())
        kernel      = self.combo_kernel.currentText()
        win = GPRPlotWindow(n_samples, noise_param, kernel, param_1, param_2)
        self.open_windows.append(win)
        win.show()

    def update_options(self):
        if self.combo_kernel.currentText() == 'RBF':
            self.input_label[0].setText('Length scale')
            self.input_label[1].setVisible(False)
            self.input_edit[1].setVisible(False)
        elif self.combo_kernel.currentText() == 'Matern':
            self.input_label[0].setText('Length scale')
            self.input_label[1].setText('nu')
            self.input_label[1].setVisible(True)
            self.input_edit[1].setVisible(True)
        elif self.combo_kernel.currentText() == 'RationalQuadratic':
            self.input_label[0].setText('Length scale')
            self.input_label[1].setText('alpha')
            self.input_label[1].setVisible(True)
            self.input_edit[1].setVisible(True)
        elif self.combo_kernel.currentText() == 'ExpSineSquared':
            self.input_label[0].setText('Length scale')
            self.input_label[1].setText('Periodicity')
            self.input_label[1].setVisible(True)
            self.input_edit[1].setVisible(True)
        elif self.combo_kernel.currentText() == 'DotProduct':
            self.input_label[0].setText('Sigma')
            self.input_label[1].setVisible(False)
            self.input_edit[1].setVisible(False)
        elif self.combo_kernel.currentText() == 'ConstantKernel':
            self.input_label[0].setText('Constant value')
            self.input_label[1].setVisible(False)
            self.input_edit[1].setVisible(False)
