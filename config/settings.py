#!/usr/bin/env python3
"""
Основные настройки Monitoring Bot v1.0
Все данные перенесены в YAML конфиг
Этот файл только для обратной совместимости и вспомогательных функций
"""

import os
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List, Optional
from logging.handlers import RotatingFileHandler

from .loader import (
    load_config,
    get_telegram_token,
    get_admin_chat_id,
    get_server_config,
    get_all_servers as loader_get_all_servers,
    get_servers_by_type,
    get_server_ids_by_type,
    get_application_server_ids,
    get_infrastructure_server_ids,
    get_docker_server_ids,
    get_pve_server_ids,
    get_pbs_server_ids,
    get_virtual_machines as loader_get_virtual_machines,
    get_backup_jobs,
    get_sites,
    get_schedule,
    get_alert_config,
    get_logging_config,
    get_features,
    get_log_monitoring_config,
    get_full_ssh_key_path
)

# ==================== ПУТИ ====================
BASE_DIR: Path = Path(__file__).parent.parent
LOG_DIR: Path = BASE_DIR / "logs"
DB_DIR: Path = BASE_DIR / "database"

# ==================== TELEGRAM ====================
TELEGRAM_TOKEN = get_telegram_token()
ADMIN_CHAT_ID = get_admin_chat_id()

# ==================== СЕРВЕРЫ ====================
# Для обратной совместимости - преобразуем список из YAML в словарь
SERVERS: Dict[str, Dict[str, Any]] = {}
for server in loader_get_all_servers():
    server_id = server.get('id')
    if server_id:
        # Конвертируем в формат старого словаря
        SERVERS[server_id] = server
        # Добавляем ssh_key_path для обратной совместимости
        if server.get('ssh_key'):
            SERVERS[server_id]['ssh_key_path'] = get_full_ssh_key_path(server['ssh_key'])

# ==================== ВИРТУАЛЬНЫЕ МАШИНЫ ====================
VIRTUAL_MACHINES = loader_get_virtual_machines()

# ==================== PBS БЭКАПЫ ====================
BACKUP_JOBS = get_backup_jobs()

# ==================== DOCKER КОНТЕЙНЕРЫ ====================
# Конвертируем из структуры servers в старый формат DOCKER_CONFIG
DOCKER_CONFIG: Dict[str, Dict[str, Any]] = {}
docker_servers = get_docker_server_ids()
for server_id in docker_servers:
    server = get_server_config(server_id)
    if server and server.get('containers'):
        DOCKER_CONFIG[server_id] = {
            "enabled": True,
            "containers": server.get('containers', [])
        }

# ==================== САЙТЫ ====================
SITES = get_sites()

# ==================== МОНИТОРИНГ ЛОГОВ ====================
LOG_MONITORING = get_log_monitoring_config()

# ==================== ALERTING ====================
ALERT_CONFIG = get_alert_config()

# ==================== РАСПИСАНИЕ ====================
SCHEDULE = get_schedule()

# ==================== ЛОГИРОВАНИЕ ====================
LOGGING = get_logging_config()
# Добавляем путь к файлу логов
LOGGING['file'] = str(LOG_DIR / "bot.log")

# ==================== ФУНКЦИОНАЛ ====================
FEATURES = get_features()


# ==================== JSON ФОРМАТТЕР ДЛЯ ЛОГОВ ====================
class JSONFormatter(logging.Formatter):
    """Форматтер для JSON логов"""

    def format(self, record: logging.LogRecord) -> str:
        """Форматировать запись лога в JSON"""
        log_data = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
            "message": record.getMessage(),
            "process": record.process,
            "thread": record.thread
        }

        # Добавляем исключение, если есть
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        # Добавляем дополнительные поля из record
        extra_fields = ['server_id', 'user_id', 'command', 'duration_ms', 'status_code', 'response_time']
        for field in extra_fields:
            if hasattr(record, field):
                log_data[field] = getattr(record, field)

        return json.dumps(log_data, ensure_ascii=False)


# ==================== НАСТРОЙКА ЛОГИРОВАНИЯ С РОТАЦИЕЙ ====================
def setup_logging(json_format: bool = False):
    """
    Настройка логирования с ротацией.

    Args:
        json_format: Использовать JSON формат для логов
    """
    # Создаём директорию для логов
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    # Выбираем форматтер
    if json_format:
        formatter = JSONFormatter()
    else:
        formatter = logging.Formatter(LOGGING.get("format", "%(asctime)s - %(name)s - %(levelname)s - %(message)s"))

    # Файловый обработчик с ротацией
    max_bytes = LOGGING.get("max_bytes", 10 * 1024 * 1024)
    backup_count = LOGGING.get("backup_count", 5)

    file_handler = RotatingFileHandler(
        LOG_DIR / "bot.log",
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding='utf-8'
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(getattr(logging, LOGGING.get("level", "INFO")))

    # Консольный обработчик
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.WARNING)

    # Настройка корневого логгера
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, LOGGING.get("level", "INFO")))
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

    return root_logger


# ==================== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ====================
# Все функции теперь просто перенаправляют в loader

def get_server_info(server_id: str) -> Optional[Dict[str, Any]]:
    """Получить информацию о сервере по ID"""
    server = get_server_config(server_id)
    if server:
        # Добавляем ssh_key_path для обратной совместимости
        if server.get('ssh_key') and 'ssh_key_path' not in server:
            server['ssh_key_path'] = get_full_ssh_key_path(server['ssh_key'])
    return server

def get_ssh_command(server_id: str) -> Optional[str]:
    """Сгенерировать SSH команду (для обратной совместимости)"""
    server = get_server_info(server_id)
    if not server:
        return None

    host = server.get("host") or server.get("ip")
    user = server.get("user", "semis")
    port = server.get("port", 22)
    key_path = server.get("ssh_key_path")

    if not host or not user:
        return None

    cmd = f"ssh -p {port} {user}@{host}"
    if key_path and os.path.exists(key_path):
        cmd = f"ssh -p {port} -i {key_path} {user}@{host}"

    return cmd

def get_all_servers() -> List[str]:
    """Получить список всех серверов"""
    return loader_get_all_servers()

def get_infrastructure_servers() -> List[str]:
    """Получить инфраструктурные серверы (PVE, PBS)"""
    return get_infrastructure_server_ids()

def get_application_servers() -> List[str]:
    """Получить серверы приложений"""
    return get_application_server_ids()

def get_virtual_machines() -> List[str]:
    """Получить виртуальные машины (серверы приложений)"""
    return get_application_server_ids()

def get_docker_servers() -> List[str]:
    """Получить серверы с Docker"""
    return get_docker_server_ids()

def get_pve_servers() -> List[str]:
    """Получить серверы Proxmox VE"""
    return get_pve_server_ids()

def get_pbs_servers() -> List[str]:
    """Получить серверы Proxmox Backup Server"""
    return get_pbs_server_ids()

# Для обратной совместимости - можно будет удалить после полного перехода на loader
__all__ = [
    'BASE_DIR', 'LOG_DIR', 'DB_DIR',
    'TELEGRAM_TOKEN', 'ADMIN_CHAT_ID',
    'SERVERS', 'VIRTUAL_MACHINES', 'BACKUP_JOBS',
    'DOCKER_CONFIG', 'SITES', 'LOG_MONITORING',
    'ALERT_CONFIG', 'SCHEDULE', 'LOGGING', 'FEATURES',
    'get_server_info', 'get_ssh_command',
    'get_all_servers', 'get_infrastructure_servers',
    'get_application_servers', 'get_virtual_machines',
    'get_docker_servers', 'get_pve_servers', 'get_pbs_servers',
    'setup_logging', 'JSONFormatter'
]
