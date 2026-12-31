# CHANGELOG


## v0.1.0 (2026-12-31)

### Bug Fixes

- Add icons to report menu and fix analytics language keys
  ([`1d9a09c`](https://github.com/semisdu/monitoring-bot/commit/1d9a09c956d0c84c0abafb86ba430078069e3246))

- Added icons to report menu buttons (📅, 📈, 🚨, 🔔) - Fixed analytics language keys structure in all
  three languages - Added missing error_types and daily_report sections - Improved menu clarity for
  active alerts vs regular alerts

- Correct site status check in /stats command
  ([`10eb450`](https://github.com/semisdu/monitoring-bot/commit/10eb450abcef18afffd9b1fd24a7f61ebb60ab96))

- Fixed condition checking site status (was comparing string 'up' with number 200) - Now properly
  uses status field from site_checker results - All 5 sites now show correctly as working

- Make donate button multilingual
  ([`dbb0e5b`](https://github.com/semisdu/monitoring-bot/commit/dbb0e5b86415f29fef6c7b475d280bfc0da0ff75))

- Replaced hardcoded Ukrainian text with get_text() call - Added 'donate' key to all language files
  (ru/uk/en) - Button now shows correct language based on user's choice

- Resolve_error_by_site_url теперь ищет по домену
  ([`6578f8c`](https://github.com/semisdu/monitoring-bot/commit/6578f8c907ec9ae2e29cea7a42336fd91db62eec))

- Добавлен метод _extract_domain() для извлечения домена из URL - resolve_error_by_site_url() теперь
  ищет по домену через LIKE - Это решает проблему, когда URL меняется (http -> https) - Старые
  ошибки автоматически снимаются при следующей успешной проверке

- Restore country flags in LANGUAGE_NAMES and clean duplicate import
  ([`c5960b9`](https://github.com/semisdu/monitoring-bot/commit/c5960b9efa3244740e8d3678a5f0caa3f32b47ea))

- Track config/settings.py in git
  ([`82202a7`](https://github.com/semisdu/monitoring-bot/commit/82202a7ab6f6e7c829f1cc4b613449d81df700fd))

- Добавлен sudo для pvesh в PVE мониторинге
  ([`c12487c`](https://github.com/semisdu/monitoring-bot/commit/c12487c684f4fc7e58e0f90a36012482e02cf8e3))

- Добавлены обработчики для кнопок алертов
  ([`19a532b`](https://github.com/semisdu/monitoring-bot/commit/19a532bcb09d403073bc32838400f6155e67ec11))

- Импортированы clear_all_alerts, resolve_alert_callback, show_alert_details - Добавлены обработчики
  alerts_clear_all, alert_resolve_, alert_details_ - Кнопка 'Очистить все' теперь работает

- Исправлен баг с зависанием при тестовом уведомлении
  ([`d5af68f`](https://github.com/semisdu/monitoring-bot/commit/d5af68fd2329ad59a99d7bb3d5b48a5e7fe6ca41))

- Убран второй экземпляр Bot в notifications.py - Добавлена инициализация NotificationManager с
  общим ботом - Исправлен reply_markup в common.py - Добавлено меню после отправки тестового
  уведомления - Добавлены переводы notifications.test_success/test_fail

- Исправление ежедневного отчёта и локализации
  ([`37117b4`](https://github.com/semisdu/monitoring-bot/commit/37117b4ee06fb1ae5caa534efcbbbb3710e71a03))

- Исправлен language.py для поддержки вложенных категорий (analytics.error_types) - Исправлен
  notifications.py для корректного вызова get_text() - Обновлены языковые файлы (ru, uk, en) с
  daily_report и analytics.error_types - Исправлен resolve_error_by_server() - теперь очищает все
  типы ошибок - Исправлена ошибка no such column: timestamp в monitoring_db.py - Ежедневный отчёт
  теперь работает корректно

- Исправление работы планировщика и ежедневных отчётов
  ([`9d67cad`](https://github.com/semisdu/monitoring-bot/commit/9d67cad22d4bb115e2c60d8b1237349fb9055d3a))

Исправления: - Устранена ошибка 'next_run_time' в scheduler.py (совместимость с новой версией
  APScheduler) - Добавлен пропущенный импорт asyncio в core.py - Исправлен асинхронный запуск бота в
  main.py и run.py - Обновлён config.yml.example (enable_log_monitoring: true по умолчанию) -
  Добавлена секция notifications в пример конфига

Изменения обеспечивают: - Корректную работу планировщика задач - Автоматическую отправку ежедневных
  отчётов - Стабильный запуск через systemd

- Убран дублирующий эмодзи в заголовке ежедневного отчёта
  ([`6031fd4`](https://github.com/semisdu/monitoring-bot/commit/6031fd414f42c3b46046504df1a819ab695ca676))

- **bot**: Fix donate callback, commit translation cache reset, localize alerts and site warnings
  ([`69c694d`](https://github.com/semisdu/monitoring-bot/commit/69c694d6a0581ac4d629cdd7e39795bc184730d8))

- **deploy**: Escape inner quotes in sqlite cache clear command
  ([`7f38d34`](https://github.com/semisdu/monitoring-bot/commit/7f38d34d2bd6b183a9fde952fc83677e1f0238a6))

- **donate**: Restore donate.py with New Year tree
  ([`2caf362`](https://github.com/semisdu/monitoring-bot/commit/2caf3621f79133eb6c10340deae3d1c94831e234))

- **i18n**: Improve uk/ru source detection in translator and clean sites footer
  ([`0ecc55e`](https://github.com/semisdu/monitoring-bot/commit/0ecc55e8a47253e0546fdf89ce8b3863babca8d5))

- **i18n**: Restore color_button import for language menu, fix language labels, translate site names
  ([`845febc`](https://github.com/semisdu/monitoring-bot/commit/845febca3379f813920379c8ec0ac34b46716f4f))

### Chores

- Anonymize hostnames, usernames, and paths for public repo
  ([`19fbb3f`](https://github.com/semisdu/monitoring-bot/commit/19fbb3f38e6667bbd7b4f3ab55d7f4694045d76e))

- Ignore daily report flag file
  ([`79c9ff3`](https://github.com/semisdu/monitoring-bot/commit/79c9ff35be586f2e213b831f1070da4bc887fcd1))

- Move backup files out of the tree
  ([`f730566`](https://github.com/semisdu/monitoring-bot/commit/f730566e3136d86b917058b9342e10dd69908102))

- Remove attic/ from gitignore
  ([`b719bca`](https://github.com/semisdu/monitoring-bot/commit/b719bca9ae850b34e1abdf6f1768797cb87bacf4))

- Remove dead modules (handlers.py, container_monitor, log_monitor)
  ([`fd92ffe`](https://github.com/semisdu/monitoring-bot/commit/fd92ffe7ca50e6e2fcb02c3bce92ebccc6c7b171))

- Remove unused .env.example, clean requirements, close ssh pool on exit
  ([`e4ed82c`](https://github.com/semisdu/monitoring-bot/commit/e4ed82ce4bc958bd44f414c1fc4d6eef2adfcc24))

- Remove unused files, empty dirs, and update .gitignore
  ([`bc34954`](https://github.com/semisdu/monitoring-bot/commit/bc349544ae18eaa39535eb1f4468701c9402ab49))

- Обновлены минимальные версии зависимостей
  ([`c2c72b4`](https://github.com/semisdu/monitoring-bot/commit/c2c72b4a3a86b558921322bb517d82d7dec337fa))

- Удалён мусор из репозитория (отчёты, скрипты, бэкапы, артефакты)
  ([`6330450`](https://github.com/semisdu/monitoring-bot/commit/633045084fa7e3030b1acd468e5f1b2a2b9a706e))

### Documentation

- Add container names explanation to README
  ([`a5ad65e`](https://github.com/semisdu/monitoring-bot/commit/a5ad65ea6e0b2ece6d93421ea3782ab1accb1c53))

- Added section about where container names come from in /docker command - Explained that names must
  match real container names on servers - Added docker ps command to check real names

- Add structured project documentation
  ([`d5fc171`](https://github.com/semisdu/monitoring-bot/commit/d5fc171c058b669844ef9c3419362cee18aa6ce8))

- Improve SSH security instructions
  ([`7eb6943`](https://github.com/semisdu/monitoring-bot/commit/7eb6943084c6339ad77af0366d29c8d2fcaabffb))

- Move SSH keys from /home/ to /opt/monitoring-bot/keys - Use generic key names (YOUR_KEY_NAME)
  instead of hardcoded examples - Add proper permission instructions (600/644) - Keep descriptions
  in Russian, paths in English

- Logrotate
  ([`ffce69f`](https://github.com/semisdu/monitoring-bot/commit/ffce69fcb88cfad0290e2043122878ee0db190d3))

- Remove obsolete .env references from README
  ([`d66e94e`](https://github.com/semisdu/monitoring-bot/commit/d66e94eab47ac83a23fee68bbeb3d3073ae47d16))

- Исправлены названия языков и добавлен раздел о цветных кнопках
  ([`a6c247d`](https://github.com/semisdu/monitoring-bot/commit/a6c247da982c952dfe3e160ef154631b700b4f4a))

- Исправлены названия языков (🇷🇺 Русский, 🇺🇦 Українська, 🇬🇧 English) - Добавлен раздел '🎨 Цветные
  кнопки в Telegram' - Описаны цветовые стили: синий, зелёный, красный

- Обновлена документация без маркеров кода
  ([`0a27826`](https://github.com/semisdu/monitoring-bot/commit/0a27826b2525ec8be4b5823823eac742fd3799ed))

- Обновлён пример конфигурации с поддержкой PBS datastore и улучшенными интервалами
  ([`43d4594`](https://github.com/semisdu/monitoring-bot/commit/43d4594f27a08cf4085adaef9f1ed342643b90a2))

### Features

- Add self-update button in Telegram
  ([`fe24f99`](https://github.com/semisdu/monitoring-bot/commit/fe24f9986c47e142b8ccfc642c74c5dc3626f13f))

- Container log monitoring with i18n
  ([`f818afd`](https://github.com/semisdu/monitoring-bot/commit/f818afdee4638177a172a09589197830cd1010cc))

- Added container_log_monitoring section to config - Moved container log icons to language files -
  Fixed pve/pbs hardcoded values - Added container log check to scheduler - Updated all language
  files with new keys

- Ssh пул с кешированием, health check, тесты
  ([`49078c4`](https://github.com/semisdu/monitoring-bot/commit/49078c4ae72f417e96e726cc79c45d72c9ab8e11))

- Добавлен дублёр для проверки пропущенного ежедневного отчёта (8:05)
  ([`513a904`](https://github.com/semisdu/monitoring-bot/commit/513a904c2039f73c5257f28b1b697709b59a3004))

- Добавлен пул SSH соединений (начало)
  ([`71112b5`](https://github.com/semisdu/monitoring-bot/commit/71112b554dc8577adb0104b53e5995dde1ba0674))

- Добавлены цветные кнопки во все разделы
  ([`1f779be`](https://github.com/semisdu/monitoring-bot/commit/1f779be32319db280ac536c0b710bfb09179a036))

- Синие (primary) - основные действия и навигация - Зелёные (success) - проверка всех, отчёты,
  статистика - Красные (danger) - алерты, очистка, перезапуск, опасные действия - Кнопки 'Назад'
  теперь синие во всех разделах - Меню выбора языка с цветными кнопками - Подтверждение очистки с
  красной кнопкой 'Да'

- Полная доработка системы ошибок, отчётов и мультиязычности
  ([`e56c389`](https://github.com/semisdu/monitoring-bot/commit/e56c3896aa464049e81223859bbebe7f7cb19f3b))

- Проверка пропущенного отчёта при старте бота
  ([`65554c7`](https://github.com/semisdu/monitoring-bot/commit/65554c74cf099a30ac66221952e2266ae6daff26))

- Структурированные логи в JSON формате
  ([`3679499`](https://github.com/semisdu/monitoring-bot/commit/3679499f8711f5d684946d69bf99766933e9993f))

- Улучшение стабильности бота
  ([`dc3ba15`](https://github.com/semisdu/monitoring-bot/commit/dc3ba15c89541a0b4a9d1dffea8769f9da97b8e7))

- Алерты теперь хранятся в БД (вместо памяти) - Добавлены методы resolve_alert, resolve_all_alerts,
  get_alert_by_id - Обработка ошибок в планировщике с retry (2 попытки) и уведомлениями - Rate
  limiting: 10 запросов/мин, бан на 5 минут - Защита от спама в уведомлениях (не более 3 за 5 минут)

- **ci**: Configure automated semantic versioning on push
  ([`9f3c8f2`](https://github.com/semisdu/monitoring-bot/commit/9f3c8f2b8668696bba4425c9f8158e975f542fd4))

- **config**: Extract entities dictionary and log patterns into modular YAML files
  ([`58eeeb1`](https://github.com/semisdu/monitoring-bot/commit/58eeeb1b83c4822ec58c26e9d76ee7d023e7d62c))

- **deploy**: Check for new git commits before rebuilding container
  ([`eeb9a90`](https://github.com/semisdu/monitoring-bot/commit/eeb9a90697f38ffbd581baf59ee535597987df76))

- **deploy**: Edit update message with back button after container restart
  ([`a725b13`](https://github.com/semisdu/monitoring-bot/commit/a725b13dafef6933afaed97d242b9e8fad3a542e))

- **docker**: Add Dockerfile, docker-compose.yml, and deployment docs
  ([`42cc77d`](https://github.com/semisdu/monitoring-bot/commit/42cc77d05c406428545e89904cd6b37780ca9a0d))

- **docker**: Move update button to docker menu with i18n and green style
  ([`55fcb07`](https://github.com/semisdu/monitoring-bot/commit/55fcb07ee3aefe5c5f4b59e5b015c96d0ffd39e7))

- **i18n**: Add cached auto-translation for entity names across all menus
  ([`6ae68f4`](https://github.com/semisdu/monitoring-bot/commit/6ae68f4d1b9411cd611f97b0f46d672de625a8c7))

- **i18n**: Add zero-dependency stdlib auto-translator with SQLite and memory cache
  ([`e19772e`](https://github.com/semisdu/monitoring-bot/commit/e19772e82a6783a4e1faa2850773bc715c2d5789))

- **i18n**: Localize self-update flow into ru, uk, en
  ([`be43afd`](https://github.com/semisdu/monitoring-bot/commit/be43afd91d1fbf1ccb5f87e24c5b45cb19b0e056))

### Performance Improvements

- **bot**: Offload blocking SSH checks to threads and clean translation cache on post-update start
  ([`16e6009`](https://github.com/semisdu/monitoring-bot/commit/16e6009b39ee6fb633cf21857b0871bb57160247))

- **i18n**: Add in-memory translation cache, fix language names and deploy quoting
  ([`9ed62fe`](https://github.com/semisdu/monitoring-bot/commit/9ed62fee0b4009b433894dc07bdfc6fc07052ec2))

### Refactoring

- Remove legacy config/languages.py and switch to bot.language
  ([`61d0231`](https://github.com/semisdu/monitoring-bot/commit/61d02310304c10e607c6f0533445b936211a612e))
