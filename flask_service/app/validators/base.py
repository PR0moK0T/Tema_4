from abc import ABC, abstractmethod


class BaseValidator(ABC):
    @abstractmethod
    def check_answer(self, user_ans, correct_ans):
        """Вернуть True, если ответ верный, иначе False."""