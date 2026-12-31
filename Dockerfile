FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TZ=Europe/Kyiv

WORKDIR /opt/monitoring-bot

# Установка системных утилит (tzdata для корректного времени Cron и openssh-client для отладки)
RUN apt-get update && apt-get install -y --no-install-recommends \
    tzdata \
    openssh-client \
    && rm -rf /var/lib/apt/lists/*

# Установка зависимостей Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование кода проекта
COPY . .

# Создаём директории для volume-монтирования
RUN mkdir -p /opt/monitoring-bot/logs /opt/monitoring-bot/database /opt/monitoring-bot/keys

HEALTHCHECK --interval=60s --timeout=10s --start-period=15s --retries=3 \
    CMD python health_check.py || exit 1

CMD ["python", "run.py"]
