# Тестовое задание для «Workmate»

## Описание
Скрипт для анализа рейтингов брендов из CSV файлов. Генерирует отчеты на основе данных о товарах.
## Установка
```bash
git clone https://github.com/Dushnilo/workmate-test-task.git
cd workmate-test-task

pip install -r requirements.txt
```
## Использование
```bash
python main.py --files <файлы> --report <тип_отчета>
```
### Параметры:
- --files - пути к CSV файлам (один или несколько)
- --report - тип отчета (доступные: average-rating)
### Примеры:
```bash
# Анализ одного файла
python main.py --files products1.csv --report average-rating

# Анализ нескольких файлов
python main.py --files products1.csv products2.csv --report average-rating
```
_Screenshot:_

![Логотип](screenshots/main.png)
## Доступные отчеты
- average-rating - средний рейтинг по брендам (бренды сортируются по рейтингу)
## Формат CSV файлов
Файлы должны содержать колонки: `name`, `brand`, `price`, `rating`
### Пример данных:
```csv
name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6
```
## Тестирование
```bash
# Запуск всех тестов
pytest tests/ -v

# Запуск с проверкой покрытия кода
pytest tests/ --cov=. --cov-report=term-missing
```
Покрытие кода: 92%

_Screenshot:_

![Логотип](screenshots/tests.png)
## Архитектура
Проект разработан с учетом расширяемости - легко добавить новые типы отчетов.
### Основные модули:
- main.py - точка входа, обработка аргументов
- file_manager.py - работа с файлами
- report_factory.py - фабрика отчетов
- reports/ - модули отчетов
