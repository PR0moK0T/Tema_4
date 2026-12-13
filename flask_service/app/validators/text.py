from .base import BaseValidator


class TextValidator(BaseValidator):
    def check_answer(self, user_ans, correct_ans):
        variants = [correct_ans] if isinstance(correct_ans, str) else correct_ans
        cleaned_user = self._clean(user_ans)
        return any(cleaned_user == self._clean(v) for v in variants)

    def _clean(self, text):
        return " ".join(text.lower().split())