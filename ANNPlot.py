from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import QTimer, Qt
from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg as FigureCanvas,
    NavigationToolbar2QT as NavigationToolbar
)
from matplotlib.figure import Figure
import numpy as np
import tensorflow as tf

class ANNPlotWindow(QWidget):
    def __init__(self, n_samples):
        super().__init__()
        self.setWindowTitle("Random Forest")
        self.setGeometry(300, 200, 600, 400)

        # Layout
        main_layout = QVBoxLayout()
        layout  = QVBoxLayout()
        layout2 = QVBoxLayout()

        title = QLabel("Random Forest Plot")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold;")

        # 5. Plot
        self.canvas  = FigureCanvas(Figure(figsize=(5, 3), facecolor="#1e1e1e"))
        self.toolbar = NavigationToolbar(self.canvas, self)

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

    def plot(self, n_samples):

        # Generate synthetic data
        rng = np.random.default_rng(0)
        X   = np.linspace(0, 10, n_samples).reshape(-1, 1)
        y   = np.sin(X).ravel() + rng.normal(0, 0.2, X.shape[0])  # noise added

        # Create test points
        X_test = np.linspace(0, 10, 1000).reshape(-1, 1)

        # Define the model
        model = tf.keras.Sequential([
            tf.keras.layers.Input(shape=(1,)),
            tf.keras.layers.Dense(64, activation='relu'),
            tf.keras.layers.Dense(64, activation='relu'),
            tf.keras.layers.Dense(1)
        ])

        # Compile
        model.compile(optimizer='adam', loss='mse')

        # Train
        model.fit(X, y, epochs=300, verbose=0)

        # Predict
        y_pred = model.predict(X_test)

        # Plot
        ax = self.canvas.figure.add_subplot(111)
        ax.plot(X_test, y_pred, label='Random Forest Prediction')
        ax.plot(X_test, np.sin(X_test), label='True Function')
        #ax.plot(X, y, 'ro', label='Training Data')
        ax.set_title("Random Forest Regression")
        ax.set_xlabel("X")
        ax.set_ylabel("y")
        ax.legend()
        ax.set_ylim(-1.5, 1.5)
        ax.set_xlim(0, 10)
        ax.grid(alpha=0.3)
        ax.set_facecolor("#121212")
        ax.tick_params(colors='white')
        ax.spines[:].set_color("white")
        ax.title.set_color("white")
        self.canvas.draw() 