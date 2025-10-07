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

@resume_router.message(F.document)
async def resume(message: types.Message):
    """Обработка документов"""
    if not message.document:
        return

    file.name = message.document.file_name.lower()

    #тот ли формат
    if not (file_name.endswith('.pdf') or file_name.endswith('.docx')):
        await message.reply('❌ Пожалуйста, отправьте файл в формате PDF или DOCX')
        return

    await message.reply('⏳ Обрабатываю ваш файл...')

    try:
        #обработка дока
        result = await process_document(message.bot, message.document)
        await message.reply(result)
    except Exception as e:
        await message.reply(f"❌ Ошибка обработки файла: {str(e)}")