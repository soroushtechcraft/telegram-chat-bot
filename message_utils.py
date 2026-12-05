"""Utilities for Telegram message size limits."""


def split_message(text: str, max_length: int = 4000) -> list[str]:
    """Split text into Telegram-safe chunks without dropping any characters."""
    if max_length < 1:
        raise ValueError("max_length must be positive")
    if not text:
        return [""]

    chunks = []
    remaining = text.strip()

    while len(remaining) > max_length:
        split_at = remaining.rfind("\n", 0, max_length + 1)
        if split_at < max_length // 2:
            split_at = remaining.rfind(" ", 0, max_length + 1)
        if split_at < max_length // 2:
            split_at = max_length

        chunk = remaining[:split_at].strip()
        if chunk:
            chunks.append(chunk)
        remaining = remaining[split_at:].strip()

    if remaining:
        chunks.append(remaining)
    return chunks or [""]
