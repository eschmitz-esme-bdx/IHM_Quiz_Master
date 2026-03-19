from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QRadioButton, QButtonGroup, QPushButton, QProgressBar
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap


class QuizView(QWidget):
    def __init__(self):
        super().__init__()

        # Question + Score (header)
        self.question_label = QLabel("")
        self.question_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.question_label.setWordWrap(True)
        self.question_label.setObjectName("questionLabel")

        self.score_label1 = QLabel("Score :")
        self.score_label1.setObjectName("scoreLabel")
        self.score_label2 = QLabel("0")
        self.score_label2.setObjectName("scoreLabel")

        # Radio buttons (dynamiques)
        self.button_group = QButtonGroup(self)
        self.radio_buttons = []
        for _ in range(4):
            rb = QRadioButton("")
            self.button_group.addButton(rb)
            self.radio_buttons.append(rb)

        answers_layout = QVBoxLayout()
        answers_layout.setSpacing(10)
        for rb in self.radio_buttons:
            answers_layout.addWidget(rb)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setFormat("%p%")
        self.progress_bar.setFixedHeight(20)

        # Navigation
        self.prev_button = QPushButton("Précédent")
        self.next_button = QPushButton("Suivant")
        navigation_layout = QHBoxLayout()
        navigation_layout.setSpacing(16)
        navigation_layout.addWidget(self.prev_button)
        navigation_layout.addWidget(self.next_button)

        # Header layout: question à gauche, score à droite
        header_layout = QHBoxLayout()
        header_layout.addWidget(self.question_label, stretch=1)
        header_layout.addWidget(self.score_label1)
        header_layout.addWidget(self.score_label2)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(16)
        main_layout.addLayout(header_layout)
        main_layout.addLayout(answers_layout)
        main_layout.addWidget(self.progress_bar)
        main_layout.addLayout(navigation_layout)
        self.setLayout(main_layout)

        self.bg_label = QLabel(self)
        pixmap = QPixmap("Resources/quizview.jpg")
        self.bg_label.setPixmap(pixmap)
        self.bg_label.setScaledContents(True)
        self.bg_label.lower()

    def update_question(self, question, answers):
        self.question_label.setText(question)
        for rb, answer in zip(self.radio_buttons, answers):
            rb.setText(answer)
            rb.setChecked(False)
            rb.setEnabled(True)

    def update_score(self, score):
        self.score_label2.setText(str(score))

    def resizeEvent(self, event):
        self.bg_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def showEvent(self, event):
        self.bg_label.setGeometry(0, 0, self.width(), self.height())
        super().showEvent(event)
