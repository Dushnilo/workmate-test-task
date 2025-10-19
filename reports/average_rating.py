from tabulate import tabulate

from .base import BaseReport


class AverageRatingReport(BaseReport):
    def generate(self, data: list[dict]):
        """Генерация отчета со средним рейтингом по брендам"""

        brand_ratings = {}
        for row in data:
            brand = row['brand']
            try:
                rating = float(row['rating'])
                brand_ratings.setdefault(brand, []).append(rating)

            except (ValueError, KeyError):
                continue

        averages = []
        for brand, ratings in brand_ratings.items():
            avg_rating = sum(ratings) / len(ratings)
            averages.append([brand, round(avg_rating, 2)])

        averages.sort(key=lambda x: x[1], reverse=True)
        return averages

    def display(self, result: list[list]):
        """Вывод отчета в консоль"""

        if not result:
            print('Нет данных для отображения')
            return

        table_data = []
        for i, (brand, avg_rating) in enumerate(result, 1):
            table_data.append([i, brand, avg_rating])

        headers = ['', 'brand', 'rating']
        print(tabulate(table_data, headers=headers, tablefmt='psql',
                       stralign='center'))
