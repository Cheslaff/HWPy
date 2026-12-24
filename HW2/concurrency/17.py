import asyncio
import random
import time


async def process_order(order_id, semaphore, state):
    async with semaphore:
        state['active'] += 1
        state['maximum'] = max(state['maximum'], state['active'])
        print(f"Заказ {order_id}: начало; активных задач {state['active']}")
        try:
            await asyncio.sleep(random.uniform(1, 4))
        finally:
            state['active'] -= 1
        print(f'Заказ {order_id}: завершение')
        return order_id


async def run_limit(limit):
    state = {'active': 0, 'maximum': 0}
    semaphore = asyncio.Semaphore(limit)
    start = time.perf_counter()
    results = await asyncio.gather(*(process_order(i, semaphore, state) for i in range(1, 16)))
    duration = time.perf_counter() - start
    print(f'Лимит {limit}: время {duration:.2f} сек.; максимальная параллельность {state["maximum"]}; обработано {len(results)}')
    return duration


async def main():
    for limit in (1, 3, 5, 15):
        await run_limit(limit)


if __name__ == '__main__':
    asyncio.run(main())
