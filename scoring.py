class ScoringSystem:
    def __init__(self):
        self.score = 0
        self.total_questions = 0
        self.correct_answers = 0
        self.progress = 0  # percentage

    def reset(self):
        self.score = 0
        self.total_questions = 0
        self.correct_answers = 0
        self.progress = 0

    def answer_question(self, is_correct):
        self.total_questions += 1
        if is_correct:
            self.correct_answers += 1
            self.score += 10  # 10 points per correct answer
        self._update_progress()

    def _update_progress(self):
        if self.total_questions > 0:
            self.progress = (self.correct_answers / self.total_questions) * 100

    def get_score(self):
        return self.score

    def get_progress(self):
        return self.progress

    def get_correct_count(self):
        return self.correct_answers

    def get_total_questions(self):
        return self.total_questions

    def get_results_summary(self):
        percentage = self.progress
        grade = self._get_grade(percentage)
        return {
            'score': self.score,
            'correct': self.correct_answers,
            'total': self.total_questions,
            'percentage': percentage,
            'grade': grade
        }

    def _get_grade(self, percentage):
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'