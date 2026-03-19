from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap


class ResultView(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("resultScreen")

        title_label = QLabel("Quiz terminé !")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setObjectName("title")

        self.score_label = QLabel("")
        self.score_label.setAlignment(Qt.AlignCenter)

        self.restart_button = QPushButton("Recommencer")

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        layout.addStretch()
        layout.addWidget(title_label)
        layout.addWidget(self.score_label)
        layout.addSpacing(10)
        layout.addWidget(self.restart_button)
        layout.addStretch()
        self.setLayout(layout)

        self.bg_label = QLabel(self)
        pixmap = QPixmap("Resources/result.jpeg")
        self.bg_label.setPixmap(pixmap)
        self.bg_label.setScaledContents(True)
        self.bg_label.lower()

    def resizeEvent(self, event):
        self.bg_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def showEvent(self, event):
        self.bg_label.setGeometry(0, 0, self.width(), self.height())
        super().showEvent(event)

    def update_score(self, score, total):
        self.score_label.setText(f"Votre score : {score} / {total}")
