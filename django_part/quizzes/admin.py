from django.contrib import admin

from .models import Question, Quiz, StudentResult


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 3


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]


@admin.register(StudentResult)
class StudentResultAdmin(admin.ModelAdmin):
    list_display = ("student", "question", "is_correct", "score", "checked_at")