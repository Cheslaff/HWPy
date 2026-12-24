import asyncio
import multiprocessing as mp
import threading
import time


def calculate(number):
    result = 0
    for _ in range(4):
        for value in range(1, number + 1):
            result += value * value + value * value * value
    return result


def calculate_thread(number, index, results):
    results[index] = calculate(number)


def calculate_process(number, index, result_queue):
    result_queue.put((index, calculate(number)))


async def calculate_async(number):
    return calculate(number)


def run_sequential(numbers):
    start = time.perf_counter()
    results = [calculate(number) for number in numbers]
    return results, time.perf_counter() - start


def run_threads(numbers):
    results = [None] * len(numbers)
    threads = [threading.Thread(target=calculate_thread, args=(number, index, results)) for index, number in enumerate(numbers)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results, time.perf_counter() - start


def run_processes(numbers):
    result_queue = mp.Queue()
    processes = [mp.Process(target=calculate_process, args=(number, index, result_queue)) for index, number in enumerate(numbers)]
    start = time.perf_counter()
    for process in processes:
        process.start()
    results = [None] * len(numbers)
    for _ in processes:
        index, value = result_queue.get()
        results[index] = value
    for process in processes:
        process.join()
    return results, time.perf_counter() - start


async def run_async(numbers):
    start = time.perf_counter()
    results = await asyncio.gather(*(calculate_async(number) for number in numbers))
    return results, time.perf_counter() - start


async def main():
    numbers = [80_000, 90_000, 100_000, 110_000]
    sequential = run_sequential(numbers)
    threads = run_threads(numbers)
    processes = run_processes(numbers)
    asynchronous = await run_async(numbers)
    expected = sequential[0]
    print(f'Последовательно: {sequential[1]:.3f} сек.; результаты совпадают: {sequential[0] == expected}')
    print(f'threading: {threads[1]:.3f} сек.; результаты совпадают: {threads[0] == expected}')
    print(f'multiprocessing: {processes[1]:.3f} сек.; результаты совпадают: {processes[0] == expected}')
    print(f'asyncio: {asynchronous[1]:.3f} сек.; результаты совпадают: {asynchronous[0] == expected}')
    print('Для CPU-bound задач обычно подходит multiprocessing. Потоки в CPython ограничены GIL, а asyncio не распараллеливает обычные вычисления.')


if __name__ == '__main__':
    mp.freeze_support()
    asyncio.run(main())
