import asyncio


async def worker(number):
    print(f'Задача {number}: выполняется')
    try:
        await asyncio.sleep(10)
        print(f'Задача {number}: завершена')
        return number
    except asyncio.CancelledError:
        print(f'Задача {number}: получена отмена')
        raise


async def main():
    tasks = [asyncio.create_task(worker(number), name=f'worker-{number}') for number in range(1, 6)]
    for task in tasks:
        print(task.get_name(), 'создана')
    await asyncio.sleep(3)
    for task in tasks[:2]:
        task.cancel()
    results = await asyncio.gather(*tasks, return_exceptions=True)
    print('\nРезультаты:', results)
    for task in tasks:
        if task.cancelled():
            status = 'отменена'
        elif task.done():
            status = 'завершена'
        else:
            status = 'выполняется'
        print(f'{task.get_name()}: {status}')


if __name__ == '__main__':
    asyncio.run(main())
