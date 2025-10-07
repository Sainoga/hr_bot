import os
import tempfile
import docx
import PyPDF2
from aiogram import Bot
from aiogram.types import Document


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


async def extract_text_from_docx(file_path: str) -> str:
    """Извлечение текста из DOCX"""
    try:
        doc = docx.Document(file_path)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])
    except Exception as e:
        return f"Ошибка чтения DOCX: {str(e)}"


async def analyze_resume_text(text: str) -> list:
    """Анализ текста резюме и извлечение навыков"""
    text_lower = text.lower()

    skills_to_find = [
        'python', 'javascript', 'java', 'c++', 'sql', 'html', 'css',
        'react', 'vue', 'angular', 'django', 'flask', 'fastapi',
        'postgresql', 'mysql', 'mongodb', 'docker', 'git',
        'linux', 'aws', 'azure', 'machine learning', 'ai',
        'управление', 'лидерство', 'команда', 'коммуникация'
    ]

    found_skills = []
    for skill in skills_to_find:
        if skill in text_lower:
            found_skills.append(skill)

    return found_skills[:10]


async def process_document(bot: Bot, document: Document) -> str:
    """Основная функция обработки документа"""
    file_name = document.file_name.lower()

    # Получаем информацию о файле
    file_info = await bot.get_file(document.file_id)
    file_path = file_info.file_path

    # Создаем временный файл
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_name) as temp_file:
        # Скачиваем файл
        await bot.download_file(file_path, temp_file.name)

        try:
            # Извлекаем текст в зависимости от формата
            if file_name.endswith('.pdf'):
                text = await extract_text_from_pdf(temp_file.name)
            else:
                text = await extract_text_from_docx(temp_file.name)

            if text.startswith("Ошибка"):
                return f"❌ {text}"

            # Анализируем навыки
            skills = await analyze_resume_text(text)

            if skills:
                skills_text = "\n".join([f"• {skill}" for skill in skills])
                return f"✅ Резюме обработано!\n\n🎯 Найденные навыки:\n{skills_text}"
            else:
                return "✅ Резюме обработано, но навыки не найдены"

        except Exception as e:
            return f"❌ Ошибка обработки файла: {str(e)}"
        finally:
            # Удаляем временный файл
            try:
                os.unlink(temp_file.name)
            except:
                pass