# Проект Администрирования движения денежных средств

Описание проекта
- Веб‑приложение на Django для управления расходов и доходов
- Функциональность: создание, редактирование, просмотр, удаление записей, а так же справочниками(статус, тип, категория и подкатегория)

## Стек технолгий
- Python
- Django
- База данных SQLite
- Дополнительно: dotenv для конфигурации из .env

### Как запустить проект локально
Склонировать репозиторий:

    git clone https://github.com/EvgenyiFilatov/cash_flow.git

Перейдите в директорию с проектом:

    cd cash_flow

Установить пакетный менеджер UV командой:

    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

И синхронизировать:

    uv sync

Настроить переменные окружения:

    Скопировать .env.example → .env и заполнить основные поля: SECRETKEY, DEBUG

Применить миграции:

    python manage.py migrate

Создать суперпользователя:

    python manage.py createsuperuser

Запустить сервер:

    python manage.py runserver

Или в Docker:

    docker compose up --build

Открыть в браузере:

    http://127.0.0.1:8000
