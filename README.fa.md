# ربات گفت‌وگوی هوش مصنوعی تلگرام

[![English](https://img.shields.io/badge/English-EN-1f6feb?style=for-the-badge)](README.md) [![فارسی](https://img.shields.io/badge/فارسی-FA-00a86b?style=for-the-badge)](README.fa.md) [![Русский](https://img.shields.io/badge/Русский-RU-dc3545?style=for-the-badge)](README.ru.md)

## فهرست مطالب

- [قابلیت‌ها](#قابلیت‌ها)
- [پیش‌نیازها](#پیش‌نیازها)
- [نصب](#نصب)
- [اجرا](#اجرا)
- [مدل و هزینه](#مدل-و-هزینه)
- [ساختار پروژه](#ساختار-پروژه)
- [اجرای تست‌ها](#اجرای-تست‌ها)
- [نکات](#نکات)

یک ربات تلگرام ساده و سازگار با زبان فارسی که پیام‌های متنی کاربران را از طریق API گفت‌وگوی OpenRouter به مدل‌های هوش مصنوعی ارسال می‌کند.

## قابلیت‌ها

- ربات تلگرام ساخته‌شده با کتابخانه `pyTelegramBotAPI`
- اتصال به OpenRouter در ماژول مستقل
- بارگذاری کلیدها و اطلاعات محرمانه از متغیرهای محیطی (بدون قراردادن توکن در کد)
- مدیریت امن خطاهای قابل‌نمایش به کاربر؛ بدون افشای جزئیات خطای ارائه‌دهنده یا اطلاعات محرمانه
- محدودیت زمان انتظار درخواست، فاصله زمانی بین درخواست‌های هر گفتگو و تقسیم پاسخ‌های طولانی متناسب با محدودیت تلگرام
- تست‌های واحد و گردش‌کار خودکار GitHub Actions

## پیش‌نیازها

- Python نسخه 3.10 یا بالاتر
- توکن ربات تلگرام از [@BotFather](https://t.me/BotFather)
- کلید API از [OpenRouter](https://openrouter.ai/keys)

## نصب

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

کلیدهای واقعی را در فایل‌های کد قرار ندهید، در Git commit نکنید و در تصویرها یا اسکرین‌شات‌ها به اشتراک نگذارید. اگر کلیدی قبلاً منتشر یا افشا شده است، آن را باطل کنید و کلید جدید بسازید.

## اجرا

```bash
python bot.py
```

در تلگرام دستور `/start` را برای ربات بفرستید و سپس یک پیام متنی ارسال کنید.

## مدل و هزینه

تنظیم پیش‌فرض مدل `openrouter/free` است که در صورت وجود، درخواست را به مدل‌های رایگان واجد شرایط هدایت می‌کند. دسترس‌پذیری مدل‌های رایگان، محدودیت نرخ درخواست، پنجره زمینه و پایداری ارائه‌دهندگان ممکن است تغییر کند. اگر با تنظیم `OPENROUTER_MODEL` یک مدل پولی انتخاب کنید، ممکن است هزینه‌ای به حساب OpenRouter شما تعلق بگیرد؛ پیش از استفاده، قیمت فعلی مدل را بررسی کنید.

متغیرهای محیطی اختیاری:

- `OPENROUTER_MODEL`: شناسه مدل (پیش‌فرض: `openrouter/free`)
- `OPENROUTER_MAX_TOKENS`: حداکثر تعداد توکن‌های تولیدشده (پیش‌فرض: `1200`)

## ساختار پروژه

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

## اجرای تست‌ها

```bash
python -m unittest discover -s tests -v
```

تست‌های واحد، API خارجی را شبیه‌سازی می‌کنند؛ بنابراین برای اجرای آن‌ها به اطلاعات ورود تلگرام نیازی نیست و اعتبار API مصرف نمی‌شود.

## نکات

- کتابخانه `telebot` از بسته شخص ثالث `pyTelegramBotAPI` ارائه می‌شود و بخشی از کتابخانه استاندارد Python نیست.
- این پروژه یک ربات پایه برای شروع است، نه یک استقرار آماده محیط عملیاتی. برای استفاده عمومی، افزودن تاریخچه پایدار گفتگو، سهمیه‌بندی دقیق‌تر برای هر کاربر، مانیتورینگ و اجرا زیر نظر یک process manager را در نظر بگیرید.
