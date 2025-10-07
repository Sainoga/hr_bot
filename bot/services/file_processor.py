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

