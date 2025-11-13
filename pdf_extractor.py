import fitz  # PyMuPDF
import os
import sys


class PDFExtractor:
    """Класс для извлечения текста из PDF файлов"""
    
    @staticmethod
    def extract_text_from_pdf(pdf_path: str, start_page: int, end_page: int) -> str:
        """Извлекает текст из указанных страниц PDF файла"""
        try:
            # Открываем PDF файл
            doc = fitz.open(pdf_path)
            extracted_text = ""
            
            # Проверяем корректность номеров страниц
            if start_page < 1 or end_page > doc.page_count or start_page > end_page:
                raise ValueError(f"Некорректные номера страниц. В файле {doc.page_count} страниц.")
            
            # Извлекаем текст с указанных страниц
            for page_num in range(start_page - 1, end_page):  # fitz использует 0-based индексацию
                page = doc.load_page(page_num)
                text = page.get_text()
                extracted_text += f"--- Страница {page_num + 1} ---\n{text}\n\n"
            
            doc.close()
            return extracted_text
            
        except Exception as e:
            raise Exception(f"Ошибка при чтении PDF файла: {str(e)}")
    
    @staticmethod
    def save_text_to_file(text: str, output_path: str):
        """Сохраняет текст в файл"""
        try:
            with open(output_path, 'w', encoding='utf-8') as file:
                file.write(text)
            print(f"✅ Текст сохранен в: {output_path}")
        except Exception as e:
            raise Exception(f"Ошибка при сохранении файла: {str(e)}")
    
    def process_pdf(self, pdf_path: str, start_page: int, end_page: int):
        """Основной метод обработки PDF файла"""
        print(f"📖 Обработка PDF файла: {pdf_path}")
        print(f"📄 Страницы: с {start_page} по {end_page}")
        
        # Извлекаем текст
        text = self.extract_text_from_pdf(pdf_path, start_page, end_page)
        print(f"📝 Извлечено {len(text)} символов")
        
        # Формируем имя выходного файла
        pdf_filename = os.path.splitext(os.path.basename(pdf_path))[0]
        output_filename = f"book_{pdf_filename}_ps{start_page}_pf{end_page}.txt"
        output_path = os.path.join(os.path.dirname(pdf_path), output_filename)
        
        # Сохраняем текст
        self.save_text_to_file(text, output_path)
        
        return output_path


def main():
    """Точка входа для утилиты извлечения PDF"""
    if len(sys.argv) != 4:
        print("Использование: python3 pdf_extractor.py <pdf_path> <start_page> <end_page>")
        print("Пример: python3 pdf_extractor.py /pdf/ChatGPT_1.pdf 2 2")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    
    try:
        start_page = int(sys.argv[2])
        end_page = int(sys.argv[3])
    except ValueError:
        print("❌ Номера страниц должны быть целыми числами")
        sys.exit(1)
    
    # Проверяем существование PDF файла
    if not os.path.exists(pdf_path):
        print(f"❌ Файл не найден: {pdf_path}")
        sys.exit(1)
    
    extractor = PDFExtractor()
    
    try:
        output_path = extractor.process_pdf(pdf_path, start_page, end_page)
        print(f"🎉 Готово! Файл создан: {output_path}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()