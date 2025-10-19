import sys
sys.path.append('.')

from unittest.mock import patch, MagicMock


def test_main_success():
    """Тест успешного запуска main"""

    with patch('main.setup_argparse') as mock_argparse, \
         patch('main.validate_files'), \
         patch('main.read_csv_files') as mock_read, \
         patch('main.create_report') as mock_create:

        mock_args = MagicMock()
        mock_args.files = ['test.csv']
        mock_args.report = 'average-rating'
        mock_argparse.return_value.parse_args.return_value = mock_args

        mock_read.return_value = [{'brand': 'apple', 'rating': '4.9'}]
        mock_report = MagicMock()
        mock_report.generate.return_value = [['apple', 4.9]]
        mock_create.return_value = mock_report

        from main import main
        main()


def test_main_no_data():
    """Тест когда нет данных"""

    with patch('main.setup_argparse') as mock_argparse, \
         patch('main.validate_files'), \
         patch('main.read_csv_files') as mock_read:

        mock_args = MagicMock()
        mock_args.files = ['test.csv']
        mock_args.report = 'average-rating'
        mock_argparse.return_value.parse_args.return_value = mock_args

        mock_read.return_value = []

        from main import main
        main()
