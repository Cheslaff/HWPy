import asyncio
import random
import time


async def process_order(order_id):
    duration = random.uniform(1, 4)
    print(f'Заказ {order_id}: начало, ожидание {duration:.2f} сек.')
    await asyncio.sleep(duration)
    print(f'Заказ {order_id}: завершение')
    return order_id, 'обработан', duration


async def run_sequential(order_ids):
    start = time.perf_counter()
    results = []
    for order_id in order_ids:
        results.append(await process_order(order_id))
    return results, time.perf_counter() - start


async def run_concurrent(order_ids):
    start = time.perf_counter()
    results = await asyncio.gather(*(process_order(order_id) for order_id in order_ids))
    return results, time.perf_counter() - start


async def main():
    order_ids = list(range(1, 11))
    sequential_results, sequential_time = await run_sequential(order_ids)
    concurrent_results, concurrent_time = await run_concurrent(order_ids)
    print('\nПоследовательные результаты:', sequential_results)
    print(f'Последовательное время: {sequential_time:.2f} сек.')
    print('\nКонкурентные результаты:', concurrent_results)
    print(f'Конкурентное время: {concurrent_time:.2f} сек.')
    print('В конкурентном варианте порядок завершения определяется длительностью ожидания каждой задачи, а не порядком её создания.')


if __name__ == '__main__':
    asyncio.run(main())
