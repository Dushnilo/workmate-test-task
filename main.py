import argparse
import sys

from file_manager import read_csv_files, validate_files
from report_factory import create_report, get_available_reports


def setup_argparse():
    """Настройка парсера аргументов командной строки"""

    parser = argparse.ArgumentParser(
        formatter_class=argparse.RawDescriptionHelpFormatter)

    parser.add_argument('--files', nargs='+', required=True)
    parser.add_argument('--report', required=True,
                        choices=get_available_reports())

    return parser


def main():
    parser = setup_argparse()
    args = parser.parse_args()

    try:
        validate_files(args.files)
        data = read_csv_files(args.files)
        if not data:
            print('Нет данных для анализа')
            return

        report = create_report(args.report)
        result = report.generate(data)
        report.display(result)

    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
