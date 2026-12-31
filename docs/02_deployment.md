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
