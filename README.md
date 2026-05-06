# Контрольная работа №4 — FastAPI

Готовый проект для контрольной работы по дисциплине **«Технологии разработки серверных приложений»**.

В проекте реализованы:

- **Задание 9.1** — Alembic-миграции для таблицы `products`;
- **Задание 10.1** — пользовательские классы исключений и обработчики ошибок;
- **Задание 10.2** — Pydantic-валидация JSON-запросов и кастомный обработчик ошибок валидации;
- **Задание 11.1** — модульные тесты через `pytest` и `TestClient`;
- **Задание 11.2** — асинхронные тесты через `pytest-asyncio`, `httpx.AsyncClient`, `ASGITransport` и `Faker`.

## 1. Установка

```bash
python -m venv .venv
```

### Windows PowerShell

```bash
.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
source .venv/bin/activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## 2. Переменные окружения

В проекте есть пример файла окружения:

```bash
.env.example
```

По умолчанию используется SQLite:

```env
DATABASE_URL=sqlite:///./products.db
```

Файл `.env` добавлен в `.gitignore`, реальные секреты публиковать не нужно.

## 3. Миграции Alembic

Применить миграции:

```bash
alembic upgrade head
```

После выполнения миграций будет создана таблица `products` с полями:

- `id`
- `title`
- `price`
- `count`
- `description`

Первая миграция создаёт таблицу `products` и добавляет две записи. Вторая миграция добавляет поле `description`, которое является `NOT NULL`.

Откатить последнюю миграцию:

```bash
alembic downgrade -1
```

## 4. Запуск приложения

```bash
uvicorn app.main:app --reload
```

После запуска документация API будет доступна по адресам:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 5. Проверка основной функциональности

### Проверка запуска

```bash
curl http://127.0.0.1:8000/
```

### Получение списка продуктов

Перед этим нужно выполнить `alembic upgrade head`.

```bash
curl http://127.0.0.1:8000/products
```

### Создание продукта

```bash
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{"title":"Mouse","price":1499.99,"count":20,"description":"Wireless mouse"}'
```

### Проверка пользовательского исключения A

```bash
curl http://127.0.0.1:8000/exceptions/check-number/-1
```

Ожидаемый статус: `400`.

### Проверка пользовательского исключения B

```bash
curl http://127.0.0.1:8000/exceptions/resources/999
```

Ожидаемый статус: `404`.

### Проверка валидации пользователя

Валидный запрос:

```bash
curl -X POST http://127.0.0.1:8000/validation/users \
  -H "Content-Type: application/json" \
  -d '{"username":"student","age":19,"email":"student@example.com","password":"password123"}'
```

Невалидный запрос:

```bash
curl -X POST http://127.0.0.1:8000/validation/users \
  -H "Content-Type: application/json" \
  -d '{"username":"student","age":17,"email":"bad-email","password":"123"}'
```

Ожидаемый статус: `422`, тело ответа содержит `error_code: VALIDATION_ERROR`.

### Проверка in-memory пользователей

Создание пользователя:

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"username":"ivan","age":20}'
```

Получение пользователя:

```bash
curl http://127.0.0.1:8000/users/1
```

Удаление пользователя:

```bash
curl -X DELETE http://127.0.0.1:8000/users/1
```

## 6. Запуск тестов

```bash
pytest -v
```

Тесты проверяют:

- успешный запуск приложения;
- пользовательские исключения с кодами `400` и `404`;
- кастомный формат ошибок валидации;
- создание пользователя `201`;
- получение пользователя `200`;
- получение несуществующего пользователя `404`;
- удаление пользователя `204`;
- повторное удаление пользователя `404`;
- изоляцию in-memory хранилища между тестами.

## 7. Структура проекта

```text
KR4_FastAPI_Control_Work/
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       ├── 0001_create_products_table.py
│       └── 0002_add_product_description.py
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── exceptions.py
│   └── routers/
│       ├── products.py
│       ├── errors.py
│       ├── validation.py
│       └── memory_users.py
├── tests/
│   ├── conftest.py
│   ├── test_custom_errors_and_validation.py
│   └── test_memory_users_async.py
├── alembic.ini
├── pytest.ini
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
