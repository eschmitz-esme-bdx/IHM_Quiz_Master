from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt
# TODO: importer QPixmap → from PyQt5.QtGui import QPixmap


class StartView(QWidget):
    def __init__(self):
        super().__init__()
        # TODO: self.setObjectName("startScreen")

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
        # TODO: layout.setAlignment(Qt.AlignCenter)
        self.setLayout(layout)

        # TODO: ajouter l'image de fond (QLabel + QPixmap + setScaledContents + lower)
        # self.bg_label = QLabel(self)
        # pixmap = QPixmap("Resources/start.png")
        # self.bg_label.setPixmap(pixmap)
        # self.bg_label.setScaledContents(True)
        # self.bg_label.lower()

    # TODO: implémenter resizeEvent pour adapter l'image de fond à la taille de la fenêtre
    def resizeEvent(self, event):
        pass
