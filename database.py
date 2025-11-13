import sqlite3
from typing import List, Set
from models import WordPair

class DatabaseManager:
    """Класс для управления базой данных слов"""
    
    def __init__(self, db_name: str = "words.db"):
        self.db_name = db_name
        self._create_table()
    
    def _get_connection(self):
        """Возвращает соединение с базой данных (для использования в утилитах)"""
        return sqlite3.connect(self.db_name)
    
    def _create_table(self):
        """Создает таблицу для хранения слов, если она не существует"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS words (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    english TEXT UNIQUE NOT NULL,
                    russian TEXT NOT NULL
                )
            ''')
            conn.commit()
    
    def word_exists(self, english_word: str) -> bool:
        """Проверяет, существует ли слово в базе данных"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT 1 FROM words WHERE english = ?", 
                (english_word,)
            )
            return cursor.fetchone() is not None
    
    def add_word(self, english: str, russian: str):
        """Добавляет новое слово в базу данных"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "INSERT INTO words (english, russian) VALUES (?, ?)",
                    (english, russian)
                )
                conn.commit()
            except sqlite3.IntegrityError:
                # Слово уже существует, игнорируем
                pass
    
    def get_existing_words(self, word_pairs: List[WordPair]) -> Set[str]:
        """Возвращает множество английских слов, которые уже есть в базе"""
        existing_words = set()
        for pair in word_pairs:
            if self.word_exists(pair.english):
                existing_words.add(pair.english)
        return existing_words
    
    def get_total_words_count(self) -> int:
        """Возвращает общее количество слов в базе данных"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM words")
            count = cursor.fetchone()[0]
            return count
    
    def clear_database(self):
        """Полностью очищает базу данных"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM words")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='words'")
            conn.commit()