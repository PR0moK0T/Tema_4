from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Question, Quiz, StudentResult
from .services import CheckServiceError, check_answer


@login_required
def quiz_list(request):
    return render(request, "quizzes/quiz_list.html", {"quizzes": Quiz.objects.all()})


@login_required
def quiz_take(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.questions.all()

    if request.method != "POST":
        return render(
            request, "quizzes/quiz_take.html", {"quiz": quiz, "questions": questions}
        )

    rows = []
    for question in questions:
        key = f"q_{question.id}"
        if question.question_type == Question.MULTI:
            answer = request.POST.getlist(key)
        else:
            answer = request.POST.get(key, "")

        try:
            is_correct, score = check_answer(
                question.question_type, answer, question.correct_answer
            )
        except CheckServiceError as exc:
            rows.append({"question": question, "answer": answer, "error": str(exc)})
            continue

        StudentResult.objects.create(
            student=request.user,
            question=question,
            student_answer=answer,
            is_correct=is_correct,
            score=score,
        )
        rows.append(
            {"question": question, "answer": answer, "is_correct": is_correct}
        )

    return render(request, "quizzes/quiz_result.html", {"quiz": quiz, "rows": rows})