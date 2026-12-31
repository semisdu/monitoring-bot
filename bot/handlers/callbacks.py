#!/usr/bin/env python3
"""
Центральный обработчик callback запросов
Универсальная обработка для всех типов команд
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CommandHandler, CallbackQueryHandler, filters
from bot.handlers.deploy import update_bot_command

from config.loader import (
    get_admin_chat_id,
    get_application_server_ids,
    get_virtual_machine_ids,
    get_all_servers,
    get_docker_server_ids,
    get_server_config
)
from bot.language import language_manager, get_text, get_localized_name, LANGUAGE_NAMES
from checks.servers import get_server_checker

# Импортируем все команды
from .common import get_user_id, send_or_edit_message
from .start import start_command
from .help import help_command
from .status import status_command
from .sites import site_command
from .version import version_command
from .alerts import (
    alerts_command,
    clear_all_alerts,
    resolve_alert_callback,
    show_alert_details
)
from .stats import stats_command
from .logs import logs_command
from .monitor import monitor_status_command, monitor_log_command
from .cleanup import cleanup_command
from .proxmox import pve_status_command, pbs_status_command
from .docker import (
    docker_menu_command,
    docker_check_server,
    docker_check_all,
    docker_restart_server,
    docker_restart_all
)
from .report import (
    report_command,
    report_now,
    show_trends,
    show_active_problems,
    report_test,
    resolve_all_errors,
    resolve_error_callback
)
from bot.keyboards import color_button, get_back_button

logger = logging.getLogger(__name__)


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    admin_id = get_admin_chat_id()
    if admin_id and update.effective_user and int(update.effective_user.id) != int(admin_id):
        if update.callback_query:
            await update.callback_query.answer("⛔ Доступ запрещён", show_alert=True)
        return
    """
    Универсальный обработчик всех callback запросов.
    """
    query = update.callback_query
    await query.answer()

    callback_data = query.data
    user_id = get_user_id(update)

    logger.info(f"Обработан callback: {callback_data} для пользователя {user_id}")

    # ===== МЕНЮ =====
    if callback_data == "menu":
        await start_command(update, context)

    # ===== HELP =====
    elif callback_data == "help":
        await help_command(update, context)

    # ===== САЙТЫ =====
    elif callback_data == "sites":
        await site_command(update, context)

    # ===== СТАТУС =====
    elif callback_data == "status":
        await status_command(update, context)
    elif callback_data == "status_app_servers":
        await show_app_servers_status(update, context)
    elif callback_data == "status_virtual_machines":
        await show_virtual_machines_status(update, context)
    elif callback_data.startswith("check_server_"):
        server_id = callback_data.replace("check_server_", "")
        await check_server_status(update, context, server_id)

    # ===== DOCKER =====
    elif callback_data == "docker":
        await docker_menu_command(update, context)
    elif callback_data == "docker_check_all":
        await docker_check_all(update, context)
    elif callback_data == "docker_restart_all":
        await docker_restart_all(update, context)
    elif callback_data.startswith("docker_check_"):
        server_id = callback_data.replace("docker_check_", "")
        await docker_check_server(update, context, server_id)
    elif callback_data.startswith("docker_restart_"):
        server_id = callback_data.replace("docker_restart_", "")
        await docker_restart_server(update, context, server_id)

    # ===== ЯЗЫК =====
    elif callback_data == "language":
        await show_language_menu(update, context)
    elif callback_data.startswith("set_lang_"):
        lang_code = callback_data.replace("set_lang_", "")
        await set_language(update, context, lang_code)

    # ===== PVE/PBS =====
    elif callback_data == "pve_status":
        await pve_status_command(update, context)
    elif callback_data == "pbs_status":
        await pbs_status_command(update, context)

    # ===== ЛОГИ =====
    elif callback_data == "logs":
        await logs_command(update, context)

    # ===== АЛЕРТЫ =====
    elif callback_data == "alerts":
        await alerts_command(update, context)
    elif callback_data == "alerts_clear_all":
        await clear_all_alerts(update, context)
    elif callback_data.startswith("alert_resolve_"):
        alert_id = int(callback_data.replace("alert_resolve_", ""))
        await resolve_alert_callback(update, context, alert_id)
    elif callback_data.startswith("alert_details_"):
        alert_id = int(callback_data.replace("alert_details_", ""))
        await show_alert_details(update, context, alert_id)

    # ===== СТАТИСТИКА =====
    elif callback_data == "stats":
        await stats_command(update, context)

    # ===== ВЕРСИЯ =====
    elif callback_data == "version":
        await version_command(update, context)

    # ===== DONATE =====
    elif callback_data == "donate":
        from .donate import donate_command
        await donate_command(update, context)
    elif callback_data == "self_update":
        from .deploy import update_bot_command
        await update_bot_command(update, context)
    elif callback_data == "confirm_self_update":
        from .deploy import execute_self_update
        await execute_self_update(update, context)

    # ===== МОНИТОРИНГ =====
    elif callback_data == "monitor_status":
        await monitor_status_command(update, context)
    elif callback_data == "monitor_log":
        await monitor_log_command(update, context)

    # ===== ОТЧЁТЫ И АНАЛИТИКА =====
    elif callback_data == "report":
        from .report import report_command
        await report_command(update, context)
    elif callback_data == "report_now":
        from .report import report_now
        await report_now(update, context)
    elif callback_data == "show_trends":
        from .report import show_trends
        await show_trends(update, context)
    elif callback_data == "show_active_problems":
        from .report import show_active_problems
        await show_active_problems(update, context)
    elif callback_data == "report_test":
        from .report import report_test
        await report_test(update, context)
    elif callback_data == "resolve_all_errors":
        from .report import resolve_all_errors
        await resolve_all_errors(update, context)
    elif callback_data.startswith("resolve_error_"):
        error_id = int(callback_data.replace("resolve_error_", ""))
        from .report import resolve_error_callback
        await resolve_error_callback(update, context, error_id)

    # ===== ОЧИСТКА =====
    elif callback_data == "cleanup":
        await cleanup_command(update, context)

    else:
        logger.warning(f"Неизвестный callback: {callback_data}")


async def show_app_servers_status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать статус всех серверов приложений"""
    user_id = get_user_id(update)
    
    app_servers = get_application_server_ids()
    
    if not app_servers:
        text = f"*{get_text(user_id, 'status', 'title')}:*\n\n"
        text += f"{get_text(user_id, 'common', 'no_servers')}"
        
        reply_markup = get_back_button(get_text, user_id, "menu")
        await send_or_edit_message(update, text, reply_markup=reply_markup)
        return
    
    await status_command(update, context)


async def show_virtual_machines_status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать статус виртуальных машин"""
    user_id = get_user_id(update)
    
    vms = get_virtual_machine_ids()
    
    if not vms:
        text = f"*{get_text(user_id, 'status', 'title')}:*\n\n"
        text += f"{get_text(user_id, 'common', 'no_vms')}"
        
        reply_markup = get_back_button(get_text, user_id, "menu")
        await send_or_edit_message(update, text, reply_markup=reply_markup)
        return
    
    await status_command(update, context)


async def show_language_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать меню выбора языка."""
    user_id = get_user_id(update)

    keyboard = []
    for lang_code, lang_name in LANGUAGE_NAMES.items():
        keyboard.append([
            color_button(
                lang_name,
                f"set_lang_{lang_code}",
                "primary"
            )
        ])

    keyboard.append([
        color_button(
            get_text(user_id, "common", "back"),
            "menu",
            "primary"
        )
    ])

    await send_or_edit_message(
        update,
        get_text(user_id, "language", "select"),
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def set_language(update: Update, context: ContextTypes.DEFAULT_TYPE, lang_code: str) -> None:
    """Установить язык пользователя."""
    user_id = get_user_id(update)
    language_manager.set_user_language(user_id, lang_code)

    reply_markup = get_back_button(get_text, user_id, "menu")
    await send_or_edit_message(
        update,
        f"{get_text(user_id, 'language', 'changed')}",
        reply_markup=reply_markup
    )


async def check_server_status(update: Update, context: ContextTypes.DEFAULT_TYPE, server_id: str) -> None:
    """Проверить статус конкретного сервера."""
    user_id = get_user_id(update)

    await send_or_edit_message(
        update,
        f"{get_text(user_id, 'status', 'checking_server', server=server_id)}..."
    )

    checker = get_server_checker()
    server_config = get_server_config(server_id)

    if not server_config:
        reply_markup = get_back_button(get_text, user_id, "status")
        await send_or_edit_message(
            update,
            f"{get_text(user_id, 'common', 'error')}: {get_text(user_id, 'common', 'no_servers')}",
            reply_markup=reply_markup
        )
        return

    result = checker.check_remote_server(server_id)

    text = f"*{get_localized_name(server_config, user_id, server_id)}*\n\n"

    if result.get('status') == 'online':
        text += f"{get_text(user_id, 'status', 'online')}\n\n"

        if 'cpu' in result:
            cpu = result['cpu'].get('percent', 0)
            text += f"{get_text(user_id, 'status', 'cpu')}: {cpu}%\n"

        if 'memory' in result:
            mem = result['memory'].get('percent', 0)
            text += f"{get_text(user_id, 'status', 'memory')}: {mem}%\n"

        if 'disk' in result:
            disk = result['disk'].get('percent', 0)
            text += f"{get_text(user_id, 'status', 'disk')}: {disk}%\n"
    else:
        text += f"{get_text(user_id, 'status', 'offline')}\n"
        text += f"{get_text(user_id, 'common', 'error')}: {result.get('error', 'Unknown')}"

    reply_markup = get_back_button(get_text, user_id, "status")
    await send_or_edit_message(update, text, reply_markup=reply_markup)


def register_handlers(application):
    """Регистрация всех обработчиков команд и callback'ов."""
    logger.info("Регистрация обработчиков команд...")

    admin_id = get_admin_chat_id()
    admin_filter = filters.User(user_id=int(admin_id)) if admin_id else filters.ALL
    if not admin_id:
        logger.warning("admin_chat_id не задан! Команды бота доступны всем пользователям.")

    application.add_handler(CommandHandler("start", start_command, filters=admin_filter))
    application.add_handler(CommandHandler("help", help_command, filters=admin_filter))
    application.add_handler(CommandHandler("status", status_command, filters=admin_filter))
    application.add_handler(CommandHandler("sites", site_command, filters=admin_filter))
    application.add_handler(CommandHandler("docker", docker_menu_command, filters=admin_filter))
    application.add_handler(CommandHandler("alerts", alerts_command, filters=admin_filter))
    application.add_handler(CommandHandler("stats", stats_command, filters=admin_filter))
    application.add_handler(CommandHandler("logs", logs_command, filters=admin_filter))
    application.add_handler(CommandHandler("version", version_command, filters=admin_filter))
    application.add_handler(CommandHandler("monitor", monitor_status_command, filters=admin_filter))
    application.add_handler(CommandHandler("cleanup", cleanup_command, filters=admin_filter))
    application.add_handler(CommandHandler("pve", pve_status_command, filters=admin_filter))
    application.add_handler(CommandHandler("pbs", pbs_status_command, filters=admin_filter))
    application.add_handler(CommandHandler("report", report_command, filters=admin_filter))
    application.add_handler(CommandHandler("trends", show_trends, filters=admin_filter))
    application.add_handler(CommandHandler("update", update_bot_command, filters=admin_filter))

    application.add_handler(CallbackQueryHandler(callback_handler))

    logger.info("Обработчики команд зарегистрированы")
