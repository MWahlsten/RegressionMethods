from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QSlider
from PyQt6.QtCore import QTimer, Qt
from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg as FigureCanvas,
    NavigationToolbar2QT as NavigationToolbar
)
from matplotlib.figure import Figure
import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel, ExpSineSquared, Matern, RationalQuadratic, ConstantKernel, DotProduct

class GPRPlotWindow(QWidget):
    def __init__(self, n_samples, noise_param, kernel, param_1, param_2):
        super().__init__()
        self.setWindowTitle("Option 1")
        self.setGeometry(300, 200, 600, 400)

        # Layout
        main_layout = QVBoxLayout()
        layout  = QVBoxLayout()
        layout2 = QVBoxLayout()
        layout3 = QVBoxLayout()

        title = QLabel("Gaussian Process Regression plot")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")

        # 5. Plot
        self.canvas  = FigureCanvas(Figure(figsize=(5, 3), facecolor="#1e1e1e"))
        self.toolbar = NavigationToolbar(self.canvas, self)

        # Add toolbar and canvas to layout
        layout2.addWidget(self.toolbar)
        layout2.addWidget(self.canvas)
        self.plot(n_samples, noise_param, kernel, param_1, param_2)

        layout.addWidget(title)

        # Slider
        self.label = QLabel("Value: 0")
        self.slider = QSlider(Qt.Orientation.Horizontal)  # Horizontal slider
        self.slider.setMinimum(0)
        self.slider.setMaximum(20)
        self.slider.setValue(10)
        self.slider.setTickInterval(1)
        self.slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.slider.valueChanged.connect(lambda value: self.plot(n_samples, noise_param, kernel, param_1, param_2, value))
        layout3.addWidget(self.label)
        layout3.addWidget(self.slider)

        main_layout.addLayout(layout,  stretch=1)
        main_layout.addLayout(layout2, stretch=10)
        main_layout.addLayout(layout3, stretch=1)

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
        if not self.timer.isActive():
            self.timer.start()
        else:
            self.timer.stop()

    def option_selected(self, text):
        self.combo_label.setText(f"You selected: {text}")

    def plot(self, n_samples, noise_param, kernel_in, param_1, param_2, value=10):
        # 1. Generate training data (noisy sine wave)
        rng = np.random.default_rng(0)
        X = np.linspace(0, 10, n_samples).reshape(-1, 1)
        y = (value / 10.0) * np.sin(X).ravel() + rng.normal(0, noise_param, X.shape[0])  # noise added

        # 2. Define kernel:
        if kernel_in == 'RBF':
            kernel = RBF(length_scale=param_1) + WhiteKernel(noise_level=noise_param)
        elif kernel_in == 'ExpSineSquared':
            kernel = ExpSineSquared(length_scale=param_1, periodicity=param_2) + WhiteKernel(noise_level=noise_param)
        elif kernel_in == 'Matern':
            kernel = Matern(length_scale=param_1, nu=param_2) + WhiteKernel(noise_level=noise_param)
        elif kernel_in == 'RationalQuadratic':
            kernel = RationalQuadratic(length_scale=param_1, alpha=param_2) + WhiteKernel(noise_level=noise_param)
        elif kernel_in == 'DotProduct':
            kernel = DotProduct(sigma_0=param_1) + WhiteKernel(noise_level=noise_param)
        elif kernel_in == 'ConstantKernel':
            kernel = ConstantKernel(constant_value=param_1) + WhiteKernel(noise_level=noise_param)

        # 3. Fit GPR model
        gpr = GaussianProcessRegressor(kernel=kernel, random_state=0)
        gpr.fit(X, y)

        # 4. Predict
        X_test = np.linspace(0, 10, 1000).reshape(-1, 1)
        y_exact = (value / 10.0) * np.sin(X_test).ravel()
        y_mean, y_std = gpr.predict(X_test, return_std=True)

        ax = self.canvas.figure.add_subplot(111)
        ax.clear()
        #ax.plot(X_test, y_exact, label='Samples')
        ax.plot(X_test, y_mean,  label='Mean solution')
        ax.plot(X_test, y_exact, label='Exact solution')
        ax.plot(X, y, 'ro', label='Training Data')
        ax.fill_between(X_test.ravel(), y_mean - y_std, y_mean + y_std, color='cyan', alpha=0.2, label='Uncertainty')
        ax.set_facecolor("#121212")
        ax.tick_params(colors='white')
        ax.set_ylim(-1.5, 1.5)
        ax.set_xlim(0, 10)
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.grid(True, alpha=0.3)
        ax.spines[:].set_color("white")
        ax.title.set_color("white")
        ax.legend()
        ax.set_title('Gaussian Process Regression (Periodic Kernel)')
        self.canvas.draw() 