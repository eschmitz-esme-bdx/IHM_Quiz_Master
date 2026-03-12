from PyQt5.QtWidgets import QMainWindow, QStackedWidget

# Constantes pour identifier chaque page
START_PAGE = 0
QUIZ_PAGE = 1
RESULT_PAGE = 2


class MainWindow(QMainWindow):
    def __init__(self, start_view, quiz_view, result_view):
        super().__init__()
        self.setWindowTitle("QuizMaster")
        self.resize(400, 300)

        # TODO: Créer self.stack = QStackedWidget()

        # TODO: Ajouter les 3 vues dans l'ordre START_PAGE, QUIZ_PAGE, RESULT_PAGE
        #       avec self.stack.addWidget(...)

        # TODO: Définir self.stack comme widget central (setCentralWidget)

        # TODO: Afficher la page de démarrage par défaut
        #       avec self.show_page(START_PAGE)

    def show_page(self, index):
        # TODO: Changer la page affichée dans le QStackedWidget
        pass
