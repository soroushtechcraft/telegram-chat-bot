"""Application configuration loaded from environment variables."""
from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    bot_token: str
    openrouter_api_key: str
    model: str = "openrouter/auto"
    api_url: str = "https://openrouter.ai/api/v1/chat/completions"
    request_timeout: tuple = (10, 60)
    min_message_interval: float = 2.0
    max_tokens: int = 1200


def load_settings() -> Settings:
    """Load settings without hard-coding secrets in the source code."""
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    api_key = (
        os.getenv("OPENROUTER_API_KEY")
        or os.getenv("OPENROUTER_KEY", "")
    ).strip()

    missing = []
    if not bot_token:
        missing.append("BOT_TOKEN")
    if not api_key:
        missing.append("OPENROUTER_API_KEY")

    if missing:
        raise RuntimeError(
            "Missing required environment variable(s): "
            + ", ".join(missing)
            + ". See README.md for setup instructions."
        )

    return Settings(
        bot_token=bot_token,
        openrouter_api_key=api_key,
        model=os.getenv("OPENROUTER_MODEL", "openrouter/auto").strip()
        or "openrouter/auto",
        max_tokens=int(os.getenv("OPENROUTER_MAX_TOKENS", "1200")),
    )
