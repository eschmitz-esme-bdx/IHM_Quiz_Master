from PyQt5.QtWidgets import QMainWindow, QStackedWidget

# Constantes pour identifier chaque page
START_PAGE = 0
QUIZ_PAGE = 1
RESULT_PAGE = 2


class MainWindow(QMainWindow):
    def __init__(self, start_view, quiz_view, result_view):
        super().__init__()
        self.setWindowTitle("QuizMaster")
        self.resize(480, 380)

        # TODO: Créer self.stack = QStackedWidget()

        # TODO: Ajouter les 3 vues dans l'ordre START_PAGE, QUIZ_PAGE, RESULT_PAGE
        #       avec self.stack.addWidget(...)

        # TODO: Définir self.stack comme widget central (setCentralWidget)

        # TODO: Afficher la page de démarrage par défaut
        #       avec self.show_page(START_PAGE)

        self.setStyleSheet("""
            QMainWindow, QStackedWidget, QWidget {
                background-color: #1e3a5f;
            }
            QLabel {
                background-color: transparent;
                color: #ffffff;
                font-size: 14px;
            }
            QLabel#title       { color: #54a0ff; font-size: 28px; font-weight: bold; }
            QLabel#score_value { color: #54a0ff; font-weight: bold; }
            QRadioButton { background-color: transparent; color: #ffffff; font-size: 14px; }
            QRadioButton::indicator {
                width: 16px;
                height: 16px;
                border-radius: 8px;
                border: 2px solid #54a0ff;
                background-color: transparent;
            }
            QRadioButton::indicator:checked { background-color: #54a0ff; }
            QPushButton {
                background-color: #2e86de;
                color: #ffffff;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover   { background-color: #54a0ff; }
            QPushButton:pressed { background-color: #1a6fc4; }
            QProgressBar {
                background-color: #2a4a7a;
                border: none;
                border-radius: 5px;
                color: transparent;
            }
            QProgressBar::chunk { background-color: #54a0ff; border-radius: 5px; }
        """)

    def show_page(self, index):
        # TODO: Changer la page affichée dans le QStackedWidget
        pass
