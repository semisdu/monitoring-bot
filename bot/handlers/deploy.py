import asyncio
import json
import logging
import os
import subprocess
from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from config.loader import load_config, get_admin_chat_id, get_full_ssh_key_path
from bot.language import get_text
from bot.handlers.common import get_user_id, send_or_edit_message
from bot.keyboards import color_button, get_back_button

logger = logging.getLogger(__name__)

def _get_self_update_ssh() -> tuple[list[str], str]:
    cfg = load_config().get("self_update", {})
    host = cfg.get("host", "")
    user = cfg.get("user", "")
    project_dir = cfg.get("project_dir", "/opt/monitoring-bot")
    key_name = cfg.get("ssh_key", "")
    if not host or not user:
        return [], project_dir
    cmd = ["ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=10"]
    if key_name:
        key_path = get_full_ssh_key_path(key_name)
        if key_path:
            cmd.extend(["-i", key_path])
    cmd.append(f"{user}@{host}")
    return cmd, project_dir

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

    ssh_base, project_dir = _get_self_update_ssh()
    if not ssh_base:
        await send_or_edit_message(
            update,
            f"{get_text(user_id, 'common', 'error')}: `self_update` not configured in config.yml",
            reply_markup=get_back_button(get_text, user_id, "docker")
        )
        return

    await send_or_edit_message(update, f"{get_text(user_id, 'common', 'loading')}...")

    try:
        proc = await asyncio.create_subprocess_exec(
            *ssh_base,
            f"cd {project_dir} && git fetch origin main && git rev-list --count HEAD..origin/main",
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
            os.makedirs("database", exist_ok=True)
            msg = update.callback_query.message if update.callback_query else update.message
            if msg:
                with open("database/update_state.json", "w", encoding="utf-8") as f:
                    json.dump({"chat_id": msg.chat_id, "message_id": msg.message_id, "user_id": user_id}, f)
        except Exception as e:
            logger.debug(f"Failed to save update_state: {e}")

        remote_script = (
            f"cd {project_dir} && "
            "git fetch origin main && "
            "git reset --hard origin/main && "
            "docker compose up -d --build"
        )
        subprocess.Popen([
            *ssh_base,
            f"nohup bash -c '{remote_script}' >/tmp/bot_update.log 2>&1 &"
        ])
    except Exception as e:
        logger.error(f"Update error: {e}")
        await send_or_edit_message(
            update,
            f"{get_text(user_id, 'common', 'error')}: `{e}`",
            reply_markup=get_back_button(get_text, user_id, "docker")
        )
