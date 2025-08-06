from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QSlider
from PyQt6.QtCore import QTimer, Qt
from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg as FigureCanvas,
    NavigationToolbar2QT as NavigationToolbar
)
from matplotlib.figure import Figure
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline

class PolynomialRegressionPlotWindow(QWidget):
    def __init__(self, n_samples):
        super().__init__()
        self.setWindowTitle("Option 1")
        self.setGeometry(300, 200, 600, 400)

        # Layout
        main_layout = QVBoxLayout()
        layout  = QVBoxLayout()
        layout2 = QVBoxLayout()
        layout3 = QVBoxLayout()

        title = QLabel("Option 1 Live Plot")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")

        # 5. Plot
        self.canvas  = FigureCanvas(Figure(figsize=(5, 3), facecolor="#1e1e1e"))
        self.toolbar = NavigationToolbar(self.canvas, self)

        # Slider
        self.label = QLabel("Value: 0")
        self.slider = QSlider(Qt.Orientation.Horizontal)  # Horizontal slider
        self.slider.setMinimum(0)
        self.slider.setMaximum(20)
        self.slider.setValue(10)
        self.slider.setTickInterval(1)
        self.slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.slider.valueChanged.connect(lambda value: self.plot(n_samples, value))
        layout3.addWidget(self.label)
        layout3.addWidget(self.slider)

        main_layout.addLayout(layout,  stretch=1)
        main_layout.addLayout(layout2, stretch=10)
        main_layout.addLayout(layout3, stretch=1)

        # Add toolbar and canvas to layout
        layout2.addWidget(self.toolbar)
        layout2.addWidget(self.canvas)
        self.plot(n_samples)

        layout.addWidget(title)

        main_layout.addLayout(layout,  stretch=1)
        main_layout.addLayout(layout2, stretch=10)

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

    def plot(self, n_samples, value=10):
        # 1. Generate training data (noisy sine wave)
        rng = np.random.default_rng(0)
        X = np.linspace(0, 10, n_samples).reshape(-1, 1)
        y = (value / 10.0) * np.sin(X).ravel() + rng.normal(0, 0.2, X.shape[0])  # noise added

        # Create polynomial regression model (degree 2)
        degree = 8
        model = make_pipeline(PolynomialFeatures(degree), LinearRegression())
        model.fit(X, y)

        # Predict
        X_test  = np.linspace(0, 10, 1000).reshape(-1, 1)
        y_exact = (value / 10.0) * np.sin(X_test).ravel()
        y_pred = model.predict(X_test)

        ax = self.canvas.figure.add_subplot(111)
        ax.clear()
        #ax.plot(X_test, y_exact, label='Samples')
        ax.plot(X_test, y_pred,  label='Mean solution')
        ax.plot(X_test, y_exact, label='Exact solution')
        ax.plot(X, y, 'ro', label='Training Data')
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