"""
Модуль для представления музыкального трека
"""
from pathlib import Path


class Composition:
    """Класс для представления музыкального трека"""

    def __init__(self, file_path):
        self.file_path = file_path
        self.name = Path(file_path).stem
        self.duration = 0

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"{self.name}"

    def __eq__(self, other):
        if isinstance(other, Composition):
            return self.file_path == other.file_path
        return False
