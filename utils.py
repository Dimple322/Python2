import os
import hashlib
from datetime import datetime


def get_file_hash(file_path):
    """Получение хэша файла для проверки изменений"""
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except Exception as e:
        print(f"Ошибка при вычислении хэша файла {file_path}: {e}")
        return None


def format_file_size(size_bytes):
    """Форматирование размера файла"""
    if size_bytes == 0:
        return "0 B"

    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1

    return f"{size_bytes:.1f} {size_names[i]}"


def get_file_info(file_path):
    """Получение информации о файле"""
    try:
        stat = os.stat(file_path)
        return {
            "size": stat.st_size,
            "modified": datetime.fromtimestamp(stat.st_mtime),
            "hash": get_file_hash(file_path)
        }
    except Exception as e:
        print(f"Ошибка при получении информации о файле {file_path}: {e}")
        return None