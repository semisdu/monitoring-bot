# Карта разработчика (Developer Guide)

## 1. Архитектурные механизмы
* **Кэш конфига (`config/loader.py`):** YAML читается один раз в `_config_cache`. Для перечитывания без рестарта используется `reload_config()`. `config/settings.py` формирует словари совместимости (`SERVERS`, `DOCKER_CONFIG`, `SITES` и др.).
* **Поиск SSH-ключа (`find_ssh_key`):** ищет по очереди в `paths.ssh_keys`, `~/.ssh/`, текущей директории и `<проект>/keys/`.
* **RateLimiter (`bot/core.py`):** лимит 10 запросов за 60 сек, при превышении — бан на 300 сек. `admin_chat_id` не ограничивается.
* **Жизненный цикл инцидента (`bot/scheduler.py`):** при ошибке вызывается `record_error()`, при восстановлении — `resolve_error_by_server()` или `resolve_error_by_site_url()`.

## 2. Быстрая навигация («Где менять?»)
* **Серверы, сайты, пороги CPU/RAM, расписание:** `config/config.yml`
* **Новая команда бота:** создать файл в `bot/handlers/` и зарегистрировать в `bot/handlers/__init__.py` (`register_handlers`)
* **Тексты и переводы:** `config/locales/ru.json`, `en.json`, `uk.json`
* **Логика SSH / таймауты:** `utils/ssh.py` и `utils/ssh_pool.py`
* **Запросы к SQLite:** `database/monitoring_db.py` (`get_db()`)
* **Логика алертов и дедупликации:** `analytics/error_analyzer.py`

## 3. Типовые сценарии (How-To)

### Сценарий А: Добавить новый сервер или сайт в мониторинг
1. Добавьте блок с уникальным `id` и `type` (`docker`, `pve`, `pbs`) в секцию `servers:` или URL в `sites:` файла `config/config.yml`.
2. Перезапустите службу: `sudo systemctl restart monitoring-bot-refactored`.

### Сценарий Б: Добавить новый тип проверки
1. Создайте модуль проверки в `checks/`.
2. Добавьте секцию в `config/config.yml` и геттер в `config/loader.py`.
3. Добавьте задачу (`add_job` с `CronTrigger`) в `bot/scheduler.py`.
4. При необходимости добавьте команду в `bot/handlers/` и `bot/handlers/__init__.py`.

### Сценарий В: Работа с локализацией (`config/locales/`)
Система переводов работает через `bot/language.py` и три JSON-файла: `config/locales/ru.json`, `en.json` и `uk.json` (старый `config/languages.py` не используется). Язык пользователя хранится в `database/language.db`.

* **Добавить новую фразу в существующие языки:**
  1. Добавьте одинаковый ключ во все три файла: `ru.json`, `en.json` и `uk.json`.
  2. Вызывайте в коде через `get_text(user_id, 'категория', 'ключ', param=value)`. Если ключ забыть в `en.json` или `uk.json`, бот автоматически подставит текст из `ru.json`.

* **Добавить 4-й язык (например, `de`):**
  1. Скопируйте `config/locales/ru.json` в `config/locales/de.json` и переведите значения.
  2. В `bot/language.py` добавьте код в `SUPPORTED_LANGUAGES` и название в `LANGUAGE_NAMES`.
  3. Проверьте кнопки выбора языка в `bot/keyboards.py` и перезапустите бота (`sudo systemctl restart monitoring-bot-refactored`).
