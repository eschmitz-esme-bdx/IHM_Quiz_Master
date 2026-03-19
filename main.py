import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from Model.quiz_model import QuizModel
from View.quiz_view import QuizView
from View.start_view import StartView
from View.result_view import ResultView
from View.main_window import MainWindow
from Controller.quiz_controller import QuizController

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setWindowIcon(QIcon("Resources/quizicon.png"))

# TODO: charger Resources/style.qss et l'appliquer à l'application
# with open("Resources/style.qss") as f:
#     app.setStyleSheet(f.read())

model = QuizModel()
start_view = StartView()
quiz_view = QuizView()
result_view = ResultView()
main_window = MainWindow(start_view, quiz_view, result_view)
controller = QuizController(model, start_view, quiz_view, result_view, main_window)
main_window.show()
sys.exit(app.exec_())
