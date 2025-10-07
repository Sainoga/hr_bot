import os
import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

#Хандлеры
from .handlers.start import start_router
from .handlers.resume import resume_router
from .handlers.search import search_router
from .middlewares.user_middleware import UserMiddleware

load_dotenv()

async def main():
    bot = Bot(token=os.getenv('BOT_TOKEN'))
    dp = Dispatcher()

    #рег мидвеир
    dp.middleware.setup(UserMiddleware())

    #рег руты

    dp.include_router(start_router)
    dp.include_router(resume_router)
    dp.include_router(search_router)

    print('Бот запускаеться')

if __name__ == '__main__':
    asyncio.run(main())