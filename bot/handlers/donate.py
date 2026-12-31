#!/usr/bin/env python3
import logging
from telegram import Update
from telegram.ext import ContextTypes

from config.loader import load_config
from bot.language import language_manager, get_text
from bot.handlers.common import get_user_id, send_or_edit_message
from bot.keyboards import get_back_button

logger = logging.getLogger(__name__)

async def donate_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = get_user_id(update)
    lang = language_manager.get_user_language(user_id)
    donate_cfg = load_config().get("donate", {})

    paypal = donate_cfg.get("paypal", "")
    ton = donate_cfg.get("ton", "")
    usdt = donate_cfg.get("usdt_trc20", "")
    btc = donate_cfg.get("btc", "")

    titles = {
        "uk": ("\U0001f384 *\u041f\u0456\u0434\u0442\u0440\u0438\u043c\u0430\u0442\u0438 \u043f\u0440\u043e\u0454\u043a\u0442*", "\u042f\u043a\u0449\u043e \u0431\u043e\u0442 \u0434\u043e\u043f\u043e\u043c\u0430\u0433\u0430\u0454 \u0432\u0430\u043c \u0443 \u0440\u043e\u0431\u043e\u0442\u0456, \u0432\u0438 \u043c\u043e\u0436\u0435\u0442\u0435 \u043f\u043e\u0434\u044f\u043a\u0443\u0432\u0430\u0442\u0438 \u0430\u0432\u0442\u043e\u0440\u0443:", "\U0001f30d *\u041c\u0456\u0436\u043d\u0430\u0440\u043e\u0434\u043d\u0456*", "\U0001f48e *\u041a\u0440\u0438\u043f\u0442\u043e\u0432\u0430\u043b\u044e\u0442\u0430*"),
        "en": ("\U0001f384 *Support the project*", "If the bot helps you in your work, you can thank the author:", "\U0001f30d *International*", "\U0001f48e *Cryptocurrency*"),
        "ru": ("\U0001f384 *\u041f\u043e\u0434\u0434\u0435\u0440\u0436\u0430\u0442\u044c \u043f\u0440\u043e\u0435\u043a\u0442*", "\u0415\u0441\u043b\u0438 \u0431\u043e\u0442 \u043f\u043e\u043c\u043e\u0433\u0430\u0435\u0442 \u0432\u0430\u043c \u0432 \u0440\u0430\u0431\u043e\u0442\u0435, \u0432\u044b \u043c\u043e\u0436\u0435\u0442\u0435 \u043e\u0442\u0431\u043b\u0430\u0433\u043e\u0434\u0430\u0440\u0438\u0442\u044c \u0430\u0432\u0442\u043e\u0440\u0430:", "\U0001f30d *\u041c\u0435\u0436\u0434\u0443\u043d\u0430\u0440\u043e\u0434\u043d\u044b\u0435*", "\U0001f48e *\u041a\u0440\u0438\u043f\u0442\u043e\u0432\u0430\u043b\u044e\u0442\u0430*")
    }
    h_title, h_sub, h_intl, h_crypto = titles.get(lang, titles["ru"])

    lines = [h_title, "", h_sub, ""]
    if paypal:
        lines.extend([h_intl, f"\u2022 PayPal: `{paypal}`", ""])
    if any([ton, usdt, btc]):
        lines.append(h_crypto)
        if ton:
            lines.append(f"\u2022 TON: `{ton}`")
        if usdt:
            lines.append(f"\u2022 USDT (TRC-20): `{usdt}`")
        if btc:
            lines.append(f"\u2022 BTC: `{btc}`")

    reply_markup = get_back_button(get_text, user_id, "menu")
    await send_or_edit_message(update, "\n".join(lines), reply_markup=reply_markup)
