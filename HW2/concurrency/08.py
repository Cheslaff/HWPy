from queue import Queue
import random
import threading
import time

orders = Queue()
products = ['Клавиатура', 'Мышь', 'Монитор', 'Наушники', 'Веб-камера']


def producer(producer_id, count):
    for index in range(count):
        order = {
            'id': f'{producer_id}-{index + 1}',
            'product': random.choice(products),
            'quantity': random.randint(1, 5),
        }
        orders.put(order)
        print(f"Производитель {producer_id} добавил заказ {order}")
        time.sleep(random.uniform(0.05, 0.2))


def consumer(consumer_id):
    while True:
        order = orders.get()
        try:
            if order is None:
                return
            print(f"Потребитель {consumer_id} обрабатывает заказ {order['id']}")
            time.sleep(random.uniform(0.1, 0.4))
            print(f"Потребитель {consumer_id} завершил заказ {order['id']}")
        finally:
            orders.task_done()


def main():
    consumers = [threading.Thread(target=consumer, args=(i,)) for i in range(1, 4)]
    for thread in consumers:
        thread.start()
    producers = [threading.Thread(target=producer, args=(i, 5)) for i in range(1, 3)]
    for thread in producers:
        thread.start()
    for thread in producers:
        thread.join()
    orders.join()
    for _ in consumers:
        orders.put(None)
    orders.join()
    for thread in consumers:
        thread.join()
    print('Все заказы обработаны.')


if __name__ == '__main__':
    main()
