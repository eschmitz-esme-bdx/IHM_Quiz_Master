import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from View.quiz_view import QuizView

app = QApplication(sys.argv)
app.setWindowIcon(QIcon("Resources/quizicon.png"))
window = QuizView()
window.show()
sys.exit(app.exec_())
