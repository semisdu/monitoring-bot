# Схема БД и справочник команд бота

## 1. Схема таблиц SQLite (`database/monitoring.db`)
Управляется классом `MonitoringDB` (`database/monitoring_db.py`):

* **`user_settings`**: настройки пользователей (`user_id` PK, `language` default `'ru'`, `created_at`, `updated_at`).
* **`alerts`**: журнал алертов и инцидентов (`id`, `alert_type`, `title`, `message`, `server_id`, `severity`, `is_active`, `resolved`, `resolved_at`, `created_at`).
* **`command_logs`**: аудит вызовов команд пользователями (`id`, `user_id`, `command`, `timestamp`).
* **`site_checks`**: история HTTP-проверок сайтов (`id`, `site_id`, `status`, `response_time`, `status_code`, `timestamp`).
* **`system_checks`**: история метрик серверов (`id`, `server_id`, `cpu_percent`, `memory_percent`, `disk_percent`, `timestamp`).

## 2. Обработчики команд (`bot/handlers/`)
Регистрация всех команд и кнопок происходит через `register_handlers()` в `bot/handlers/callbacks.py`.

* **Базовые и навигация (`start.py`, `help.py`, `version.py`, `common.py`):**
  * `start_command`, `help_command`, `version_command` — приветствие, справка и версия бота.
  * `get_user_id`, `send_or_edit_message` — общие хелперы для работы с сообщениями.
* **Мониторинг и отчеты (`status.py`, `stats.py`, `sites.py`, `monitor.py`):**
  * `status_command`, `format_server_status` — сводный статус серверов.
  * `site_command` — проверка доступности сайтов.
  * `monitor_status_command`, `monitor_log_command` — управление фоновым мониторингом и логами.
  * `stats_command` — статистика работы и метрик.
* **Инциденты и обслуживание (`alerts.py`, `logs.py`, `cleanup.py`):**
  * `alerts_command` — просмотр активных алертов.
  * `logs_command` — чтение логов бота и систем.
  * `cleanup_command` — очистка устаревших записей.
* **Инфраструктура (`proxmox.py`, `docker.py`):**
  * `pve_status_command`, `pbs_status_command` — статус нод Proxmox VE и бэкапов PBS.
  * `docker_menu_command`, `docker_check_server`, `docker_check_all`, `docker_restart_server`, `docker_restart_all` — управление и проверка Docker-контейнеров.
* **Inline-кнопки (`callbacks.py`):**
  * `callback_handler` — единый роутер нажатий на inline-клавиатуры (`keyboards.py`).
