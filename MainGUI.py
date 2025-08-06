import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton,
    QVBoxLayout, QHBoxLayout, QListWidget, QLabel 
)
from PyQt6.QtCore import Qt

from GPR import GPRWindow
from RandomForest import RandomForestWindow
from ANN import ANNWindow
from PolynomialRegression import PolynomialRegressionWindow

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main")
        self.init_ui()
        self.open_windows = []

    def init_ui(self):

        # Layouts
        main_layout = QHBoxLayout()
        left_panel  = QVBoxLayout()
        right_panel = QVBoxLayout()

        # Status Log
        self.status_label = QLabel("Status Log:")
        self.status_list  = QListWidget()

        left_panel.addWidget(self.status_label)
        left_panel.addWidget(self.status_list)
        
        # Buttons
        title_label = QLabel("Regression techniques")
        title_label.setObjectName("titleLabel")

        right_panel.addSpacing(10)
        right_panel.addWidget(title_label, alignment=Qt.AlignmentFlag.AlignHCenter)
        right_panel.addSpacing(50)

        right_panel.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)

        for option in ["Gaussian Process Regression", "Random Forest", "Artificial Neural Network", "Polynomial Regression"]:
            btn = QPushButton(option)
            btn.setMinimumWidth(400)
            btn.clicked.connect(lambda _, opt=option: self.open_option_window(opt))
            right_panel.addSpacing(10)
            right_panel.addWidget(btn)

        right_panel.addStretch()

        # Add panels to main layout
        main_layout.addLayout(left_panel,  stretch=1)
        main_layout.addLayout(right_panel, stretch=3)

        self.setLayout(main_layout)
        self.setMinimumSize(800, 1000)
        self.apply_dark_theme()

    def open_option_window(self, option_name):
        self.status_list.addItem(f"{option_name} selected...")
        if option_name == 'Gaussian Process Regression':
            win = GPRWindow()
        elif option_name == 'Random Forest':
            win = RandomForestWindow()
        elif option_name == 'Artificial Neural Network':
            win = ANNWindow()
        else:
            win = PolynomialRegressionWindow()

        self.open_windows.append(win)
        win.show()

    def log_status(self, message):
        self.status_list.addItem(message)

    def apply_dark_theme(self):
        # Simple dark stylesheet
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #f0f0f0;
                font-family: Segoe UI;
                font-size: 14px;
            }
            QPushButton {
                background-color: #121212;
                border: 1px solid #3c3c3c;
                padding: 8px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #444;
            }
            QListWidget {
                background-color: #1e1e1e;
                border: none;
            }
            QLabel {
                font-weight: bold;
            }
            QLabel#titleLabel {
                font-size: 28px;
                font-weight: bold;
            }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
