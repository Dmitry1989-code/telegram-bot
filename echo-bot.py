import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

BOT_TOKEN = "" # тут ваш токен
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command(commands=["start"]))
async def start_cmd(message: Message):
    await message.answer("Бот работает!")

async def main():
    dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())