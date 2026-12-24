import asyncio
from concurrent.futures import ThreadPoolExecutor
import threading
import time


def io_task(task_id, start_time, events):
    start = time.perf_counter() - start_time
    print(f'Задача {task_id}: начало')
    time.sleep(2)
    end = time.perf_counter() - start_time
    print(f'Задача {task_id}: завершение')
    events[task_id] = (start, end)
    return task_id


async def async_task(task_id, start_time, events):
    start = time.perf_counter() - start_time
    print(f'Задача {task_id}: начало')
    await asyncio.sleep(2)
    end = time.perf_counter() - start_time
    print(f'Задача {task_id}: завершение')
    events[task_id] = (start, end)
    return task_id


def show_diagram(events):
    for task_id in sorted(events):
        start, end = events[task_id]
        print(f"{task_id:>2}: {' ' * round(start * 5)}[{'=' * max(1, round((end - start) * 5))}] {start:.2f} - {end:.2f}")


def run_sequential():
    events = {}
    start = time.perf_counter()
    for task_id in range(1, 11):
        io_task(task_id, start, events)
    return events, time.perf_counter() - start


def run_threads():
    events = {}
    start = time.perf_counter()
    threads = [threading.Thread(target=io_task, args=(task_id, start, events)) for task_id in range(1, 11)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return events, time.perf_counter() - start


def run_thread_pool():
    events = {}
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=10) as executor:
        list(executor.map(lambda task_id: io_task(task_id, start, events), range(1, 11)))
    return events, time.perf_counter() - start


async def run_asyncio():
    events = {}
    start = time.perf_counter()
    await asyncio.gather(*(async_task(task_id, start, events) for task_id in range(1, 11)))
    return events, time.perf_counter() - start


def show_result(name, result):
    events, duration = result
    print(f'\n{name}: {duration:.2f} сек.')
    show_diagram(events)


async def main():
    sequential = run_sequential()
    threads = run_threads()
    pool = run_thread_pool()
    async_result = await run_asyncio()
    for name, result in (
        ('Последовательно', sequential),
        ('threading.Thread', threads),
        ('ThreadPoolExecutor', pool),
        ('asyncio', async_result),
    ):
        show_result(name, result)
    print('\nИтоговая таблица:')
    for name, result in (
        ('Последовательно', sequential),
        ('threading.Thread', threads),
        ('ThreadPoolExecutor', pool),
        ('asyncio', async_result),
    ):
        print(f'{name:<22} {result[1]:.2f} сек.')
    print('Для I/O-bound задач подходят потоки, пул потоков и asyncio; последовательный вариант проще, но дольше.')


if __name__ == '__main__':
    asyncio.run(main())
