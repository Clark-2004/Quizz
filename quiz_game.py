import tkinter as tk
from question_bank import QuestionBank
from scoring import ScoringSystem
from gui import QuizGUI

class QuizGame:
    def __init__(self):
        self.question_bank = QuestionBank()
        self.scoring = ScoringSystem()

        self.root = tk.Tk()
        self.gui = QuizGUI(self.root, self.question_bank, self.scoring, self._on_answer)

    def _on_answer(self, is_correct, correct_answer):
        self.gui.show_feedback(is_correct, correct_answer)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = QuizGame()
    game.run()