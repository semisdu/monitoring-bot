import logging
import subprocess
from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from config.loader import get_admin_chat_id
from bot.language import get_text
from bot.handlers.common import get_user_id, send_or_edit_message
from bot.keyboards import color_button

logger = logging.getLogger(__name__)


async def update_bot_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = get_user_id(update)
    admin_id = get_admin_chat_id()
    if not admin_id or int(user_id) != int(admin_id):
        return

    text = get_text(user_id, "docker", "update_confirm_text")
    keyboard = [
        [color_button(get_text(user_id, "docker", "update_confirm_btn"), "confirm_self_update", "success")],
        [color_button(get_text(user_id, "common", "back"), "docker", "primary")]
    ]
    await send_or_edit_message(update, text, reply_markup=InlineKeyboardMarkup(keyboard))


async def execute_self_update(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = get_user_id(update)
    admin_id = get_admin_chat_id()
    if not admin_id or int(user_id) != int(admin_id):
        return

    await send_or_edit_message(
        update,
        get_text(user_id, "docker", "update_started_text")
    )

    cmd = [
        "ssh",
        "-o", "StrictHostKeyChecking=no",
        "-i", "/opt/monitoring-bot/keys/id_ed25519_monitoring",
        "semis@192.168.110.68",
        "nohup bash -c 'cd /opt/monitoring-bot && git pull && docker compose up -d --build' >/tmp/bot_update.log 2>&1 &"
    ]

    try:
        subprocess.Popen(cmd)
    except Exception as e:
        logger.error(f"Update error: {e}")
        await send_or_edit_message(update, f"{get_text(user_id, 'common', 'error')}: `{e}`")
