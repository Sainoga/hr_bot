from aiogram import Router, types
from aiogram.filters import Command

start_router = Router()

@start_router.message(Command("start")
async def start_handler(message: types.Message):
    """Обработчик команды /start"""
    welcome_text = """
    HR Assistant Bot
    
Команды:
    /resume - загрузить резюме (PDF/DOC)
    /search - найти вакансии
    """

    await message.reply(welcome_text)