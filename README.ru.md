# Telegram AI Chat Bot

[![English](https://img.shields.io/badge/English-EN-1f6feb?style=for-the-badge)](README.md) [![فارسی](https://img.shields.io/badge/فارسی-FA-00a86b?style=for-the-badge)](README.fa.md) [![Русский](https://img.shields.io/badge/Русский-RU-dc3545?style=for-the-badge)](README.ru.md)

## Содержание

- [Возможности](#возможности)
- [Требования](#требования)
- [Установка](#установка)
- [Запуск](#запуск)
- [Модель и стоимость](#модель-и-стоимость)
- [Структура проекта](#структура-проекта)
- [Запуск тестов](#запуск-тестов)
- [Примечания](#примечания)

Простой Telegram-бот с поддержкой персидского языка, который отправляет текстовые запросы пользователей моделям ИИ через API OpenRouter Chat Completions.

## Возможности

- Telegram-бот на библиотеке `pyTelegramBotAPI`
- Интеграция с OpenRouter вынесена в отдельный клиентский модуль
- Секреты загружаются из переменных окружения (токены не хранятся в исходном коде)
- Безопасная обработка пользовательских ошибок: данные об ошибках провайдера и учётные данные не раскрываются
- Тайм-аут запросов, задержка между запросами в одном чате и разбиение длинных ответов с учётом лимита Telegram
- Модульные тесты и workflow GitHub Actions

## Требования

- Python 3.10+
- Токен Telegram-бота от [@BotFather](https://t.me/BotFather)
- API-ключ [OpenRouter](https://openrouter.ai/keys)

## Установка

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

Не вставляйте реальные ключи в исходный код, не добавляйте их в Git и не публикуйте на скриншотах. Если ключ уже был опубликован или раскрыт, отзовите его и создайте новый.

## Запуск

```bash
python bot.py
```

Отправьте боту команду `/start`, а затем обычное текстовое сообщение.

## Модель и стоимость

По умолчанию используется модель `openrouter/free`, которая направляет запросы к доступным бесплатным моделям, если они есть. Доступность бесплатных моделей, лимиты запросов, контекстные окна и стабильность провайдеров могут меняться. Если вы выберете платную модель через параметр `OPENROUTER_MODEL`, с вашего аккаунта OpenRouter может взиматься плата. Перед использованием проверьте актуальную стоимость модели.

Необязательные переменные окружения:

- `OPENROUTER_MODEL`: идентификатор модели (по умолчанию: `openrouter/free`)
- `OPENROUTER_MAX_TOKENS`: максимальное количество генерируемых токенов (по умолчанию: `1200`)

## Структура проекта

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

## Запуск тестов

```bash
python -m unittest discover -s tests -v
```

Модульные тесты имитируют внешний API. Для их запуска не нужны учётные данные Telegram и не расходуются кредиты API.

## Примечания

- Модуль `telebot` предоставляется сторонним пакетом `pyTelegramBotAPI` и не входит в стандартную библиотеку Python.
- Это стартовый проект, а не готовое production-решение. Для публичного использования рекомендуется добавить постоянное хранение истории диалогов, более строгие пользовательские квоты, мониторинг и запуск под управлением менеджера процессов.
