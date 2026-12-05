"""Utilities for Telegram message size limits."""


def split_message(text: str, max_length: int = 4000) -> list[str]:
    """Split text into Telegram-safe chunks while preserving every character."""
    if max_length < 1:
        raise ValueError("max_length must be positive")
    if not text:
        return [""]

    chunks = []
    start = 0
    while len(text) - start > max_length:
        end = start + max_length
        newline = text.rfind("\n", start, end + 1)
        space = text.rfind(" ", start, end + 1)

        # Prefer a natural boundary, but avoid tiny chunks when possible.
        boundary = max(newline, space)
        if boundary > start + max_length // 2:
            end = boundary + 1

        chunks.append(text[start:end])
        start = end

    if start < len(text):
        chunks.append(text[start:])
    return chunks
