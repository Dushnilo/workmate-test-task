import csv
import os


def validate_files(files):
    """Проверка файлов"""

    for file in files:
        if not os.path.exists(file):
            raise FileNotFoundError(f"Файл не найден: {file}")
        if not file.endswith('.csv'):
            print(f"Предупреждение: файл {file} может быть не CSV")


def read_csv_files(file_paths: list[str]):
    """Чтение нескольких CSV файлов и объединение данных"""

    all_data = []
    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                file_data = list(reader)
                all_data.extend(file_data)

        except Exception as e:
            print(f"Ошибка чтения файла {file_path}: {e}")

    return all_data
