from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt


class StartView(QWidget):
    def __init__(self):
        super().__init__()

        title_label = QLabel("QuizMaster")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setObjectName("title")

        desc_label = QLabel("Testez vos connaissances sur Python et PyQt5 !")
        desc_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Démarrer")

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        layout.addStretch()
        layout.addWidget(title_label)
        layout.addWidget(desc_label)
        layout.addSpacing(10)
        layout.addWidget(self.start_button)
        layout.addStretch()
        self.setLayout(layout)
