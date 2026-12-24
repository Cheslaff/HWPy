from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing as mp
import math
import time


def calculate_factorial(number):
    return number, math.factorial(number)


def factorial_in_process(number, result_queue):
    try:
        result_queue.put((number, math.factorial(number), None))
    except Exception as error:
        result_queue.put((number, None, repr(error)))


def main():
    numbers = list(range(500, 2_500, 100))

    start = time.perf_counter()
    sequential_results = [calculate_factorial(number) for number in numbers]
    sequential_time = time.perf_counter() - start

    result_queue = mp.Queue()
    processes = [mp.Process(target=factorial_in_process, args=(number, result_queue)) for number in numbers]
    start = time.perf_counter()
    for process in processes:
        process.start()
    process_results = [result_queue.get() for _ in processes]
    for process in processes:
        process.join()
    process_time = time.perf_counter() - start

    start = time.perf_counter()
    pool_results = []
    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(calculate_factorial, number) for number in numbers]
        for future in as_completed(futures):
            try:
                pool_results.append(future.result())
            except Exception as error:
                print(f'Ошибка выполнения задачи: {error!r}')
    pool_time = time.perf_counter() - start

    expected = dict(sequential_results)
    process_values = {number: value for number, value, error in process_results if error is None}
    print(f'Последовательно: {sequential_time:.3f} сек.')
    print(f'Отдельные процессы: {process_time:.3f} сек.')
    print(f'ProcessPoolExecutor: {pool_time:.3f} сек.')
    print('Результаты отдельных процессов совпадают:', process_values == expected)
    print('Результаты пула совпадают:', dict(pool_results) == expected)
    print('Результатов:', len(expected))


if __name__ == '__main__':
    mp.freeze_support()
    main()
