import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN

from handlers.registration import router as reg_router
from handlers.profile import router as profile_router
from handlers.games import router as games_router

async def main():

    bot = Bot(token=BOT_TOKEN)

    dp = Dispatcher()

    dp.include_router(reg_router)
    dp.include_router(profile_router)
    dp.include_router(games_router)
    print("Бот запущен")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())