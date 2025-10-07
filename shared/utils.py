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

