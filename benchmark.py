"""Compare QuickSort with insertion sort on identical datasets."""

import csv
from pathlib import Path
from random import Random
from statistics import median
from timeit import Timer

from algorithms import quicksort
from insertion_sort import insertion_sort


ROOT = Path(__file__).resolve().parent
SIZES = (10, 100, 500, 1000, 2000)
REPEATS = 7


def benchmark():
    random = Random(42)
    for size in SIZES:
        items = [random.randint(-10_000, 10_000) for _ in range(size)]
        expected = sorted(items)
        if quicksort(items) != expected or insertion_sort(items) != expected:
            raise RuntimeError(f'Sorting verification failed at size {size}')
        quick_calls = max(40, 30_000 // size)
        insertion_calls = max(1, 100_000 // (size * size))
        quick = Timer(lambda: quicksort(items)).repeat(REPEATS, quick_calls)
        insertion = Timer(lambda: insertion_sort(items)).repeat(REPEATS, insertion_calls)
        yield size, quick_calls, insertion_calls, median(quick) * 1000 / quick_calls, median(insertion) * 1000 / insertion_calls


def save_results(rows):
    import matplotlib

    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FixedLocator, ScalarFormatter

    sizes, _, _, quick, insertion = zip(*rows)
    figure, axis = plt.subplots(figsize=(8, 4.8), layout='constrained')
    figure.patch.set_facecolor('#f4f7fc')
    axis.plot(sizes, quick, color='#2458a6', marker='o', label='QuickSort')
    axis.plot(sizes, insertion, color='#a34b1b', marker='s', label='Сортировка вставками')
    axis.set(title='QuickSort и сортировка вставками', xscale='log', yscale='log',
             xlabel='Размер списка, элементов', ylabel='Медианное время одного вызова, мс')
    axis.xaxis.set_major_locator(FixedLocator(sizes))
    axis.xaxis.set_major_formatter(ScalarFormatter())
    axis.grid(alpha=0.25)
    axis.legend(loc='upper left', frameon=False)
    figure.savefig(ROOT / 'benchmark.png', dpi=180)
    plt.close(figure)

    with (ROOT / 'benchmark.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('size', 'quick_calls_per_repeat', 'insertion_calls_per_repeat', 'quick_ms', 'insertion_ms'))
        writer.writerows(rows)

    size, _, _, quick_ms, insertion_ms = rows[-1]
    lines = [
        '# Результаты замеров', '',
        'Для каждого размера оба алгоритма получили один и тот же список случайных целых чисел из диапазона от −10 000 до 10 000. Начальное значение генератора — 42. Создание входных списков и проверка результатов исключены из замера. Время копирования внутри каждой функции входит в замер.', '',
        'В таблице приведена медиана времени одного вызова по семи сериям `timeit`. Число вызовов в серии зависит от алгоритма и размера, оно указано в CSV.', '',
        '| Элементы | QuickSort, мс | Вставками, мс | Вставками / QuickSort |', '|---:|---:|---:|---:|',
        *(f'| {n} | {q:.4f} | {i:.4f} | {i / q:.2f} |' for n, _, _, q, i in rows), '',
        '![График времени выполнения](benchmark.png)', '',
        'Обе оси графика логарифмические. На коротком списке накладные расходы разбиения могут быть заметнее выигрыша от QuickSort. На больших случайных списках время сортировки вставками растёт быстрее.', '',
        f'Для {size} элементов QuickSort занял {quick_ms:.2f} мс, а сортировка вставками — {insertion_ms:.2f} мс. Отношение времени вставок ко времени QuickSort составило {insertion_ms / quick_ms:.2f}. Результат зависит от входных данных и компьютера.', '',
    ]
    (ROOT / 'results.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    save_results(list(benchmark()))
