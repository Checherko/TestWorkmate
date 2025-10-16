# Отчёты по рейтингам брендов

## Описание
Это скрипт для обработки csv-файлов с данными о товарах и формирования отчётов. Поддерживает передачу нескольких csv файлов и генерацию отчётов, например, среднего рейтинга брендов.

## Запуск

python src/main.py --files data/file1.csv data/file2.csv --report average-rating


## Добавление новых отчётов
Для добавления нового отчёта опишите функцию обработки данных в `src/reports.py` по аналогии с `report_average_rating` и добавьте её в словарь `REPORTS`. Интерфейс функции принимает список файлов, возвращает список кортежей с результатами.

## Docker
Для запуска через Docker:

docker build -t rating-report .
docker run --rm -v $(pwd)/data:/data rating-report --files /data/file1.csv --report average-rating


Или с docker-compose (нужна предварительная подготовка `/data/file1.csv`):

docker-compose -f docker/docker-compose.yml up


---

Код написан с покрытием тестами, pytest и pytest-cov, использованы только стандартные библиотеки и tabulate для вывода в консоль.
