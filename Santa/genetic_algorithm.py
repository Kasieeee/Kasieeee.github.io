# genetic_algorithm.py
import random
from distance import haversine

def total_distance(route, cities):
    return sum(
        haversine(cities[route[i]], cities[route[(i + 1) % len(route)]])
        for i in range(len(route))
    )

def create_population(cities, size):
    city_names = list(cities.keys())
    city_names.remove("North Pole")

    population = []
    for _ in range(size):
        random.shuffle(city_names)
        population.append(["North Pole"] + city_names[:])

    return population

def crossover(p1, p2):
    start, end = sorted(random.sample(range(1, len(p1)), 2))
    child = p1[start:end]

    for city in p2:
        if city not in child and city != "North Pole":
            child.append(city)

    return ["North Pole"] + child

def mutate(route, rate=0.01):
    for i in range(1, len(route)):
        if random.random() < rate:
            j = random.randint(1, len(route) - 1)
            route[i], route[j] = route[j], route[i]

def genetic_algorithm(cities, generations=1500, pop_size=400):
    population = create_population(cities, pop_size)

    for _ in range(generations):
        population.sort(key=lambda r: total_distance(r, cities))
        population = population[:pop_size // 2]

        children = []
        while len(children) < pop_size:
            p1, p2 = random.sample(population, 2)
            child = crossover(p1, p2)
            mutate(child)
            children.append(child)

        population += children

    best = min(population, key=lambda r: total_distance(r, cities))
    return best, total_distance(best, cities)
