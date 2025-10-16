import csv
from collections import defaultdict

def report_average_rating(files):
    brand_ratings = defaultdict(list)
    for file in files:
        with open(file, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                brand = row['brand']
                rating = float(row['rating'])
                brand_ratings[brand].append(rating)
    # Средний рейтинг по брендам
    average_ratings = []
    for brand, ratings in brand_ratings.items():
        avg = sum(ratings) / len(ratings)
        average_ratings.append((brand, avg))
    # Сортировка по убыванию рейтинга
    average_ratings.sort(key=lambda x: x[1], reverse=True)
    return average_ratings

REPORTS = {
    'average-rating': report_average_rating
}

def get_report(report_name, files):
    if report_name not in REPORTS:
        raise ValueError(f'Неизвестный отчёт: {report_name}')
    return REPORTS[report_name](files)
