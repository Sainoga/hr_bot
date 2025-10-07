import os

def safe_delete_file(file_path: str) -> bool:
    '''Безопасное удаление файла'''

    try:
        if os.path.exists(file_path):
            os.unlink(file_path)
            return True
    except Exception:
        return False
    return False

def truncate_text(text: str, max_length: int=4000) -> str:
    '''Обрезка текста до максимальной длины'''
    if len(text) <= max_length:
        return text
    return text[:max_length] + "\n\n... (текст сокращен)"