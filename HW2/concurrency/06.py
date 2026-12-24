import threading
import time


class BankAccount:
    def __init__(self, balance, synchronized):
        self.balance = balance
        self.synchronized = synchronized
        self.lock = threading.Lock()
        self.journal = []

    def deposit(self, amount):
        if self.synchronized:
            with self.lock:
                self.balance += amount
                self.journal.append(('deposit', amount, True, self.balance))
        else:
            old_balance = self.balance
            time.sleep(0)
            self.balance = old_balance + amount
            self.journal.append(('deposit', amount, True, self.balance))

    def withdraw(self, amount):
        if self.synchronized:
            with self.lock:
                return self._withdraw(amount)
        return self._withdraw(amount)

    def _withdraw(self, amount):
        if self.balance < amount:
            self.journal.append(('withdraw', amount, False, self.balance))
            return False
        old_balance = self.balance
        time.sleep(0)
        self.balance = old_balance - amount
        self.journal.append(('withdraw', amount, True, self.balance))
        return True


def run(synchronized):
    initial_balance = 5_000
    account = BankAccount(initial_balance, synchronized)
    operations = []
    operations.extend((account.deposit, 500) for _ in range(5))
    operations.extend((account.withdraw, 700) for _ in range(10))
    operations.extend((account.withdraw, 300) for _ in range(5))
    threads = [threading.Thread(target=function, args=(amount,)) for function, amount in operations]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    deposits = sum(amount for kind, amount, success, _ in account.journal if kind == 'deposit' and success)
    withdrawals = sum(amount for kind, amount, success, _ in account.journal if kind == 'withdraw' and success)
    expected_balance = initial_balance + deposits - withdrawals
    print('\nС блокировкой' if synchronized else '\nБез блокировки')
    print(f"Начальный баланс: {initial_balance}")
    print(f"Операций в журнале: {len(account.journal)}")
    print(f"Успешных снятий: {sum(1 for row in account.journal if row[0] == 'withdraw' and row[2])}")
    print(f"Отклонённых снятий: {sum(1 for row in account.journal if row[0] == 'withdraw' and not row[2])}")
    print(f"Баланс по журналу: {expected_balance}")
    print(f"Фактический баланс: {account.balance}")
    print(f"Баланс неотрицательный: {account.balance >= 0}")


def main():
    run(False)
    run(True)


if __name__ == '__main__':
    main()
