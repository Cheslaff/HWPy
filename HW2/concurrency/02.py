from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
import time

ACTIVE = 0
MAX_ACTIVE = 0
ACTIVE_LOCK = threading.Lock()


def load_file(file_number):
    global ACTIVE, MAX_ACTIVE
    duration = 0.4 + (file_number % 4) * 0.2
    with ACTIVE_LOCK:
        ACTIVE += 1
        MAX_ACTIVE = max(MAX_ACTIVE, ACTIVE)
        current = ACTIVE
    print(f"Начало загрузки file_{file_number}.dat; одновременно: {current}")
    time.sleep(duration)
    with ACTIVE_LOCK:
        ACTIVE -= 1
    print(f"Завершена загрузка file_{file_number}.dat")
    return f"file_{file_number}.dat", duration


def run_sequential():
    global MAX_ACTIVE
    MAX_ACTIVE = 0
    start = time.perf_counter()
    results = [load_file(i) for i in range(1, 11)]
    return results, time.perf_counter() - start, MAX_ACTIVE


def run_threads():
    global MAX_ACTIVE
    MAX_ACTIVE = 0
    start = time.perf_counter()
    results = [None] * 10
    threads = []
    for i in range(1, 11):
        thread = threading.Thread(target=lambda n=i: results.__setitem__(n - 1, load_file(n)))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    return results, time.perf_counter() - start, MAX_ACTIVE


def run_pool():
    global MAX_ACTIVE
    MAX_ACTIVE = 0
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(load_file, range(1, 11)))
    return results, time.perf_counter() - start, MAX_ACTIVE


def show(title, result):
    rows, duration, maximum = result
    print(f"\n{title}")
    for file_name, loading_time in rows:
        print(f"{file_name}: {loading_time:.1f} сек.")
    print(f"Общее время: {duration:.2f} сек.; максимум одновременных загрузок: {maximum}")


def main():
    show('Последовательная загрузка', run_sequential())
    show('Загрузка через threading.Thread', run_threads())
    show('Загрузка через ThreadPoolExecutor(max_workers=3)', run_pool())
    print('\nПул ограничивает число одновременно выполняемых операций и не создаёт отдельный поток для каждого файла.')


if __name__ == '__main__':
    main()
