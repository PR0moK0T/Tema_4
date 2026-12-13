from .base import BaseValidator


class SingleChoiceValidator(BaseValidator):
    def check_answer(self, user_ans, correct_ans):
        return user_ans == correct_ans