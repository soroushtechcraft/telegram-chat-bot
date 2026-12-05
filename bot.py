"""Telegram entry point and message handlers."""
import logging
import threading
import time

import telebot

from ai_client import OpenRouterClient, OpenRouterError
from config import load_settings
from message_utils import split_message

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def build_bot(settings):
    """Create the Telegram bot; kept separate to make startup testable."""
    telegram_bot = telebot.TeleBot(settings.bot_token, threaded=True)
    ai = OpenRouterClient(
        api_key=settings.openrouter_api_key,
        model=settings.model,
        api_url=settings.api_url,
        timeout=settings.request_timeout,
        max_tokens=settings.max_tokens,
    )
    last_request_by_chat = {}
    rate_lock = threading.Lock()

    @telegram_bot.message_handler(commands=["start", "help"])
    def send_welcome(message):
        telegram_bot.reply_to(
            message,
            "سلام! 👋\n"
            "من ربات گفت‌وگو با هوش مصنوعی هستم.\n"
            "پیامت را به‌صورت متنی بفرست تا پاسخ بدهم.",
        )

    @telegram_bot.message_handler(content_types=["text"])
    def handle_text(message):
        prompt = (message.text or "").strip()
        if not prompt or prompt.startswith("/"):
            return

        chat_id = message.chat.id
        now = time.monotonic()
        with rate_lock:
            previous = last_request_by_chat.get(chat_id, 0.0)
            if now - previous < settings.min_message_interval:
                telegram_bot.reply_to(
                    message, "لطفاً چند لحظه صبر کن و بعد پیام بعدی را بفرست."
                )
                return
            last_request_by_chat[chat_id] = now

        try:
            answer = ai.ask(prompt)
            chunks = split_message(answer)
            telegram_bot.reply_to(message, chunks[0])
            for chunk in chunks[1:]:
                telegram_bot.send_message(chat_id, chunk)
        except OpenRouterError as exc:
            telegram_bot.reply_to(message, str(exc))
        except Exception:
            logger.exception("Unexpected error while handling a Telegram message.")
            telegram_bot.reply_to(
                message, "یک خطای پیش‌بینی‌نشده رخ داد. لطفاً بعداً دوباره تلاش کن."
            )

    return telegram_bot


def main():
    settings = load_settings()
    telegram_bot = build_bot(settings)
    logger.info("Telegram bot is starting.")
    telegram_bot.infinity_polling(
        skip_pending=True,
        timeout=30,
        long_polling_timeout=30,
    )


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError) as exc:
        logger.error("Startup failed: %s", exc)
        raise SystemExit(1)
