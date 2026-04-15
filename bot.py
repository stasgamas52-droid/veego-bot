import asyncio
import json
import os
from aiogram import Bot, Dispatcher, types
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

# Берем настройки из переменных окружения
BOT_TOKEN = os.getenv('BOT_TOKEN')
APP_URL = os.getenv('APP_URL')
ADMIN_ID = int(os.getenv('ADMIN_ID', '0'))

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton(text="🚀 Открыть VeeGo VPN", web_app=WebAppInfo(url=APP_URL)))
    await message.answer("🔥 Добро пожаловать в VeeGo VPN! Нажми на кнопку:", reply_markup=keyboard)

@dp.message_handler(content_types=['web_app_data'])
async def handle_data(message: types.Message):
    user_id = message.from_user.id
    data = json.loads(message.web_app_data.data)
    
    if data.get('action') == 'buy_subscription':
        await message.answer(
            f"✅ Заказ {data['name']} на {data['price']} ₽ принят!\n"
            f"⭐ Начислено {data['bonus']} бонусов!\n\n"
            f"💬 Для оплаты напишите @VeeGoSupport"
        )
        
        # Уведомление админу
        if ADMIN_ID:
            await bot.send_message(
                ADMIN_ID,
                f"🛒 НОВЫЙ ЗАКАЗ!\n"
                f"👤 @{message.from_user.username}\n"
                f"📦 {data['name']}\n"
                f"💰 {data['price']} ₽"
            )

async def main():
    await dp.start_polling()

if __name__ == '__main__':
    asyncio.run(main())