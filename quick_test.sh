#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🚀 Быстрая проверка Monitoring Bot"
echo "===================================="

echo "1. Проверяем systemd сервис..."
if systemctl is-active --quiet monitoring-bot-refactored; then
    echo "   ✅ Сервис активен"
else
    echo "   ❌ Сервис не активен"
fi

echo "2. Проверяем SSH ключ..."
SSH_KEY="$HOME/.ssh/id_ed25519_monitoring"
if [ -f "$SSH_KEY" ]; then
    echo "   ✅ SSH ключ найден"
    echo "   👉 Разрешения: $(stat -c "%a" "$SSH_KEY")"
else
    echo "   ❌ SSH ключ не найден ($SSH_KEY)"
fi

echo "3. Проверяем конфигурацию..."
if [ -f "$SCRIPT_DIR/config/config.yml" ]; then
    echo "   ✅ Конфигурационный файл config.yml найден"
else
    echo "   ❌ Конфигурационный файл config.yml не найден"
fi

echo "4. Проверяем логи..."
if [ -f "$SCRIPT_DIR/logs/bot.log" ]; then
    echo "   ✅ Логи найдены"
    LOG_SIZE=$(du -h "$SCRIPT_DIR/logs/bot.log" | cut -f1)
    echo "   👉 Размер логов: $LOG_SIZE"
else
    echo "   ❌ Логи не найдены"
fi

echo "5. Проверяем окружение..."
VENV_PYTHON=$("$SCRIPT_DIR/venv/bin/python" --version 2>&1)
echo "   👉 $VENV_PYTHON"
echo "===================================="
