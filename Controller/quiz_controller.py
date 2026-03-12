from PyQt5.QtWidgets import QMessageBox


class QuizController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.next_button.clicked.connect(self.next_question)
        self.view.prev_button.clicked.connect(self.prev_question)
        self.view.progress_bar.setMaximum(len(self.model.questions))
        self.update_view()

    def update_view(self):
        question = self.model.get_current_question()
        self.view.update_question(question["question"], question["answers"])
        self.view.progress_bar.setValue(self.model.current_index + 1)
        self.view.update_score(self.model.score)

        # Désactiver les boutons si la question a déjà été répondue
        if self.model.current_index in self.model.answered_questions:
            for btn in self.view.button_group.buttons():
                btn.setEnabled(False)

    def next_question(self):
        # Valider la réponse uniquement si la question n'a pas encore été répondue
        if self.model.current_index not in self.model.answered_questions:
            selected_button = self.view.button_group.checkedButton()

            if not selected_button:
                QMessageBox.warning(
                    self.view,
                    "Attention",
                    "Veuillez sélectionner une réponse."
                )
                return

            answer = selected_button.text()
            is_correct = self.model.check_answer(answer)
            self.model.answered_questions.add(self.model.current_index)

            if is_correct:
                QMessageBox.information(self.view, "Résultat", "Bonne réponse ✓")
            else:
                QMessageBox.information(self.view, "Résultat", "Mauvaise réponse ✗")

            for btn in self.view.button_group.buttons():
                btn.setEnabled(False)
            self.view.update_score(self.model.score)

        # Naviguer vers la question suivante
        if self.model.current_index + 1 < len(self.model.questions):
            self.model.current_index += 1
            self.update_view()
        else:
            QMessageBox.information(
                self.view,
                "Quiz terminé",
                f"Quiz terminé ! Votre score final : {self.model.score}/{len(self.model.questions)}"
            )

    def prev_question(self):
        if self.model.current_index > 0:
            self.model.current_index -= 1
            self.update_view()
