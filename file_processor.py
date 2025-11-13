import json
from typing import List
from models import WordPair


class FileProcessor:
    """Класс для обработки JSON и CSV файлов"""
    
    @staticmethod
    def read_json_file(file_path: str) -> List[WordPair]:
        """Читает JSON файл и возвращает список WordPair"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            
            word_pairs = []
            for item in data:
                word_pair = WordPair(
                    number=item.get('number', 0),
                    english=item.get('en', '').strip(),
                    russian=item.get('russian', '').strip()
                )
                word_pairs.append(word_pair)
            
            return word_pairs
        except FileNotFoundError:
            raise Exception(f"Файл {file_path} не найден")
        except json.JSONDecodeError:
            raise Exception(f"Ошибка чтения JSON файла {file_path}")
    
    @staticmethod
    def create_csv_file(word_pairs: List[WordPair], output_path: str):
        """Создает CSV файл для импорта в Anki"""
        try:
            with open(output_path, 'w', newline='', encoding='utf-8') as file:
                # Используем табуляцию как разделитель
                for pair in word_pairs:
                    line = f"{pair.english}\t{pair.russian}\n"
                    file.write(line)
            
            print(f"CSV файл создан: {output_path}")
            print(f"Добавлено {len(word_pairs)} слов")
        except Exception as e:
            raise Exception(f"Ошибка создания CSV файла: {str(e)}")