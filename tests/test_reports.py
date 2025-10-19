import sys
sys.path.append('.')

from reports.average_rating import AverageRatingReport


def test_average_rating_report():
    """Тест отчета среднего рейтинга"""

    test_data = [
        {'name': 'iphone', 'brand': 'apple', 'rating': '4.9'},
        {'name': 'ipad', 'brand': 'apple', 'rating': '4.7'},
        {'name': 'galaxy', 'brand': 'samsung', 'rating': '4.8'},
        {'name': 'redmi', 'brand': 'xiaomi', 'rating': '4.6'},
    ]

    report = AverageRatingReport()
    result = report.generate(test_data)

    assert isinstance(result, list)

    brands = [item[0] for item in result]
    assert 'apple' in brands
    assert 'samsung' in brands
    assert 'xiaomi' in brands

    assert result[0][1] >= result[1][1]
    assert result[1][1] >= result[2][1]


def test_average_rating_calculation():
    """Тест правильности вычисления среднего"""

    test_data = [
        {'name': 'iphone', 'brand': 'apple', 'rating': '5.0'},
        {'name': 'ipad', 'brand': 'apple', 'rating': '3.0'},
    ]

    report = AverageRatingReport()
    result = report.generate(test_data)

    apple_rating = next(item[1] for item in result if item[0] == 'apple')
    assert apple_rating == 4.0


def test_empty_data():
    """Тест с пустыми данными"""

    report = AverageRatingReport()
    result = report.generate([])

    assert result == []


def test_invalid_rating_data():
    """Тест с некорректными рейтингами"""

    test_data = [
        {'name': 'iphone', 'brand': 'apple', 'rating': '4.9'},
        {'name': 'broken', 'brand': 'apple', 'rating': 'invalid'},
        {'name': 'no_rating', 'brand': 'samsung'},
    ]

    report = AverageRatingReport()
    result = report.generate(test_data)

    assert len(result) == 1
    assert result[0][0] == 'apple'


def test_display_method():
    """Тест что метод display существует и работает"""

    report = AverageRatingReport()
    test_result = [['apple', 4.9], ['samsung', 4.8]]

    try:
        report.display(test_result)
        assert True
    except Exception:
        assert False, 'Метод display сломался'
