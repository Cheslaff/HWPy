import asyncio
import time


def show_timeline(events, total):
    print(f"{'Время':>8} | {'task_a':^10} | {'task_b':^10}")
    print('-' * 36)
    moments = []
    for name, (start, end) in events.items():
        moments.append((start, name, 'START'))
        moments.append((end, name, 'END'))
    for moment, name, action in sorted(moments):
        print(f"{moment:8.2f} | {action if name == 'task_a' else '':^10} | {action if name == 'task_b' else '':^10}")
    print('Диаграмма:')
    for name in ('task_a', 'task_b'):
        start, end = events[name]
        print(f"{name}: {' ' * round(start * 5)}[{'=' * max(1, round((end - start) * 5))}] {start:.2f} - {end:.2f}")
    print(f'Общее время: {total:.2f} сек.')


async def run_task(name, duration, start_time, events):
    events[name] = [time.perf_counter() - start_time, None]
    print(f'{name}: начало')
    await asyncio.sleep(duration)
    events[name][1] = time.perf_counter() - start_time
    print(f'{name}: завершение')
    events[name] = tuple(events[name])


async def main():
    events = {}
    start = time.perf_counter()
    await run_task('task_a', 3, start, events)
    await run_task('task_b', 5, start, events)
    total = time.perf_counter() - start
    print('\nПоследовательное выполнение')
    show_timeline(events, total)

    events = {}
    start = time.perf_counter()
    await asyncio.gather(
        run_task('task_a', 3, start, events),
        run_task('task_b', 5, start, events),
    )
    total = time.perf_counter() - start
    print('\nКонкурентное выполнение asyncio.gather')
    show_timeline(events, total)
    print('Корутины переключаются во время ожидания, но вычисления Python не выполняются параллельно на нескольких ядрах.')


if __name__ == '__main__':
    asyncio.run(main())
