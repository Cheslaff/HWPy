import threading
import time


class BankAccount:
    def __init__(self, balance, synchronized):
        self.balance = balance
        self.synchronized = synchronized
        self.lock = threading.Lock()
        self.successful = 0
        self.rejected = 0

    def withdraw(self, amount):
        if self.synchronized:
            with self.lock:
                self._withdraw(amount)
        else:
            self._withdraw(amount)

    def _withdraw(self, amount):
        if amount > self.balance:
            self.rejected += 1
            print(f"Отказ: недостаточно средств для снятия {amount} руб.")
            return
        time.sleep(0.001)
        self.balance -= amount
        self.successful += 1
        print(f"Снято {amount} руб.; остаток {self.balance} руб.")


def run(synchronized):
    account = BankAccount(10_000, synchronized)
    threads = [threading.Thread(target=account.withdraw, args=(1_000,)) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print('\nС блокировкой' if synchronized else '\nБез блокировки')
    print(f"Начальный баланс: 10000 руб.")
    print(f"Успешных операций: {account.successful}")
    print(f"Отклонённых операций: {account.rejected}")
    print(f"Итоговый баланс: {account.balance} руб.")
    return account


def main():
    run(False)
    run(True)


if __name__ == '__main__':
    main()
