from django.conf import settings
from django.db import models


class Quiz(models.Model):
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)

    def __str__(self):
        return self.title


class Question(models.Model):
    SINGLE = "single"
    MULTI = "multi"
    TEXT = "text"
    TYPE_CHOICES = [
        (SINGLE, "Один вариант"),
        (MULTI, "Несколько вариантов"),
        (TEXT, "Текстовый ввод"),
    ]

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField("Текст вопроса")
    question_type = models.CharField("Тип", max_length=10, choices=TYPE_CHOICES)
    options = models.JSONField("Варианты ответа", default=list, blank=True)
    correct_answer = models.JSONField("Правильный ответ")

    def __str__(self):
        return self.text[:50]


class StudentResult(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    student_answer = models.JSONField("Ответ студента")
    is_correct = models.BooleanField("Верно")
    score = models.PositiveSmallIntegerField("Балл")
    checked_at = models.DateTimeField("Время проверки", auto_now_add=True)