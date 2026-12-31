# Архитектура и поток данных

## Точки входа и жизненный цикл
1. `run.py` — добавляет корень проекта в `sys.path` и вызывает `main()`.
2. `main.py` — настраивает JSON-логирование (`config.settings.setup_logging`), создает `MonitoringBot` (`bot/core.py`) и запускает цикл `asyncio.run()`.
3. `bot/core.py` — инициализирует Telegram-приложение, регистрирует хендлеры (`bot/handlers/`), запускает планировщик (`bot/scheduler.py`) и пул SSH (`utils/ssh_pool.py`).

## Поток данных
1. `APScheduler` (`bot/scheduler.py`) запускает проверки по Cron-расписанию.
2. Модули в `checks/` опрашивают серверы/PVE/PBS/Docker через `utils/ssh_pool.py` и сайты через HTTP.
3. Результаты пишутся в `database/*.db` через `database/monitoring_db.py`.
4. `analytics/error_analyzer.py` фиксирует сбои или закрывает решенные инциденты.
5. `bot/notifications.py` отправляет алерты и отчеты в Telegram.

## Базы данных (`database/`)
* `monitoring.db` — метрики и статусы серверов, сайтов, контейнеров.
* `errors.db` — история ошибок и активных инцидентов.
* `analytics.db` — агрегированная статистика для отчетов.
* `bot.db` и `users.db` — состояние бота и права пользователей.
* `language.db` — язык интерфейса пользователей (`ru`, `uk`, `en`).
