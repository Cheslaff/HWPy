import multiprocessing as mp
import random


def analyze(numbers):
    return {
        'sum': sum(numbers),
        'mean': sum(numbers) / len(numbers),
        'min': min(numbers),
        'max': max(numbers),
    }


def pipe_worker(connection):
    numbers = connection.recv()
    connection.send(analyze(numbers))
    connection.close()


def queue_worker(input_queue, output_queue):
    numbers = input_queue.get()
    output_queue.put(analyze(numbers))


def main():
    numbers = [random.randint(1, 100) for _ in range(100)]

    parent_connection, child_connection = mp.Pipe()
    process = mp.Process(target=pipe_worker, args=(child_connection,))
    process.start()
    child_connection.close()
    parent_connection.send(numbers)
    pipe_result = parent_connection.recv()
    parent_connection.close()
    process.join()
    print('Результат через Pipe:', pipe_result)

    input_queue = mp.Queue()
    output_queue = mp.Queue()
    process = mp.Process(target=queue_worker, args=(input_queue, output_queue))
    process.start()
    input_queue.put(numbers)
    queue_result = output_queue.get()
    process.join()
    print('Результат через Queue:', queue_result)
    print('Результаты совпадают:', pipe_result == queue_result)
    print('Pipe удобен для прямого обмена между двумя соединёнными процессами; Queue удобна для организации очереди сообщений.')


if __name__ == '__main__':
    mp.freeze_support()
    main()
