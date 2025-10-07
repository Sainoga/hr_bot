from aiogram import Router, types, F
from aiogram.filters import Command
from ..services.file_processor import process_document

resume_router = Router()

@resume_router.message(Command('resume'))
async def resume_command(message: types.Message):
    """Обработчик команды /resume"""
    await message.reply('📎 Отправьте ваше резюме в формате PDF или DOCX')

@resume_router.message(F.document)
async def handle_document(message: types.Message):
    """Обработка документов"""
    if not message.document:
        return

    file_name = message.document.file_name.lower()  # Исправлено: file_name вместо file.name

    # Проверяем формат файла
    if not (file_name.endswith('.pdf') or file_name.endswith('.docx')):
        await message.reply('❌ Пожалуйста, отправьте файл в формате PDF или DOCX')
        return

    await message.reply('⏳ Обрабатываю ваш файл...')

    try:
        # Обработка документа
        result = await process_document(message.bot, message.document)
        await message.reply(result)
    except Exception as e:
        await message.reply(f"❌ Ошибка обработки файла: {str(e)}")