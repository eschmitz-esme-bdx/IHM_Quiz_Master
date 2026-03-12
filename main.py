import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from View.quiz_view import QuizView
from Model.quiz_model import QuizModel
from Controller.quiz_controller import QuizController

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setWindowIcon(QIcon("Resources/quizicon.png"))
model = QuizModel()
view = QuizView()
controller = QuizController(model, view)
view.show()
sys.exit(app.exec_())
