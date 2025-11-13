import sys
import os


class CSVValidator:
    """Класс для проверки CSV файлов на корректность разделителей"""
    
    @staticmethod
    def validate_csv_file(file_path: str):
        """Проверяет CSV файл на использование табуляции как разделителя"""
        if not os.path.exists(file_path):
            print(f"❌ Файл не найден: {file_path}")
            return False
        
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            print(f"📊 Проверка файла: {file_path}")
            print(f"📝 Всего строк: {len(lines)}")
            print("─" * 50)
            
            valid_lines = 0
            problematic_lines = []
            
            for i, line in enumerate(lines, 1):
                line = line.rstrip('\n\r')
                
                # Проверяем количество табуляций в строке
                tab_count = line.count('\t')
                
                if tab_count == 1:
                    valid_lines += 1
                    parts = line.split('\t')
                    print(f"✅ Строка {i}: ОК (табуляция найдена)")
                    print(f"   Английский: '{parts[0][:30]}{'...' if len(parts[0]) > 30 else ''}'")
                    print(f"   Русский: '{parts[1][:30]}{'...' if len(parts[1]) > 30 else ''}'")
                else:
                    problematic_lines.append(i)
                    print(f"❌ Строка {i}: ПРОБЛЕМА (найдено {tab_count} табуляций)")
                    
                    # Показываем невидимые символы
                    visible_line = line.replace('\t', '\\t')
                    print(f"   Содержимое: {visible_line[:50]}{'...' if len(line) > 50 else ''}")
                
                print("─" * 50)
            
            # Итоговая статистика
            print("\n📈 ИТОГ ПРОВЕРКИ:")
            print(f"✅ Корректных строк: {valid_lines}/{len(lines)}")
            
            if problematic_lines:
                print(f"❌ Проблемные строки: {problematic_lines}")
                print("\n💡 Рекомендации:")
                print("   - Убедитесь, что используется символ табуляции (\\t)")
                print("   - Проверьте, что каждая строка содержит ровно одну табуляцию")
                print("   - Убедитесь, что нет лишних пробелов вокруг табуляции")
                return False
            else:
                print("🎉 Все строки корректны! Файл готов для импорта в Anki.")
                return True
                
        except Exception as e:
            print(f"❌ Ошибка при проверке файла: {e}")
            return False
    
    @staticmethod
    def show_invisible_chars(file_path: str, line_number: int = None):
        """Показывает невидимые символы в файле"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            if line_number:
                # Показать конкретную строку
                if 1 <= line_number <= len(lines):
                    line = lines[line_number - 1].rstrip('\n\r')
                    visible_line = (line
                                  .replace('\t', '\\t')
                                  .replace(' ', '·'))
                    print(f"Строка {line_number}: {visible_line}")
                else:
                    print(f"❌ Строка {line_number} не существует")
            else:
                # Показать первые 5 строк
                print("Первые 5 строк (невидимые символы):")
                for i, line in enumerate(lines[:5], 1):
                    visible_line = (line.rstrip('\n\r')
                                  .replace('\t', '\\t')
                                  .replace(' ', '·'))
                    print(f"{i:2d}: {visible_line}")
                    
        except Exception as e:
            print(f"❌ Ошибка: {e}")


def main():
    """Точка входа для утилиты проверки CSV"""
    if len(sys.argv) < 2:
        print("Использование:")
        print("  python3 csv_validator.py <csv_file>          - проверить CSV файл")
        print("  python3 csv_validator.py <csv_file> show N   - показать строку N")
        print("  python3 csv_validator.py <csv_file> show     - показать первые строки")
        print("\nПример:")
        print("  python3 csv_validator.py anki_cards.csv")
        print("  python3 csv_validator.py anki_cards.csv show 5")
        return
    
    file_path = sys.argv[1]
    validator = CSVValidator()
    
    if len(sys.argv) == 2:
        # Проверка всего файла
        validator.validate_csv_file(file_path)
    
    elif len(sys.argv) >= 3 and sys.argv[2] == "show":
        # Показать невидимые символы
        if len(sys.argv) == 4:
            try:
                line_number = int(sys.argv[3])
                validator.show_invisible_chars(file_path, line_number)
            except ValueError:
                print("❌ Номер строки должен быть числом")
        else:
            validator.show_invisible_chars(file_path)
    
    else:
        print("❌ Неизвестная команда")


if __name__ == "__main__":
    main()