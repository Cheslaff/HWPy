import threading
import time

THREADS = 5
ITERATIONS = 100_000
counter = 0


def increment(with_delay=False):
    global counter
    for i in range(ITERATIONS):
        current = counter
        if with_delay and i % 100 == 0:
            time.sleep(0)
        counter = current + 1


def run_experiment(with_delay):
    global counter
    counter = 0
    threads = [threading.Thread(target=increment, args=(with_delay,)) for _ in range(THREADS)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return counter, time.perf_counter() - start


def main():
    expected = THREADS * ITERATIONS
    for attempt in range(1, 4):
        result, duration = run_experiment(False)
        print(f"Без искусственной задержки, запуск {attempt}: {result}; ожидалось {expected}; {duration:.3f} сек.")
    for attempt in range(1, 4):
        result, duration = run_experiment(True)
        print(f"С искусственной задержкой, запуск {attempt}: {result}; ожидалось {expected}; {duration:.3f} сек.")
    print('\nКритическая секция: чтение counter, вычисление нового значения и запись counter. Эти операции вместе не являются атомарными.')


if __name__ == '__main__':
    main()
