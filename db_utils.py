from database import DatabaseManager


class DatabaseUtils:
    """Утилиты для управления базой данных"""
    
    def __init__(self, db_name: str = "words.db"):
        self.db = DatabaseManager(db_name)
    
    def get_total_words_count(self) -> int:
        """Возвращает общее количество слов в базе данных"""
        return self.db.get_total_words_count()
    
    def clear_database(self):
        """Полностью очищает базу данных"""
        self.db.clear_database()
    
    def show_stats(self):
        """Показывает статистику базы данных"""
        total_words = self.get_total_words_count()
        print(f"📊 Статистика базы данных:")
        print(f"   Всего слов: {total_words}")


def main():
    """Точка входа для утилит управления БД"""
    import sys
    
    if len(sys.argv) < 2:
        print("Использование:")
        print("  python3 db_utils.py stats    - показать статистику базы")
        print("  python3 db_utils.py clear    - очистить базу данных")
        return
    
    command = sys.argv[1]
    utils = DatabaseUtils()
    
    if command == "stats":
        utils.show_stats()
    
    elif command == "clear":
        confirm = input("⚠️  Вы уверены, что хотите очистить всю базу данных? (y/N): ")
        if confirm.lower() == 'y':
            utils.clear_database()
            print("✅ База данных очищена")
        else:
            print("❌ Очистка отменена")
    
    else:
        print(f"❌ Неизвестная команда: {command}")


if __name__ == "__main__":
    main()