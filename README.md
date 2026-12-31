# Monitoring Bot (`@edupost_monitor_bot`)

Асинхронный Telegram-бот для комплексного мониторинга инфраструктуры, виртуализации и веб-сервисов.

## Технологический стек
* **Язык:** Python 3 (asyncio)
* **Telegram API:** `python-telegram-bot` (>= 22.6)
* **Планировщик:** `APScheduler` (>= 3.10.0)
* **SSH:** `paramiko` (>= 3.4.0) с пулом соединений (`utils/ssh_pool.py`)
* **БД:** SQLite (изолированные БД в `database/`)
* **Конфигурация:** YAML (`config/config.yml`) + `.env`

## Быстрый старт
1. `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
2. `cp .env.example .env && cp config/config.yml.example config/config.yml`
3. Проверка окружения: `./quick_test.sh`
4. Запуск: `python run.py`

## Документация
* [01. Архитектура и поток данных](docs/01_architecture.md)
* [02. Деплой, systemd и обслуживание](docs/02_deployment.md)
* [03. Справочник модулей проекта](docs/03_modules.md)
* [04. Карта разработчика и рецепты](docs/04_developer_guide.md)
* [05. Справочник конфигурации (config.yml)](docs/05_configuration.md)
* [Ротация логов](docs/logrotate.md)
* [06. Схема БД и справочник команд бота](docs/06_database_and_commands.md)
