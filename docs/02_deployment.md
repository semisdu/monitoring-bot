# Деплой и обслуживание

Проект развернут на сервере в директории проекта (например, `/opt/monitoring-bot`) как служба `systemd`.

## Управление службой (`monitoring-bot-refactored.service`)
* Статус: `sudo systemctl status monitoring-bot-refactored`
* Перезапуск: `sudo systemctl restart monitoring-bot-refactored`
* Остановка / Запуск: `sudo systemctl stop monitoring-bot-refactored` / `start`

## SSH и отладка
* Ключ доступа к узлам: `~/.ssh/id_ed25519_monitoring` (права `600`).
* `./quick_test.sh` — быстрая проверка сервиса, SSH-ключа, конфига и логов.
* `health_check.py` — проверка жизнеспособности самого бота.
* `debug_analyzer.py` — ручная отладка анализатора ошибок (`analytics/error_analyzer.py`).
* Логи пишутся в `logs/bot.log` в JSON-формате (ротация описана в `docs/logrotate.md`).

## Запуск в Docker (рекомендуемый способ)
В корне проекта подготовлены `Dockerfile`, `docker-compose.yml` и `.dockerignore`. Базы данных (`database/`), логи (`logs/`), конфиг (`config/config.yml`) и SSH-ключ монтируются с хоста как volumes.

* **Сборка и запуск в фоне:**
  ```bash
  docker compose up -d --build
  ```
* **Просмотр логов и статуса контейнера:**
  ```bash
  docker compose ps
  docker compose logs -f
  ```
* **Остановка / Перезапуск:**
  ```bash
  docker compose restart
  docker compose down
  ```
