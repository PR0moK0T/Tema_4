from .base import BaseValidator


class MultiChoiceValidator(BaseValidator):
    def check_answer(self, user_ans, correct_ans):
        return sorted(user_ans) == sorted(correct_ans)