import asyncio
import time


async def worker(name, blocking):
    print(f'{name}: начало')
    if blocking:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    print(f'{name}: завершение')


async def experiment(blocking):
    mode = 'time.sleep' if blocking else 'asyncio.sleep'
    print(f'\nЭксперимент: {mode}')
    start = time.perf_counter()
    await asyncio.gather(worker('worker_a', blocking), worker('worker_b', blocking))
    print(f'Общее время: {time.perf_counter() - start:.2f} сек.')


async def main():
    await experiment(True)
    await experiment(False)
    print('time.sleep блокирует поток событийного цикла; asyncio.sleep отдаёт управление другим корутинам.')


if __name__ == '__main__':
    asyncio.run(main())
