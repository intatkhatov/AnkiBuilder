import sys
from database import DatabaseManager
from file_processor import FileProcessor
from models import WordPair


class AnkiBuilder:
    """Главный класс приложения, координирующий весь процесс"""
    
    def __init__(self):
        self.db = DatabaseManager()
        self.file_processor = FileProcessor()
    
    def process_words(self, input_json_path: str, output_csv_path: str):
        """Основной метод обработки слов"""
        print("🚀 AnkiBuilder запущен...")
        
        # Шаг 1: Чтение JSON файла
        print("📖 Чтение JSON файла...")
        word_pairs = self.file_processor.read_json_file(input_json_path)
        print(f"📝 Найдено {len(word_pairs)} слов в JSON")
        
        # Шаг 2: Проверка существующих слов в БД
        print("🔍 Проверка слов в базе данных...")
        existing_words = self.db.get_existing_words(word_pairs)
        print(f"📊 В базе уже есть {len(existing_words)} слов")
        
        # Шаг 3: Добавление новых слов в БД
        new_words = []
        for pair in word_pairs:
            if pair.english not in existing_words:
                self.db.add_word(pair.english, pair.russian)
                new_words.append(pair)
        
        print(f"🆕 Добавлено {len(new_words)} новых слов в базу")
        
        # Шаг 4: Создание CSV файла
        print("📄 Создание CSV файла...")
        self.file_processor.create_csv_file(word_pairs, output_csv_path)
        
        print("✅ Готово! Файл подготовлен для импорта в Anki")


def main():
    """Точка входа в приложение"""
    if len(sys.argv) != 3:
        print("Использование: python3 main.py input.json output.csv")
        print("Пример: python3 main.py words.json anki_cards.csv")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    app = AnkiBuilder()
    app.process_words(input_file, output_file)


if __name__ == "__main__":
    main()