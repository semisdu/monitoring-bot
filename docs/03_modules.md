# Справочник модулей проекта

## 1. Проверки (`checks/`)
* `servers.py` — CPU, RAM, Disk, Load Average, Uptime Linux-серверов по SSH.
* `proxmox.py` & `pve_monitor.py` — ноды Proxmox VE, виртуальные машины (VM) и LXC.
* `pbs_monitor.py` — статус бэкапов и датасторов в Proxmox Backup Server.
* `docker.py` & `container_monitor.py` — статус Docker-контейнеров.
* `container_log_monitor.py` & `log_monitor.py` — поиск ошибок в логах систем и контейнеров.
* `site_checker.py` — HTTP-статусы, таймауты и SSL сайтов.
* `course_monitor.py` — мониторинг учебной платформы/курсов.

## 2. Telegram-бот (`bot/`)
* `core.py` — ядро бота, сборка `Application`, антиспам (`RateLimiter`).
* `notifications.py` — отправка алертов и ежедневных отчетов.
* `keyboards.py` — меню и inline-кнопки.
* `language.py` — локализация из `config/locales/{ru,uk,en}.json`.
* `handlers/` — команды: `start`, `help`, `common`, `status`, `monitor`, `proxmox`, `docker`, `sites`, `logs`, `alerts`, `stats`, `report`, `cleanup`, `version`, `donate`, `callbacks`.

## 3. Конфиг, утилиты и аналитика
* `config/loader.py` & `config/settings.py` — загрузка `config.yml` и слой совместимости.
* `utils/ssh.py` & `utils/ssh_pool.py` — SSH-клиент и пул переиспользуемых сессий.
* `analytics/error_analyzer.py` — дедупликация и автозакрытие ошибок.
