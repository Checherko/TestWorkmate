from src.cli import parse_args
from src.reports import get_report
from tabulate import tabulate
import sys

def main():
    try:
        args = parse_args()
        result = get_report(args.report, args.files)
        if args.report == 'average-rating':
            headers = ['Бренд', 'Средний рейтинг']
            print(tabulate(result, headers=headers, floatfmt='.2f'))
        else:
            print("Отчёт сформирован, но вывод не определён")
    except Exception as e:
        print(f'Ошибка: {e}', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
