# Telegram AI Chat Bot

[![English](https://img.shields.io/badge/English-EN-1f6feb?style=for-the-badge)](README.md) [![فارسی](https://img.shields.io/badge/فارسی-FA-00a86b?style=for-the-badge)](README.fa.md) [![Русский](https://img.shields.io/badge/Русский-RU-dc3545?style=for-the-badge)](README.ru.md)

## Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Run](#run)
- [Model and cost](#model-and-cost)
- [Project layout](#project-layout)
- [Tests](#tests)
- [Notes](#notes)


A small Persian-friendly Telegram chatbot that sends text prompts to the OpenRouter Chat Completions API.

## Features

- Telegram bot built with `pyTelegramBotAPI`
- OpenRouter integration isolated in its own client module
- Secrets loaded from environment variables (never hard-code tokens)
- Safe user-facing errors; provider error payloads and credentials are not echoed
- Request timeout, per-chat cooldown, and response splitting for Telegram's message limit
- Unit tests and GitHub Actions workflow

## Requirements

- Python 3.10+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- An OpenRouter API key from [OpenRouter](https://openrouter.ai/keys)

## Installation

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
$env:BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
$env:OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY"
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
export OPENROUTER_API_KEY="YOUR_OPENROUTER_API_KEY"
```

Do not paste real keys into source files, commit them, or share them in screenshots. If a key was ever committed or exposed, revoke it and create a replacement.

## Run

```bash
python bot.py
```

Send `/start` to the bot, then send a text message.

## Model and cost

The default model setting is `openrouter/free`, which routes to eligible free models when available. Free model availability, rate limits, context windows, and provider uptime can change. If you choose a paid model by setting `OPENROUTER_MODEL`, requests may incur charges on your OpenRouter account; check the model's current pricing before using it.

Optional environment variables:

- `OPENROUTER_MODEL`: model slug (default: `openrouter/free`)
- `OPENROUTER_MAX_TOKENS`: maximum generated tokens (default: `1200`)

## Project layout

```text
.
├── ai_client.py
├── bot.py
├── config.py
├── message_utils.py
├── requirements.txt
├── tests/
│   ├── test_ai_client.py
│   └── test_message_utils.py
└── .github/workflows/tests.yml
```

## Tests

```bash
python -m unittest discover -s tests -v
```

The unit tests mock the external API. They do not require Telegram credentials or spend API credits.

## Notes

- `telebot` is provided by the third-party package `pyTelegramBotAPI`; it is not part of Python's standard library.
- This is a starter bot, not a production deployment. For public use, consider persistent conversation history, stronger user-level quotas, monitoring, and deployment under a process manager.
