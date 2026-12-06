
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Gene Expression Algorithm
# Application: Timetable Scheduling

import random

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Gene Expression Algorithm")
print("------------------------------------------")

# Timetable data
subjects = ["Math", "History", "English", "Chemistry", "Physics"]
rooms = ["R1", "R1", "R1", "R1", "R1"]
teachers = ["T1", "T3", "T1", "T2", "T2"]

# Available time slots
slots = [0, 1, 2, 3, 4, 5]

# GA parameters
POP_SIZE = 10
GENERATIONS = 20
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.2

random.seed(42)

# Fitness function
def fitness(chromosome):

    conflicts = 0

    # Check room and time conflicts
    for i in range(len(chromosome)):
        for j in range(i + 1, len(chromosome)):

            if chromosome[i] == chromosome[j]:

                if rooms[i] == rooms[j]:
                    conflicts += 1

                if teachers[i] == teachers[j]:
                    conflicts += 1

    return 100 - (conflicts * 10)


# Generate initial population
def create_population():

    population = []

    # Include notebook timetable as initial solution
    population.append([0, 2, 3, 4, 5])

    for i in range(POP_SIZE - 1):

        chromosome = [
            random.choice(slots)
            for j in range(len(subjects))
        ]

        population.append(chromosome)

    return population


# Crossover
def crossover(p1, p2):

    if random.random() < CROSSOVER_RATE:

        point = random.randint(1, len(subjects) - 1)

        child = p1[:point] + p2[point:]

        return child

    return p1[:]


# Mutation
def mutation(chromosome):

    if random.random() < MUTATION_RATE:

        index = random.randint(0, len(subjects) - 1)

        chromosome[index] = random.choice(slots)

    return chromosome


# Gene Expression Algorithm
def gene_expression():

    population = create_population()

    best = [0, 2, 3, 4, 5]
    best_fitness = fitness(best)

    for generation in range(GENERATIONS):

        population.sort(key=fitness, reverse=True)

        # Select best chromosomes
        new_population = population[:2]

        while len(new_population) < POP_SIZE:

            p1 = random.choice(population[:5])
            p2 = random.choice(population[:5])

            # Crossover
            child = crossover(p1, p2)

            # Mutation
            child = mutation(child)

            new_population.append(child)

        population = new_population

        # Evaluate new population
        for chromosome in population:

            current_fitness = fitness(chromosome)

            if current_fitness > best_fitness:

                best = chromosome[:]
                best_fitness = current_fitness

        print("Generation", generation + 1,
              "| Best Fitness:", best_fitness)

    return best, best_fitness


# Execute algorithm
best_solution, best_fitness = gene_expression()

# Gene expression: Convert chromosome into timetable
print("\nOptimization Complete")
print("------------------------------------------")

print("Slot\tRoom\tSubject\t\tTeacher")

for i in range(len(subjects)):

    print(
        best_solution[i],
        "\t",
        rooms[i],
        "\t",
        subjects[i],
        "\t",
        teachers[i]
    )

print("------------------------------------------")
print("Best Fitness:", best_fitness)
print("------------------------------------------")
