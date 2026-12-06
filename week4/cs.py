
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Cuckoo Search
# Application: Function Optimization

import random
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Cuckoo Search")
print("------------------------------------")

# Objective function
def fitness(x):
    return -(x - 5)**2 + 22

# Parameters
n = 10
iterations = 5
pa = 0.25

random.seed(5)

# Generate initial nests
nests = [random.uniform(0, 10) for i in range(n)]

# Find initial best solution
best = max(nests, key=fitness)
best_fitness = fitness(best)

print("\nCuckoo Search Function Optimization")
print("f(x) = -(x-5)^2 + 22")
print("------------------------------------")

# Main algorithm
for iteration in range(1, iterations + 1):

    # Generate new solutions using Levy flight
    for i in range(n):

        step = 0.1 * math.tan(
            math.pi * (random.random() - 0.5)
        )

        new_solution = nests[i] + step

        # Boundary checking
        new_solution = max(0, min(10, new_solution))

        j = random.randrange(n)

        # Replace nest if new solution is better
        if fitness(new_solution) > fitness(nests[j]):
            nests[j] = new_solution

    # Abandon worst nests
    count = max(1, int(pa * n))

    worst = sorted(
        range(n),
        key=lambda i: fitness(nests[i])
    )[:count]

    for i in worst:
        nests[i] = random.uniform(0, 10)

    # Find current best solution
    current_best = max(nests, key=fitness)

    if fitness(current_best) > best_fitness:
        best = current_best
        best_fitness = fitness(best)

    # Display iteration results
    print("\nIteration", iteration)
    print("Best:", round(best, 4))
    print("B.Fit:", round(best_fitness, 4))

# Final result
print("\n------------------------------------")
print("Final Result")
print("Best X Value:", round(best, 4))
print("Maximum Function:", round(best_fitness, 4))
print("------------------------------------")

# Plot objective function
x_values = [i / 100 for i in range(1001)]
y_values = [fitness(x) for x in x_values]

plt.figure(figsize=(9, 5))

plt.plot(
    x_values,
    y_values,
    label="Fitness Function",
    linewidth=2
)

# Mark best solution
plt.scatter(
    best,
    best_fitness,
    color="red",
    s=80,
    label="Best Solution"
)

plt.xlabel("X Value")
plt.ylabel("Fitness")
plt.title("Cuckoo Search Function Optimization")

plt.legend()
plt.grid(True)

# Save graph
plt.savefig("cuckoo_graph.png", dpi=150)
plt.close()

print("\nGraph saved as cuckoo_graph.png")
