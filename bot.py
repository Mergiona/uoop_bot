import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

# Загружаем токен из файла .env
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Настраиваем логирование, чтобы видеть в консоли, что происходит
logging.basicConfig(level=logging.INFO)

# Инициализируем бота и диспетчер
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# === ОБРАБОТЧИКИ КОМАНД ===

# Команда /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"👋 Привет, {message.from_user.full_name}!\n"
        f"Я бот для заказа обедов.\n"
        f"Для регистрации отправь команду /register"
    )

# Команда /help
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "📋 Доступные команды:\n"
        "/start - Начать работу\n"
        "/register - Зарегистрироваться\n"
        "/menu - Посмотреть меню на завтра\n"
        "/help - Показать эту справку"
    )

# Заглушка для /register (чтобы бот не ругался на неизвестную команду)
@dp.message(Command("register"))
async def cmd_register(message: types.Message):
    await message.answer("⚙️ Регистрация временно не настроена. Введите ваш табельный номер:")

# Обработчик любого текстового сообщения (эхо)
@dp.message()
async def echo_message(message: types.Message):
    await message.answer(
        f"Вы написали: {message.text}\n"
        f"Я пока не понимаю команд, кроме /start и /help."
    )

# === ЗАПУСК БОТА ===
async def main():
    logging.info("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
