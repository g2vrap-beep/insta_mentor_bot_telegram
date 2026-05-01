#!/usr/bin/env python3
# coding: utf-8
"""
📱 Insta Mentor Bot — тестовый запуск
"""

import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ────────────────────────── CONFIG ─────────────────────────────────
logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# ────────────────────────── HANDLERS ───────────────────────────────
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я Инста Ментор.\n\n"
        "Твой личный Instagram продюсер с 15-летним опытом.\n"
        "Скоро я помогу тебе стать блогером-миллионником. 🚀"
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚙️ Я пока в разработке. Скоро буду готов полностью!"
    )

# ────────────────────────── MAIN ───────────────────────────────────
def main():
    logger.info("Insta Mentor Bot starting...")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    logger.info("Insta Mentor Bot running!")
    app.run_polling()

if __name__ == "__main__":
    main()
