import os
import asyncio
import sys
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from pathlib import Path

current_dir = Path(__file__).parent
project_root = current_dir.parent
sys.path.append(str(project_root))
# Импортируем handlers
from bot.handlers.start import start_router
from bot.handlers.resume import resume_router
from bot.handlers.search import search_router
from bot.middlewares.user_middleware import UserMiddleware

load_dotenv()


async def main():
    bot = Bot(token=os.getenv('BOT_TOKEN'))
    dp = Dispatcher()

    # Регистрируем middleware
    dp.update.outer_middleware(UserMiddleware())

    # Регистрируем routers
    dp.include_router(start_router)
    dp.include_router(resume_router)
    dp.include_router(search_router)

    print("🤖 Бот запускается...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())