from dataclasses import dataclass

@dataclass
class WordPair:
    """Модель для хранения пары слов: английское и русское"""
    number: int
    english: str
    russian: str

    def to_tuple(self):
        """Преобразует объект в кортеж для работы с БД"""
        return (self.english, self.russian)