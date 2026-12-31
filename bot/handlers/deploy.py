import logging
import subprocess
from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from config.loader import get_admin_chat_id
from bot.handlers.common import get_user_id, send_or_edit_message
from bot.keyboards import color_button

logger = logging.getLogger(__name__)


async def update_bot_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = get_user_id(update)
    admin_id = get_admin_chat_id()
    if not admin_id or int(user_id) != int(admin_id):
        return

    text = (
        "*Update Monitoring Bot*\n\n"
        "Steps:\n"
        "1. `git pull` from `main`\n"
        "2. Rebuild Docker image\n"
        "3. Restart container\n\n"
        "Start update now?"
    )
    keyboard = [
        [color_button("Yes, update now", "confirm_self_update", "success")],
        [color_button("Back", "menu", "primary")]
    ]
    await send_or_edit_message(update, text, reply_markup=InlineKeyboardMarkup(keyboard))


async def execute_self_update(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = get_user_id(update)
    admin_id = get_admin_chat_id()
    if not admin_id or int(user_id) != int(admin_id):
        return

    await send_or_edit_message(
        update,
        "*Starting update...*\n"
        "Running `git pull` and rebuilding container. Bot will restart in 15-30 seconds."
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
        await send_or_edit_message(update, f"Error: `{e}`")
