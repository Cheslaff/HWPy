import asyncio
import random
import time


async def fetch_data(source_id, semaphore):
    async with semaphore:
        duration = random.uniform(1, 5)
        print(f'Источник {source_id}: запрос отправлен')
        await asyncio.sleep(duration)
        if random.random() < 0.25:
            raise RuntimeError(f'Ошибка источника {source_id}')
        return source_id, f'data_{source_id}', duration


async def main():
    semaphore = asyncio.Semaphore(4)
    start = time.perf_counter()
    results = await asyncio.gather(
        *(fetch_data(source_id, semaphore) for source_id in range(1, 11)),
        return_exceptions=True,
    )
    duration = time.perf_counter() - start
    successful = [result for result in results if not isinstance(result, Exception)]
    failed = [str(result) for result in results if isinstance(result, Exception)]
    print('\nУспешные запросы:')
    for result in successful:
        print(result)
    print('\nОшибки:')
    for error in failed:
        print(error)
    print(f'Общее время: {duration:.2f} сек.')


if __name__ == '__main__':
    asyncio.run(main())
