Трекер полезных привычек

Бэкенд-часть приложения для отслеживания полезных привычек, построенная на Django REST Framework 
с рассылкой напоминаний через Telegram-бота.

Стек технологий
- Python 3.14, Django, Django REST Framework
- PostgreSQL
- Celery, Celery Beat, Redis
- drf-yasg (Swagger / Redoc)
- Telegram Bot API

Основной функционал
- Регистрация и авторизация пользователей
- CRUD-операции для личных привычек
- Просмотр списка публичных привычек других пользователей
- Валидация привычек
- Автоматическая отправка напоминаний в Telegram
- Интерактивная документация Swagger / Redoc

Запуск проекта локально
1. Клонируйте репозиторий и перейдите в папку проекта
2. Установите зависимости и активируйте виртуальное окружение
3. Создайте файл .env в корне проекта по образцу .env.sample
4. Примените миграции базы данных
5. Запустите сервер, обработчик задач и планировщик


Тестирование

Запуск тестов и проверка покрытия кода:
Name                    Stmts   Miss  Cover
-------------------------------------------
habits\__init__.py          0      0   100%
habits\admin.py             1      0   100%
habits\apps.py              3      0   100%
habits\models.py           18      1    94%
habits\paginators.py        5      0   100%
habits\permissions.py       6      3    50%
habits\serializers.py       9      0   100%
habits\services.py          6      0   100%
habits\tasks.py            13      0   100%
habits\urls.py              5      0   100%
habits\validators.py       33     18    45%
habits\views.py            35      3    91%
users\__init__.py           0      0   100%
users\admin.py              1      0   100%
users\apps.py               3      0   100%
users\models.py            14      0   100%
users\serializers.py       13      0   100%
users\urls.py               6      0   100%
users\views.py             21      0   100%
-------------------------------------------
TOTAL                     192     25    87%



