import multiprocessing as mp
from array import array
import random
import time


def process_chunk(data):
    return min(data), max(data), sum(data), len(data)


def process_chunk_in_process(data, result_queue):
    result_queue.put(process_chunk(data))


def combine(results):
    minimum = min(result[0] for result in results)
    maximum = max(result[1] for result in results)
    total = sum(result[2] for result in results)
    count = sum(result[3] for result in results)
    return minimum, maximum, total, count


def main():
    random_generator = random.Random(42)
    data = [random_generator.randint(-1_000_000, 1_000_000) for _ in range(10_000_000)]
    boundaries = [round(index * len(data) / 4) for index in range(5)]
    chunks = [array('i', data[boundaries[i]:boundaries[i + 1]]) for i in range(4)]
    del data

    start = time.perf_counter()
    sequential_parts = [process_chunk(chunk) for chunk in chunks]
    sequential_result = combine(sequential_parts)
    sequential_time = time.perf_counter() - start

    result_queue = mp.Queue()
    processes = [mp.Process(target=process_chunk_in_process, args=(chunk, result_queue)) for chunk in chunks]
    start = time.perf_counter()
    for process in processes:
        process.start()
    parallel_parts = [result_queue.get() for _ in processes]
    for process in processes:
        process.join()
    parallel_result = combine(parallel_parts)
    parallel_time = time.perf_counter() - start

    print('Последовательный результат (min, max, sum, count):', sequential_result)
    print('Параллельный результат (min, max, sum, count):', parallel_result)
    print(f'Последовательно: {sequential_time:.3f} сек.')
    print(f'Параллельно: {parallel_time:.3f} сек.')
    print(f'Ускорение: {sequential_time / parallel_time:.2f}x' if parallel_time else 'Ускорение не вычислено')
    print('Результаты совпадают:', sequential_result == parallel_result)


if __name__ == '__main__':
    mp.freeze_support()
    main()
