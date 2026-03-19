from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap


class StartView(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("startScreen")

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
        layout.setAlignment(Qt.AlignCenter)
        self.setLayout(layout)

        self.bg_label = QLabel(self)
        pixmap = QPixmap("Resources/start.png")
        self.bg_label.setPixmap(pixmap)
        self.bg_label.setScaledContents(True)
        self.bg_label.lower()

    def resizeEvent(self, event):
        self.bg_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)
