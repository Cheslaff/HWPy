import threading
import time


def run_task(name, duration, start_time, events):
    start = time.perf_counter() - start_time
    print(f"{name}: начало")
    time.sleep(duration)
    end = time.perf_counter() - start_time
    print(f"{name}: завершение")
    events[name] = (start, end)


def show_results(title, events, total):
    print(f"\n{title}")
    print(f"{'Время':>8} | {'task_a':^10} | {'task_b':^10}")
    print('-' * 36)
    moments = []
    for name, (start, end) in events.items():
        moments.append((start, name, 'START'))
        moments.append((end, name, 'END'))
    for moment, name, action in sorted(moments):
        a = action if name == 'task_a' else ''
        b = action if name == 'task_b' else ''
        print(f"{moment:8.2f} | {a:^10} | {b:^10}")
    scale = 5
    print('\nДиаграмма:')
    for name in ('task_a', 'task_b'):
        start, end = events[name]
        left = ' ' * round(start * scale)
        bar = '=' * max(1, round((end - start) * scale))
        print(f"{name}: {left}[{bar}] {start:.2f} - {end:.2f}")
    print(f"Общее время: {total:.2f} сек.")


def main():
    events = {}
    start_time = time.perf_counter()
    run_task('task_a', 3, start_time, events)
    run_task('task_b', 5, start_time, events)
    total = time.perf_counter() - start_time
    show_results('Последовательное выполнение', events, total)

    events = {}
    start_time = time.perf_counter()
    threads = [
        threading.Thread(target=run_task, args=('task_a', 3, start_time, events)),
        threading.Thread(target=run_task, args=('task_b', 5, start_time, events)),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    total = time.perf_counter() - start_time
    show_results('Конкурентное выполнение', events, total)
    print('\nВывод: конкурентный запуск сокращает время ожидания с суммы длительностей до длительности самой долгой задачи.')


if __name__ == '__main__':
    main()
