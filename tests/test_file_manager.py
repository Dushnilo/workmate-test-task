import os
import pytest
import tempfile
import sys
sys.path.append('.')

from file_manager import read_csv_files, validate_files


def test_read_csv_files():
    """Тест чтения CSV файлов"""

    test_file = 'tests/test_data/sample.csv'

    result = read_csv_files([test_file])

    assert len(result) == 3
    assert result[0]['brand'] == 'apple'
    assert result[1]['brand'] == 'samsung'
    assert result[2]['brand'] == 'xiaomi'


def test_validate_files_exist():
    """Тест проверки существования файлов"""

    test_file = 'tests/test_data/sample.csv'

    validate_files([test_file])


def test_validate_files_not_exist():
    """Тест проверки несуществующих файлов"""

    with pytest.raises(FileNotFoundError):
        validate_files(['nonexistent_file.csv'])


def test_read_csv_files_with_encoding_error():
    """Тест чтения файла с ошибкой кодировки"""

    with tempfile.NamedTemporaryFile(mode='wb', suffix='.csv', delete=False) as f:
        f.write(b'\xff\xfe')
        temp_file = f.name

    try:
        result = read_csv_files([temp_file])
        assert result == []
    finally:
        os.unlink(temp_file)
