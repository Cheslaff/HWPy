from concurrent.futures import ProcessPoolExecutor
import time


def simulate_town(parameters):
    name, population, initially_infected = parameters
    susceptible = float(population - initially_infected)
    infected = float(initially_infected)
    recovered = 0.0
    beta = 0.25
    gamma = 0.08
    for _ in range(1_000):
        new_infections = min(susceptible, beta * infected * susceptible / population)
        new_recoveries = min(infected, gamma * infected)
        susceptible -= new_infections
        infected += new_infections - new_recoveries
        recovered += new_recoveries
    return name, round(infected), round(recovered), round(population - susceptible)


def main():
    towns = [
        ('Посёлок 1', 12_000, 15),
        ('Посёлок 2', 25_000, 30),
        ('Посёлок 3', 40_000, 20),
        ('Посёлок 4', 75_000, 50),
        ('Посёлок 5', 100_000, 100),
        ('Посёлок 6', 160_000, 80),
    ]

    start = time.perf_counter()
    sequential_results = [simulate_town(town) for town in towns]
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    with ProcessPoolExecutor() as executor:
        parallel_results = list(executor.map(simulate_town, towns))
    parallel_time = time.perf_counter() - start

    print('Последовательные результаты:', sequential_results)
    print('Параллельные результаты:', parallel_results)
    print(f'Последовательно: {sequential_time:.4f} сек.')
    print(f'Параллельно: {parallel_time:.4f} сек.')
    print('Результаты совпадают:', sequential_results == parallel_results)
    print('При увеличении числа населённых пунктов параллельная обработка может стать выгоднее, если вычислений достаточно для компенсации накладных расходов.')


if __name__ == '__main__':
    main()
