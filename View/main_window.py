from PyQt5.QtWidgets import QMainWindow, QStackedWidget

START_PAGE = 0
QUIZ_PAGE = 1
RESULT_PAGE = 2


class MainWindow(QMainWindow):
    def __init__(self, start_view, quiz_view, result_view):
        super().__init__()
        self.setWindowTitle("QuizMaster")
        self.setFixedSize(800, 600)

        self.stack = QStackedWidget()
        self.stack.addWidget(start_view)
        self.stack.addWidget(quiz_view)
        self.stack.addWidget(result_view)
        self.setCentralWidget(self.stack)

        self.show_page(START_PAGE)

    def show_page(self, index):
        self.stack.setCurrentIndex(index)
