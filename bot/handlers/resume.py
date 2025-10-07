import tempfile
from aiogram import Router, types, F
from aiogram.filters import Command
from bot.services.file_processor import process_document
from shared.utils import safe_delete_file

resume_router = Router()

@resume_router.message(Command('resume'))
async def resume(message: types.Message):
    """Обработчик команды /resume"""
    await message.reply('Отправте ваше резюме в формате PDF и DOC')

