import sys
sys.path.append('.')

from report_factory import create_report, get_available_reports


def test_create_report():
    """Тест создания отчета"""

    report = create_report('average-rating')
    assert report is not None
    assert hasattr(report, 'generate')
    assert hasattr(report, 'display')


def test_get_available_reports():
    """Тест получения списка отчетов"""

    reports = get_available_reports()
    assert 'average-rating' in reports
    assert isinstance(reports, list)
