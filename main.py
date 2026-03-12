import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from Model.quiz_model import QuizModel
from View.quiz_view import QuizView
# TODO: Importer StartView depuis View.start_view
# TODO: Importer ResultView depuis View.result_view
# TODO: Importer MainWindow depuis View.main_window
from Controller.quiz_controller import QuizController

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setWindowIcon(QIcon("Resources/quizicon.png"))

model = QuizModel()
# TODO: Instancier start_view = StartView()
quiz_view = QuizView()
# TODO: Instancier result_view = ResultView()
# TODO: Instancier main_window = MainWindow(start_view, quiz_view, result_view)

# TODO: Remplacer par QuizController(model, start_view, quiz_view, result_view, main_window)
# TODO: Afficher main_window.show() au lieu de quiz_view.show()
controller = QuizController(model, quiz_view)
quiz_view.show()
sys.exit(app.exec_())
