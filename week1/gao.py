
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Genetic Algorithm for Job Scheduling

import random

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Genetic Algorithm for Job Scheduling")
print("------------------------------------------")

# Sample data from notebook
jobs = [1, 3, 0, 5, 4, 2]
times = [4, 2, 8, 3, 6, 5]

POP_SIZE = 6
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.2
GENERATIONS = 50

# Fitness function
def fitness(chromosome):
    total = 0
    for job in chromosome:
        total += times[jobs.index(job)]
    return total

# Initial population
def create_population():
    population = []
    for i in range(POP_SIZE):
        p = jobs.copy()
        random.shuffle(p)
        population.append(p)
    return population

# Crossover
def crossover(p1, p2):
    if random.random() > CROSSOVER_RATE:
        return p1[:]

    point = random.randint(1, len(jobs) - 1)
    child = p1[:point]
    child += [x for x in p2 if x not in child]
    return child

# Mutation
def mutation(child):
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(child)), 2)
        child[i], child[j] = child[j], child[i]
    return child

# Genetic Algorithm
def genetic_algorithm():
    population = create_population()

    for g in range(GENERATIONS):
        population.sort(key=fitness)

        new_population = population[:2]

        while len(new_population) < POP_SIZE:
            p1, p2 = random.sample(population[:4], 2)

            child = crossover(p1, p2)
            child = mutation(child)

            new_population.append(child)

        population = new_population

    best = min(population, key=fitness)

    print("Best Job Sequence:", best)
    print("Best Fitness:", fitness(best))


# Main
random.seed(42)
genetic_algorithm()
