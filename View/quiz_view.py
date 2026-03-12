from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QRadioButton, QButtonGroup, QPushButton, QProgressBar
)
from PyQt5.QtCore import Qt


class QuizView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QuizMaster")
        self.resize(400, 300)

        # Question + Score (header)
        self.question_label = QLabel("")
        self.question_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.question_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.score_label1 = QLabel("Score :")
        self.score_label1.setStyleSheet("font-size: 14px; color: #ffffff;")
        self.score_label2 = QLabel("0")
        self.score_label2.setStyleSheet("font-size: 14px; font-weight: bold; color: #54a0ff;")

        # Radio buttons (dynamiques)
        self.button_group = QButtonGroup(self)
        self.radio_buttons = []
        for _ in range(4):
            rb = QRadioButton("")
            self.button_group.addButton(rb)
            self.radio_buttons.append(rb)

        self.answers_layout = QVBoxLayout()
        self.answers_layout.setSpacing(15)
        for rb in self.radio_buttons:
            self.answers_layout.addWidget(rb)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setFormat("%p%")
        self.answers_layout.addWidget(self.progress_bar)

        # Navigation
        self.prev_button = QPushButton("Précédent")
        self.next_button = QPushButton("Suivant")
        navigation_layout = QHBoxLayout()
        navigation_layout.setSpacing(30)
        navigation_layout.addWidget(self.prev_button)
        navigation_layout.addWidget(self.next_button)

        # Header layout: question à gauche, score à droite
        header_layout = QHBoxLayout()
        header_layout.addWidget(self.question_label)
        header_layout.addStretch()
        header_layout.addWidget(self.score_label1)
        header_layout.addWidget(self.score_label2)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.addLayout(header_layout)
        main_layout.addLayout(self.answers_layout)
        main_layout.addLayout(navigation_layout)
        self.setLayout(main_layout)

        self.setStyleSheet("""
            QWidget {
                background-color: #1e3a5f;
            }
            QPushButton {
                background-color: #2e86de;
                color: #ffffff;
                border: none;
                border-radius: 6px;
                padding: 8px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #54a0ff;
            }
            QPushButton:pressed {
                background-color: #1a6fc4;
            }
            QProgressBar {
                border: 1px solid #54a0ff;
                border-radius: 4px;
                text-align: center;
                color: #ffffff;
            }
            QProgressBar::chunk {
                background-color: #2e86de;
                border-radius: 4px;
            }
        """)

    def update_question(self, question, answers):
        self.question_label.setText(question)
        for rb, answer in zip(self.radio_buttons, answers):
            rb.setText(answer)
            rb.setChecked(False)
            rb.setEnabled(True)

    def update_score(self, score):
        self.score_label2.setText(str(score))
