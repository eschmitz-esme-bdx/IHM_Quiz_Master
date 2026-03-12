from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton
from PyQt5.QtCore import Qt


class ResultView(QWidget):
    def __init__(self):
        super().__init__()

        # TODO: Créer un QLabel titre (ex: "Quiz terminé !")

        # TODO: Créer self.score_label = QLabel()
        #       Ce label affichera le score (mis à jour par update_score)

        # TODO: Créer self.restart_button = QPushButton("Recommencer")

        # TODO: Assembler dans un QVBoxLayout centré
        #       avec marges et espacement

        # TODO: Appliquer le même stylesheet que dans quiz_view.py

    def update_score(self, score, total):
        # TODO: Mettre à jour self.score_label avec le texte
        #       ex: f"Votre score : {score} / {total}"
        pass
