import threading
import time

THREADS = 5
ITERATIONS = 100_000
counter = 0
lock = threading.Lock()


def increment_unlocked():
    global counter
    for _ in range(ITERATIONS):
        counter += 1


def increment_locked():
    global counter
    for _ in range(ITERATIONS):
        with lock:
            counter += 1


def run(target):
    global counter
    counter = 0
    threads = [threading.Thread(target=target) for _ in range(THREADS)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return counter, time.perf_counter() - start


def main():
    expected = THREADS * ITERATIONS
    unlocked = run(increment_unlocked)
    locked = run(increment_locked)
    print(f"Без Lock: результат {unlocked[0]}, время {unlocked[1]:.3f} сек.")
    print(f"С Lock: результат {locked[0]}, время {locked[1]:.3f} сек.")
    print(f"Ожидаемое значение: {expected}")
    print('Lock не позволяет нескольким потокам одновременно выполнять защищённую критическую секцию.')


if __name__ == '__main__':
    main()
