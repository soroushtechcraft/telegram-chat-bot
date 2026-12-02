import telebot
import requests

BOT_TOKEN = ""
OPENROUTER_KEY = ""

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda m: True)
def chat(message):
    try:
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {OPENROUTER_KEY}"},
            json={
                "model": "google/gemma-4-26b-a4b-it:free",
                "messages": [{"role": "user", "content": message.text}]
            },
            timeout=30
        )
        data = r.json()
        if "choices" in data:
            answer = data["choices"][0]["message"]["content"]
            bot.reply_to(message, answer)
        else:
            bot.reply_to(message, f"sorry but the server is unavailble: {data}")
    except Exception as e:
        bot.reply_to(message, f"error: {e}")

bot.polling()