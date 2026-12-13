import requests
from django.conf import settings


class CheckServiceError(Exception):
    """Сервис проверки недоступен или вернул что-то неправильное."""


def check_answer(question_type, user_answer, correct_answer):
    payload = {
        "question_type": question_type,
        "user_answer": user_answer,
        "correct_answer": correct_answer,
    }
    try:
        response = requests.post(
            f"{settings.FLASK_SERVICE_URL}/check", json=payload, timeout=5
        )
    except requests.RequestException:
        raise CheckServiceError("Сервис проверки недоступен")

    if response.status_code != 200:
        raise CheckServiceError(f"Сервис проверки вернул ошибку {response.status_code}")

    try:
        data = response.json()
        return bool(data["is_correct"]), int(data["score"])
    except (ValueError, KeyError, TypeError):
        raise CheckServiceError("Сервис проверки вернул некорректный ответ")