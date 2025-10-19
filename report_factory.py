from reports.average_rating import AverageRatingReport

REPORT_TYPES = {
    'average-rating': AverageRatingReport,
}


def create_report(report_name: str):
    """Фабрика для создания отчетов"""

    report_class = REPORT_TYPES.get(report_name)
    return report_class() if report_class else None


def get_available_reports():
    """Список доступных отчетов"""

    return list(REPORT_TYPES.keys())
