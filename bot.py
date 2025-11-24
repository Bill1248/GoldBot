import yfinance as yf
from telegram import Bot
import asyncio
from datetime import datetime

TOKEN = "8565338318:AAFb6KB_VEgFMap8JRy18XXH0yZeoIb7N9g"   # ← оставь свой

# ВСТАВЬ СЮДА СВОЙ ID ИЗ @userinfobot
CHAT_ID = 615802735   # ← ЭТОТ НОМЕР ТЫ ТОЛЬКО ЧТО ПОЛУЧИЛ

async def send_daily_signal():
    bot = Bot(token=TOKEN)
    
    price = yf.Ticker("GC=F").history(period="1d")["Close"].iloc[-1]
    price = round(price, 2)
    
    # Можно вставить любой из твоих прогнозов (пример с текущей ценой)
    if price > 2650:
        signal = "ПОКУПАТЬ"
        emoji = "Up"
    elif price < 2630:
        signal = "ПРОДАВАТЬ"
        emoji = "Down"
    else:
        signal = "ДЕРЖАТЬ"
        emoji = "Pause"

    text = f"""
ЗОЛОТО — ежедневный сигнал

Текущая цена: *{price} USD*
Сигнал: *{signal}* {emoji}

Дата: {datetime.now().strftime("%d.%m.%Y %H:%M")} (Кишинёв)
    """.strip()

    await bot.send_message(chat_id=CHAT_ID, text=text, parse_mode='Markdown')

if __name__ == "__main__":
    asyncio.run(send_daily_signal())

