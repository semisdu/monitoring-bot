import asyncio
import logging
import subprocess
from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from config.loader import get_admin_chat_id
from bot.language import get_text
from bot.handlers.common import get_user_id, send_or_edit_message
from bot.keyboards import color_button, get_back_button

logger = logging.getLogger(__name__)

SSH_BASE = [
    "ssh",
    "-o", "StrictHostKeyChecking=no",
    "-o", "ConnectTimeout=10",
    "-i", "/opt/monitoring-bot/keys/id_ed25519_monitoring",
    "semis@192.168.110.68"
]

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

    try:
        proc = await asyncio.create_subprocess_exec(
            *SSH_BASE,
            "cd /opt/monitoring-bot && git fetch origin main && git rev-list --count HEAD..origin/main",
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await proc.communicate()

        if proc.returncode != 0:
            err = stderr.decode().strip() or "SSH/Git error"
            await send_or_edit_message(
                update,
                f"{get_text(user_id, 'common', 'error')}: `{err}`",
                reply_markup=get_back_button(get_text, user_id, "docker")
            )
            return

        commits_behind = int(stdout.decode().strip() or "0")
        if commits_behind == 0:
            await send_or_edit_message(
                update,
                get_text(user_id, "docker", "update_no_changes"),
                reply_markup=get_back_button(get_text, user_id, "docker")
            )
            return

        await send_or_edit_message(
            update,
            get_text(user_id, "docker", "update_started_text")
        )
        try:
            import json as _json, os as _os
            _os.makedirs("database", exist_ok=True)
            msg = update.callback_query.message if update.callback_query else update.message
            if msg:
                with open("database/update_state.json", "w", encoding="utf-8") as _f:
                    _json.dump({"chat_id": msg.chat_id, "message_id": msg.message_id, "user_id": user_id}, _f)
        except Exception as _e:
            logger.debug(f"Failed to save update_state: {_e}")

        remote_script = (
            "cd /opt/monitoring-bot && "
            "git fetch origin main && "
            "git reset --hard origin/main && "
            "sqlite3 database/language.db \x22DELETE FROM name_translations;\x22 2>/dev/null || true && "
            "docker compose up -d --build"
        )
        subprocess.Popen([
            *SSH_BASE,
            f"nohup bash -c '{remote_script}' >/tmp/bot_update.log 2>&1 &"
        ])
    except Exception as e:
        logger.error(f"Update error: {e}")
        await send_or_edit_message(
            update,
            f"{get_text(user_id, 'common', 'error')}: `{e}`",
            reply_markup=get_back_button(get_text, user_id, "docker")
        )
