# Сервис проверки ответов для образовательной платформы (LMS)

Упрощённая система управления обучением (LMS), разделённая на два независимых сервиса:
1. **Django (`django_part`)** — управление тестами, вопросами, прохождение тестов студентами, админ-панель и хранение результатов в SQLite.
2. **Flask (`flask_service`)** — REST API микросервис для полиморфной проверки ответов (один вариант, множественный выбор, текстовый ввод).

---

## Структура проекта

```text
.
├── django_part/                # Основной веб-сервис (порт 8000)
│   ├── config/                 # Настройки проекта (FLASK_SERVICE_URL и др.)
│   ├── quizzes/                # Приложение тестов (модели, формы, views, services)
│   └── manage.py
├── flask_service/              # Микросервис проверки ответов (порт 5000)
│   ├── app/
│   │   ├── validators/         # Полиморфные валидаторы (Base, Single, Multi, Text, Registry)
│   │   ├── errors.py           # Форматирование JSON-ошибок
│   │   └── routes.py           # API маршруты (/health, /check)
│   ├── tests/                  # Unit-тесты валидаторов (pytest)
│   ├── config.py
│   └── run.py
└── README.md
```

---

## Запуск проекта

Для работы системы необходимо запустить оба сервиса в двух отдельных окнах терминала.

### 1. Запуск микросервиса проверки (Flask)
```bash
cd flask_service
pip install -r requirements.txt
python run.py
```
Сервис запустится по адресу `http://127.0.0.1:5000`.

### 2. Запуск основного приложения (Django)
```bash
cd django_part
pip install django requests
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Приложение будет доступно по адресу `http://127.0.0.1:8000` (админ-панель: `http://127.0.0.1:8000/admin/`).

### 3. Запуск автотестов (pytest)
```bash
cd flask_service
pytest
```

---

## Контракт API микросервиса (Flask)

### Проверка работоспособности
* **Метод и путь:** `GET /health`
* **Ответ (`200 OK`):**
```json
{
  "status": "ok"
}
```

### Проверка ответа студента
* **Метод и путь:** `POST /check`
* **Заголовки:** `Content-Type: application/json`

#### Поля запроса (JSON)
| Поле | Тип | Описание |
| :--- | :--- | :--- |
| `question_type` | `string` | Тип вопроса: `"single"`, `"multi"` или `"text"`. |
| `user_answer` | `string` \| `list[str]` | Ответ, отправленный студентом. |
| `correct_answer` | `string` \| `list[str]` | Эталонный правильный ответ из базы данных. |

#### Передача списков для множественного выбора (`multi`)
Для вопросов с типом `"multi"` поля `user_answer` и `correct_answer` передаются в виде **JSON-массивов строк** (например, `["B", "A"]` и `["A", "B"]`). Перед сравнением валидатор `MultiChoiceValidator` сортирует оба списка, поэтому порядок выбранных вариантов не влияет на итоговый результат.

Для типа `"text"` поле `correct_answer` может быть передано как одной строкой (`"mojang studios"`), так и списком допустимых эталонов (`["mojang studios", "mojang"]`).

#### Поля ответа (`200 OK`)
| Поле | Тип | Описание |
| :--- | :--- | :--- |
| `is_correct` | `boolean` | Результат проверки (`true` — верно, `false` — неверно). |
| `score` | `integer` | Начисленный балл (`1` при верном ответе, `0` при неверном). |

---

## Примеры запросов и ответов

### 1. Успешная проверка: текстовый ввод (`text`)
Лишние пробелы и регистр символов игнорируются:

**Запрос:**
```json
{
  "question_type": "text",
  "user_answer": "  MoJang   Studios ",
  "correct_answer": "mojang studios"
}
```

**Ответ (`200 OK`):**
```json
{
  "is_correct": true,
  "score": 1
}
```

### 2. Успешная проверка: множественный выбор (`multi`)
Порядок элементов в списке не имеет значения:

**Запрос:**
```json
{
  "question_type": "multi",
  "user_answer": ["Python", "Django"],
  "correct_answer": ["Django", "Python"]
}
```

**Ответ (`200 OK`):**
```json
{
  "is_correct": true,
  "score": 1
}
```

### 3. Ошибка валидации: отсутствует обязательное поле
**Запрос:**
```json
{
  "question_type": "single",
  "user_answer": "Link"
}
```

**Ответ (`400 Bad Request`):**
```json
{
  "error": "Не хватает поля: correct_answer"
}
```

### 4. Ошибка валидации: неверный тип данных для `multi`
**Запрос:**
```json
{
  "question_type": "multi",
  "user_answer": "Option A",
  "correct_answer": ["Option A", "Option B"]
}
```

**Ответ (`400 Bad Request`):**
```json
{
  "error": "Для multi оба ответа должны быть списками"
}
```

### 5. Ошибка валидации: неизвестный тип вопроса
**Запрос:**
```json
{
  "question_type": "boolean",
  "user_answer": "true",
  "correct_answer": "true"
}
```

**Ответ (`400 Bad Request`):**
```json
{
  "error": "Неизвестный тип вопроса: boolean"
}
```
