import json


class QuizModel:
    def __init__(self, json_file="Resources/questions.json"):
        self.questions = self.load_questions(json_file)
        self.current_index = 0
        self.score = 0
        self.answered_questions = set()

    def load_questions(self, json_file):
        with open(json_file, encoding="utf-8") as f:
            return json.load(f)

    def get_current_question(self):
        return self.questions[self.current_index]

    def check_answer(self, answer):
        if answer == self.get_current_question()["correct"]:
            self.score += 1
            return True
        return False
