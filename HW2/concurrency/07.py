import threading


class BankAccount:
    def __init__(self, balance, lock):
        self.balance = balance
        self.lock = lock

    def get_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self, amount):
        with self.lock:
            if amount > self.balance:
                return False
            self.balance -= amount
            return True

    def withdraw_with_report(self, amount):
        with self.lock:
            successful = self.withdraw(amount)
            balance = self.get_balance()
            return {'successful': successful, 'balance': balance}


def main():
    account = BankAccount(5_000, threading.RLock())
    print('RLock:', account.withdraw_with_report(1_000))

    account_with_lock = BankAccount(5_000, threading.Lock())
    thread = threading.Thread(target=account_with_lock.withdraw_with_report, args=(1_000,), daemon=True)
    thread.start()
    thread.join(timeout=1)
    if thread.is_alive():
        print('Lock: поток заблокировался при повторной попытке захватить ту же блокировку.')
    else:
        print('Lock:', account_with_lock.get_balance())
    print('RLock разрешает одному потоку повторно захватывать уже принадлежащую ему блокировку.')


if __name__ == '__main__':
    main()
