import pytest
from src.reports import report_average_rating

def test_report_average_rating(tmp_path):
    file1 = tmp_path / "file1.csv"
    file1.write_text("name,brand,price,rating\n"
                     "product1,brand1,10,4.0\n"
                     "product2,brand1,20,5.0\n")
    file2 = tmp_path / "file2.csv"
    file2.write_text("name,brand,price,rating\n"
                     "product3,brand2,15,3.5\n")

    result = report_average_rating([str(file1), str(file2)])
    expected = [('brand1', 4.5), ('brand2', 3.5)]

    # Проверяем, что резалт содержит все бренды с правильным средним рейтингом
    assert sorted(result) == sorted(expected)
