from flask import Blueprint, jsonify, request

from .errors import error_response
from .validators import get_validator

bp = Blueprint("check", __name__)


@bp.get("/health")
def health():
    return jsonify({"status": "ok"})


@bp.post("/check")
def check():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error_response("Тело запроса должно быть JSON-объектом")

    for field in ("question_type", "user_answer", "correct_answer"):
        if field not in data:
            return error_response(f"Не хватает поля: {field}")

    question_type = data["question_type"]
    validator = get_validator(question_type)
    if validator is None:
        return error_response(f"Неизвестный тип вопроса: {question_type}")

    user_ans = data["user_answer"]
    correct_ans = data["correct_answer"]

    if question_type == "multi":
        if not isinstance(user_ans, list) or not isinstance(correct_ans, list):
            return error_response("Для multi оба ответа должны быть списками")
    else:
        if not isinstance(user_ans, str):
            return error_response("Ответ студента должен быть строкой")
        text_variants = (
            question_type == "text"
            and isinstance(correct_ans, list)
            and len(correct_ans) > 0
            and all(isinstance(v, str) for v in correct_ans)
        )
        if not isinstance(correct_ans, str) and not text_variants:
            return error_response(
                "Эталон должен быть строкой (для text можно списком строк)"
            )

    is_correct = validator.check_answer(user_ans, correct_ans)
    return jsonify({"is_correct": is_correct, "score": 1 if is_correct else 0})