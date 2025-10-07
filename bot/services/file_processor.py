import tempfile
import os
from aiogram.types import Document
import docx
import PyPDF2
from shared.utils import safe_delete_file

async def extract_text_from_pdf(file_path: str) -> str:
    """Извлечение текста из PDF"""
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
    except Exception as e:
        return f"Ошибка чтения PDF: {str(e)}"

async def process_document(bot, document: Document) -> str:
    """Основная функция обработки документа"""
    file_name = document.file_name.lower()
    file = await bot.get_file(document.file_id)
    file_path = file.file_path

    #временный файл
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_name) as temp_file:
        await bot.download_file(file_path, temp_file.name)
        temp_path = temp_file.name

    try:
        #извлечение
        if file_name.endswith(".pdf"):
            text = await extract_text_from_pdf(temp_path)
        else:
            text = await extract_text_from_docx(temp_path)

        if text.startswith("Ошибка"):
            return f"❌ {text}"

        #Отправка текста резюме пользователю

        if len(text) > 4000
            text = text[:4000] + "\n\n... (текст сокращен)"

        return f"📄 Текст вашего резюме:\n\n{text}"
    finally:

        #удаление темп файла
        safe_delete_file(temp_path)