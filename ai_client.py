"""Small OpenRouter Chat Completions client."""
import logging

import requests

logger = logging.getLogger(__name__)


class OpenRouterError(Exception):
    """A safe, user-displayable error from the AI service."""


class OpenRouterClient:
    def __init__(
        self,
        api_key: str,
        model: str = "openrouter/auto",
        api_url: str = "https://openrouter.ai/api/v1/chat/completions",
        timeout=(10, 60),
        max_tokens: int = 1200,
        session=None,
    ):
        if not api_key:
            raise ValueError("OpenRouter API key is required.")
        self.api_key = api_key
        self.model = model
        self.api_url = api_url
        self.timeout = timeout
        self.max_tokens = max_tokens
        self.session = session or requests.Session()

    def ask(self, prompt: str) -> str:
        if not isinstance(prompt, str) or not prompt.strip():
            raise OpenRouterError("پیام خالی است. لطفاً یک متن ارسال کن.")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt.strip()}],
            "max_tokens": self.max_tokens,
        }

        try:
            response = self.session.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=self.timeout,
            )
            response.raise_for_status()
            data = response.json()
        except requests.Timeout as exc:
            logger.warning("OpenRouter request timed out.")
            raise OpenRouterError(
                "پاسخ‌گویی هوش مصنوعی بیش از حد طول کشید. دوباره تلاش کن."
            ) from exc
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            logger.warning("OpenRouter returned HTTP status %s.", status)
            if status == 401:
                message = "کلید OpenRouter معتبر نیست. تنظیمات ربات را بررسی کن."
            elif status == 402:
                message = "اعتبار یا سقف مصرف حساب OpenRouter کافی نیست."
            elif status == 429:
                message = "محدودیت درخواست اعمال شده است. کمی بعد دوباره تلاش کن."
            elif status in (502, 503, 504):
                message = "سرویس هوش مصنوعی موقتاً در دسترس نیست. بعداً تلاش کن."
            else:
                message = "ارتباط با سرویس هوش مصنوعی ناموفق بود."
            raise OpenRouterError(message) from exc
        except requests.RequestException as exc:
            logger.warning("OpenRouter network error: %s", type(exc).__name__)
            raise OpenRouterError(
                "ارتباط اینترنتی با سرویس هوش مصنوعی برقرار نشد."
            ) from exc
        except ValueError as exc:
            logger.warning("OpenRouter returned invalid JSON.")
            raise OpenRouterError(
                "پاسخ سرویس هوش مصنوعی قابل پردازش نبود."
            ) from exc

        if not isinstance(data, dict):
            raise OpenRouterError("پاسخ نامعتبر از سرویس هوش مصنوعی دریافت شد.")

        if data.get("error"):
            # Never send raw provider payloads or credentials to Telegram.
            logger.warning("OpenRouter response contained an API error.")
            raise OpenRouterError("سرویس هوش مصنوعی نتوانست پاسخ تولید کند.")

        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            logger.warning("OpenRouter response did not contain a completion.")
            raise OpenRouterError("پاسخ معتبری از هوش مصنوعی دریافت نشد.") from exc

        if isinstance(content, str) and content.strip():
            return content.strip()

        raise OpenRouterError("هوش مصنوعی پاسخ متنی تولید نکرد.")
