import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.getenv("BOT_TOKEN")
ROSE_URL = "https://6b2d800e53c3d860a5df76af--celadon-moxie-b7f47a.netlify.app/"

if not BOT_TOKEN:
    raise RuntimeError(
        "Не задано BOT_TOKEN. Спочатку введи в CMD: "
        'set "BOT_TOKEN=ТВІЙ_ТОКЕН_ВІД_BOTFATHER"'
    )

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Відкрити 🌹",
                    url=ROSE_URL
                )
            ]
        ]
    )

    await message.answer(
        "Олеенаа, я старався, відкриваааай, не бійся))",
        reply_markup=keyboard
    )


async def main():
    print("Бот запущений. Відкрий Telegram і надішли йому /start.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
