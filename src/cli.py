import argparse

def parse_args():
    parser = argparse.ArgumentParser(description='Генерация отчётов по рейтингам брендов')
    parser.add_argument('--files', nargs='+', required=True,
                        help='Пути к CSV файлам с данными')
    parser.add_argument('--report', required=True,
                        help='Название отчёта (например, average-rating)')
    return parser.parse_args()
