import multiprocessing as mp
import time


def calculate(number):
    return sum(value * value for value in range(1, number + 1))


def calculate_in_process(number, result_queue):
    result_queue.put((number, calculate(number)))


def main():
    numbers = [800_000, 900_000, 1_000_000, 1_100_000]
    start = time.perf_counter()
    sequential_results = [(number, calculate(number)) for number in numbers]
    sequential_time = time.perf_counter() - start

    result_queue = mp.Queue()
    processes = [mp.Process(target=calculate_in_process, args=(number, result_queue)) for number in numbers]
    start = time.perf_counter()
    for process in processes:
        process.start()
    parallel_results = [result_queue.get() for _ in processes]
    for process in processes:
        process.join()
    parallel_time = time.perf_counter() - start

    print('Последовательные результаты:', sequential_results)
    print('Параллельные результаты:', sorted(parallel_results))
    print(f'Последовательно: {sequential_time:.3f} сек.')
    print(f'С процессами: {parallel_time:.3f} сек.')
    print('Результаты совпадают:', sorted(sequential_results) == sorted(parallel_results))
    print('Для небольших вычислений запуск процессов и передача данных могут стоить дороже самих вычислений.')


if __name__ == '__main__':
    mp.freeze_support()
    main()
