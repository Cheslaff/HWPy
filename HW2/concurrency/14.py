import multiprocessing as mp
import time


def withdraw_many(balance, successes, rejected, lock, use_lock):
    for _ in range(100):
        if use_lock:
            with lock:
                if balance.value >= 100:
                    balance.value -= 100
                    with successes.get_lock():
                        successes.value += 1
                else:
                    with rejected.get_lock():
                        rejected.value += 1
        else:
            current = balance.value
            time.sleep(0)
            if current >= 100:
                balance.value = current - 100
                with successes.get_lock():
                    successes.value += 1
            else:
                with rejected.get_lock():
                    rejected.value += 1


def run_experiment(use_lock):
    balance = mp.Value('i', 100_000)
    successes = mp.Value('i', 0)
    rejected = mp.Value('i', 0)
    lock = mp.Lock()
    processes = [
        mp.Process(target=withdraw_many, args=(balance, successes, rejected, lock, use_lock))
        for _ in range(10)
    ]
    for process in processes:
        process.start()
    for process in processes:
        process.join()
    expected_balance = 100_000 - successes.value * 100
    print('\nС блокировкой' if use_lock else '\nБез блокировки')
    print(f'Успешных операций: {successes.value}')
    print(f'Отклонённых операций: {rejected.value}')
    print(f'Итоговый баланс: {balance.value}')
    print(f'Ожидаемый баланс по числу успешных операций: {expected_balance}')
    print(f'Баланс неотрицательный: {balance.value >= 0}')


def main():
    run_experiment(False)
    run_experiment(True)


if __name__ == '__main__':
    mp.freeze_support()
    main()
